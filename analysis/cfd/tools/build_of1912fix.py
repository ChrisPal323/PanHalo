#!/usr/bin/env python3
"""
Rebuild the numerically relevant parts of OpenFOAM v1912 from the *Ubuntu source
package* (the same sources the installed /usr/lib/libOpenFOAM.so etc. were built
from) with two source corrections.  See tools/README.md for the why.

    python3 tools/build_of1912fix.py --work <scratch dir> [-j 3]

 1. download  openfoam_1912.200626.orig.tar.bz2 + debian patches from
    archive.ubuntu.com (only if not already unpacked in <work>/src)
 2. apply debian/patches/gcc-13.patch and the two fixes in tools/patches/
 3. create the lnInclude header directories (plain symlinks)
 4. generate <work>/build/Makefile and run make
 5. install the shared libraries / solvers into tools/of1912fix/{lib,bin}

Nothing from the downloaded tree is executed: no wmake, no shell scripts.  Only
gcc / make / m4 from the system and the C/C++ sources themselves are used.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UBUNTU = 'http://archive.ubuntu.com/ubuntu/pool/universe/o/openfoam/'
ORIG = 'openfoam_1912.200626.orig.tar.bz2'
DEB = 'openfoam_1912.200626-2build3.debian.tar.xz'
TREE = 'openfoam-OpenFOAM-v1912.200626'

CXX = ('g++ -std=c++11 -m64 -pthread -DOPENFOAM=1912 -DWM_DP -DWM_LABEL_SIZE=32 '
       '-O2 -fno-strict-aliasing -w -DNoRepository -ftemplate-depth-100 -fPIC')

# name, source dir (relative to tree), kind, extra include dirs (relative to src/), link libs
TARGETS = [
    ('OSspecific', 'src/OSspecific/POSIX', 'libo', [], []),
    ('OpenFOAM', 'src/OpenFOAM', 'lib', [], ['@OSspecific', '-lPstream', '-lz']),
    ('meshTools', 'src/meshTools', 'lib', ['fileFormats', 'surfMesh'],
     ['-lOpenFOAM', '-lfileFormats', '-lsurfMesh']),
    ('finiteVolume', 'src/finiteVolume', 'lib', ['fileFormats', 'surfMesh', 'meshTools'],
     ['-lOpenFOAM', '-lfileFormats', '-lsurfMesh', '-lmeshTools']),
    ('specie', 'src/thermophysicalModels/specie', 'lib', [], ['-lOpenFOAM']),
    ('compressibleTransportModels', 'src/transportModels/compressible', 'lib', ['finiteVolume'],
     ['-lOpenFOAM', '-lfiniteVolume']),
    ('fluidThermophysicalModels', 'src/thermophysicalModels/basic', 'lib',
     ['finiteVolume', 'meshTools', 'transportModels/compressible', 'thermophysicalModels/specie',
      'thermophysicalModels/thermophysicalProperties'],
     ['-lOpenFOAM', '-lfiniteVolume', '-lmeshTools', '-lcompressibleTransportModels', '-lspecie',
      '-lthermophysicalProperties']),
    ('turbulenceModels', 'src/TurbulenceModels/turbulenceModels', 'lib', ['finiteVolume', 'meshTools'],
     ['-lOpenFOAM', '-lfiniteVolume', '-lmeshTools']),
    ('compressibleTurbulenceModels', 'src/TurbulenceModels/compressible', 'lib',
     ['TurbulenceModels/turbulenceModels', 'finiteVolume', 'meshTools', 'transportModels/compressible',
      'thermophysicalModels/basic', 'thermophysicalModels/radiation', 'thermophysicalModels/specie',
      'thermophysicalModels/solidThermo', 'thermophysicalModels/solidSpecie'],
     ['-lOpenFOAM', '-lcompressibleTransportModels', '-lfiniteVolume', '-lmeshTools', '-lradiationModels',
      '-lfluidThermophysicalModels', '-lsolidThermo', '-lsolidSpecie', '-lturbulenceModels', '-lspecie']),
]
SOLVER_INC = ['finiteVolume', 'meshTools', 'sampling', 'transportModels/compressible',
              'thermophysicalModels/basic', 'thermophysicalModels/radiation',
              'TurbulenceModels/turbulenceModels', 'TurbulenceModels/compressible']
SOLVER_LIBS = ['-lfiniteVolume', '-lfvOptions', '-lmeshTools', '-lsampling', '-lcompressibleTransportModels',
               '-lfluidThermophysicalModels', '-lspecie', '-lradiationModels', '-lturbulenceModels',
               '-lcompressibleTurbulenceModels', '-latmosphericModels', '-lOpenFOAM', '-ldl', '-lm']
TARGETS += [
    ('buoyantSimpleFoam', 'applications/solvers/heatTransfer/buoyantSimpleFoam', 'exe', SOLVER_INC, SOLVER_LIBS),
    ('buoyantPimpleFoam', 'applications/solvers/heatTransfer/buoyantPimpleFoam', 'exe', SOLVER_INC, SOLVER_LIBS),
    ('potentialFoam', 'applications/solvers/basic/potentialFoam', 'exe', ['finiteVolume', 'meshTools', 'sampling'],
     ['-lfiniteVolume', '-lmeshTools', '-lsampling', '-lOpenFOAM', '-ldl', '-lm']),
]
EXT = ('.H', '.C', '.h', '.c', '.hpp', '.hxx', '.hh', '.cpp', '.cxx', '.cc')


def sh(cmd, cwd=None):
    print('+', cmd)
    subprocess.check_call(cmd, shell=True, cwd=cwd)


def fetch(work):
    src = os.path.join(work, 'src')
    os.makedirs(src, exist_ok=True)
    tree = os.path.join(src, TREE)
    if not os.path.isdir(tree):
        for f in (ORIG, DEB):
            dst = os.path.join(src, f)
            if not os.path.exists(dst):
                print('downloading', UBUNTU + f)
                urllib.request.urlretrieve(UBUNTU + f, dst)
        sh('tar xjf %s' % ORIG, cwd=src)
        sh('tar xJf %s' % DEB, cwd=src)
    return tree


def patch_tree(tree, work):
    stamp = os.path.join(tree, '.panhalo_patched')
    if os.path.exists(stamp):
        return
    deb = os.path.join(work, 'src', 'debian', 'patches', 'gcc-13.patch')
    sh('patch -p1 -N < %s' % deb, cwd=tree)
    for p in sorted(os.listdir(os.path.join(HERE, 'patches'))):
        if p.endswith('.patch'):
            sh('patch -p1 -N < %s' % os.path.join(HERE, 'patches', p), cwd=tree)
    open(stamp, 'w').write('ok\n')


def lninclude(libdir):
    ln = os.path.join(libdir, 'lnInclude')
    os.makedirs(ln, exist_ok=True)
    for root, dirs, files in os.walk(libdir):
        dirs[:] = [d for d in dirs if d not in ('lnInclude', 'Make')]
        for f in files:
            if f.endswith(EXT):
                dst = os.path.join(ln, f)
                if not os.path.lexists(dst):
                    os.symlink(os.path.relpath(os.path.join(root, f), ln), dst)


def all_lnincludes(tree):
    n = 0
    for root, dirs, files in os.walk(os.path.join(tree, 'src')):
        if 'lnInclude' in root.split(os.sep):
            dirs[:] = []
            continue
        if os.path.isfile(os.path.join(root, 'Make', 'files')):
            lninclude(root)
            n += 1
    print('lnInclude directories:', n)


def parse_files(srcdir):
    """Sources listed in Make/files (after cpp, with $(var) expansion)."""
    out = subprocess.check_output(
        'cpp -traditional-cpp -P -DOPENFOAM=1912 -DWM_DP -DWM_LABEL_SIZE=32 Make/files',
        shell=True, cwd=srcdir).decode()
    var = {}
    srcs = []

    def expand(s):
        for _ in range(10):
            m = re.search(r'\$\((\w+)\)', s)
            if not m:
                break
            s = s.replace(m.group(0), var[m.group(1)])
        return s

    for line in out.split('\n'):
        line = line.strip()
        if not line:
            continue
        m = re.match(r'^(\w+)\s*=\s*(.*)$', line)
        if m:
            if m.group(1) in ('LIB', 'EXE'):
                continue
            var[m.group(1)] = expand(m.group(2).strip())
            continue
        srcs.append(expand(line))
    return srcs


def gen_makefile(tree, build, out):
    os.makedirs(build, exist_ok=True)
    libout = os.path.join(out, 'lib')
    binout = os.path.join(out, 'bin')
    os.makedirs(libout, exist_ok=True)
    os.makedirs(binout, exist_ok=True)
    S = os.path.join(tree, 'src')
    lemon = os.path.join(build, 'lemon')
    lempar = os.path.join(tree, 'wmake', 'etc', 'lempar.c')
    mk = ['# generated by build_of1912fix.py', '.SUFFIXES:', 'CXX = %s' % CXX, '']
    alls = []
    mk.append('%s: %s\n\tgcc -O1 -w -o $@ $<\n' % (lemon, os.path.join(tree, 'wmake', 'src', 'lemon.c')))
    products = {}
    for (name, rel, kind, incs, libs) in TARGETS:
        srcdir = os.path.join(tree, rel)
        odir = os.path.join(build, name)
        os.makedirs(odir, exist_ok=True)
        inc = ' '.join('-I%s/lnInclude' % os.path.join(S, i) for i in incs)
        inc += ' -I%s -IlnInclude -I. -I%s/OpenFOAM/lnInclude -I%s/OSspecific/POSIX/lnInclude' % (odir, S, S)
        objs = []
        for s in parse_files(srcdir):
            o = os.path.join(odir, re.sub(r'[/\.]', '_', s) + '.o')
            objs.append(o)
            if s.endswith('.Cver'):
                gen = os.path.join(odir, 'global.Cver.C')
                mk.append('%s: %s/%s\n\tsed -e "s/@PATCH@/200626/" -e "s/@BUILD@/panhalo-fix/" -e "s/@VERSION@/v1912/" $< > %s'
                          '\n\tcd %s && $(CXX) %s -c %s -o $@\n' % (o, srcdir, s, gen, srcdir, inc, gen))
            elif s.endswith('.lyy-m4'):
                base = os.path.basename(s)[:-len('.lyy-m4')]
                lyy = os.path.join(odir, base + '.lyy')
                gen = os.path.join(odir, base + '.cc')
                sd = os.path.dirname(os.path.join(srcdir, s))
                m4inc = '-I%s -I%s/include -I%s/OpenFOAM/include' % (sd, srcdir, S)
                mk.append('%s: %s/%s %s\n\tm4 %s $< > %s\n\t%s -T%s -d%s -ecc -Dm4 %s\n\tcd %s && $(CXX) %s -I%s -c %s -o $@\n'
                          % (o, srcdir, s, lemon, m4inc, lyy, lemon, lempar, odir, lyy, srcdir, inc, sd, gen))
            else:
                mk.append('%s: %s/%s\n\tcd %s && $(CXX) %s -c %s -o $@\n' % (o, srcdir, s, srcdir, inc, s))
        ll = []
        deps = []
        for l in libs:
            if l.startswith('@'):
                ll.append(products[l[1:]])
                deps.append(products[l[1:]])
            else:
                ll.append(l)
                cand = os.path.join(libout, 'lib%s.so' % l[2:])
                if any(t[0] == l[2:] for t in TARGETS):
                    deps.append(cand)
        lpath = '-L%s -L/usr/lib -L/usr/lib/openmpi-system' % libout
        if kind == 'libo':
            prod = os.path.join(build, 'lib%s.o' % name)
            mk.append('%s: %s\n\tld -r -o $@ %s\n' % (prod, ' '.join(objs), ' '.join(objs)))
        elif kind == 'lib':
            prod = os.path.join(libout, 'lib%s.so' % name)
            mk.append('%s: %s %s\n\t$(CXX) -shared -Xlinker --add-needed -Xlinker --no-as-needed %s %s %s -o $@\n'
                      % (prod, ' '.join(objs), ' '.join(deps), ' '.join(objs), lpath, ' '.join(ll)))
        else:
            prod = os.path.join(binout, name)
            mk.append('%s: %s %s\n\t$(CXX) -Xlinker --add-needed -Xlinker --no-as-needed %s %s %s -o $@\n'
                      % (prod, ' '.join(objs), ' '.join(deps), ' '.join(objs), lpath, ' '.join(ll)))
        products[name] = prod
        alls.append(prod)
        print('%-32s %4d sources' % (name, len(objs)))
    mk.insert(3, 'all: %s\n' % ' '.join(alls))
    with open(os.path.join(build, 'Makefile'), 'w') as fh:
        fh.write('\n'.join(mk) + '\n')
    return os.path.join(build, 'Makefile')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True, help='scratch directory for sources and objects')
    ap.add_argument('--out', default=os.path.join(HERE, 'of1912fix'))
    ap.add_argument('-j', type=int, default=3)
    ap.add_argument('--no-make', action='store_true')
    a = ap.parse_args()
    tree = fetch(a.work)
    patch_tree(tree, a.work)
    all_lnincludes(tree)
    mkf = gen_makefile(tree, os.path.join(a.work, 'build'), a.out)
    if not a.no_make:
        sh('make -f %s -j%d all > %s 2>&1' % (mkf, a.j, os.path.join(a.work, 'build', 'make.log')))


if __name__ == '__main__':
    main()
