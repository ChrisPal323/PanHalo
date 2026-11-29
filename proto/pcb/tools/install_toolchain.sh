#!/bin/bash
# install_toolchain.sh: build the PanHalo PCB tool chain on an Ubuntu 24.04 host.
#
# What it installs (all from package registries: the Ubuntu archive, PyPI and
# Maven Central; nothing else is reached):
#   - an Ubuntu 26.04 LTS ("resolute") chroot in $KICAD_ROOT (default /opt/kicad9-root)
#   - KiCad 9.0.8 with kicad-cli, the pcbnew Python module, the official symbol,
#     footprint and 3D-model libraries (9.0.7), templates, gerbv
#   - OpenJDK 25 (headless) and Freerouting 2.5.0 (autorouter) from Maven Central,
#     checked against Maven's SHA-1
#   - a Python venv in the chroot (/opt/kicad-venv, sees KiCad's pcbnew) with KiKit 1.8.1,
#     gerbonara 1.5.0 (reads Gerbers without KiCad, for the checks) and easyeda2kicad 0.8.0
#     (fetches LCSC's own symbol, footprint and 3D model by C-number; needs web access to
#     EasyEDA, which this workspace does not have)
#   - host wrappers in /usr/local/bin: k9root, kicad-cli, kpython, freerouting
#   - CadQuery 2.8.0 on the host (only if missing), for the STEP import check
#
# After it: bash ../_flow_test/run_flow.sh proves the whole flow end to end (about 1 minute).
#
# Why a chroot: Ubuntu 24.04's own KiCad is 7.0.11, whose kicad-cli has no ERC,
# DRC or BOM export. KiCad 9 needs glibc 2.43, newer than the host's, so it runs
# in its own small Ubuntu 26.04 root that shares /home/user and /tmp with the host.
#
# Usage (as root):  bash install_toolchain.sh            # build or complete
#                   KICAD_ROOT=/opt/x bash install_toolchain.sh
# Safe to re-run: every step checks whether it is already done.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
export KICAD_ROOT="${KICAD_ROOT:-/opt/kicad9-root}"
SUITE=resolute
MIRROR=http://archive.ubuntu.com/ubuntu
FR_VER=2.5.0
FR_URL=https://repo1.maven.org/maven2/app/freerouting/freerouting/$FR_VER/freerouting-$FR_VER-executable.jar
log() { echo "[install $(date +%H:%M:%S)] $*"; }

# 0. Host prerequisites (Ubuntu 24.04 archive)
command -v debootstrap >/dev/null || { apt-get update && apt-get install -y debootstrap; }
# debootstrap 1.0.134 on 24.04 has no script for 26.04 yet; Ubuntu's scripts are all the "gutsy" one
[ -e /usr/share/debootstrap/scripts/$SUITE ] || ln -s gutsy /usr/share/debootstrap/scripts/$SUITE

# 1. Wrappers on the host
install -m 0755 "$HERE/bin/k9root" "$HERE/bin/kicad-cli" "$HERE/bin/kpython" "$HERE/bin/freerouting" /usr/local/bin/

# 2. The Ubuntu 26.04 root
if [ ! -x "$KICAD_ROOT/usr/bin/apt-get" ]; then
  log "debootstrap $SUITE into $KICAD_ROOT"
  debootstrap --variant=minbase --components=main,universe "$SUITE" "$KICAD_ROOT" "$MIRROR"
fi
cat > "$KICAD_ROOT/etc/apt/sources.list" <<EOF
deb $MIRROR $SUITE main universe
deb $MIRROR $SUITE-updates main universe
deb $MIRROR $SUITE-security main universe
EOF
# no services may start inside the chroot
printf '#!/bin/sh\nexit 101\n' > "$KICAD_ROOT/usr/sbin/policy-rc.d"; chmod 0755 "$KICAD_ROOT/usr/sbin/policy-rc.d"

# 3. KiCad 9, libraries, Java, gerbv, Python tools
export K9ROOT_ALLOW_EMPTY=1
log "apt-get install in the chroot"
k9root env DEBIAN_FRONTEND=noninteractive apt-get update
k9root env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
  kicad kicad-symbols kicad-footprints kicad-packages3d kicad-templates \
  openjdk-25-jre-headless gerbv xsltproc python3-pip python3-venv ca-certificates unzip zip
unset K9ROOT_ALLOW_EMPTY
# Global library tables: the GUI copies these on its first start; kicad-cli never does,
# and without them ERC/DRC cannot check symbols and footprints against the libraries.
mkdir -p "$KICAD_ROOT/root/.config/kicad/9.0"
for t in sym-lib-table fp-lib-table; do
  [ -s "$KICAD_ROOT/root/.config/kicad/9.0/$t" ] || cp "$KICAD_ROOT/usr/share/kicad/template/$t" "$KICAD_ROOT/root/.config/kicad/9.0/$t"
done

# 4. Freerouting from Maven Central, verified against Maven's published SHA-1
mkdir -p "$KICAD_ROOT/opt/freerouting"
J="$KICAD_ROOT/opt/freerouting/freerouting-$FR_VER-executable.jar"
if [ ! -s "$J" ] || ! (cd "$(dirname "$J")" && echo "$(cat "$J.sha1")  $(basename "$J")" | sha1sum -c --quiet -); then
  log "download Freerouting $FR_VER"
  curl -fsSL --retry 5 --retry-delay 5 -o "$J" "$FR_URL"
  curl -fsSL --retry 5 --retry-delay 5 -o "$J.sha1" "$FR_URL.sha1"
  (cd "$(dirname "$J")" && echo "$(cat "$J.sha1")  $(basename "$J")" | sha1sum -c -)
fi
ln -sfn "freerouting-$FR_VER-executable.jar" "$KICAD_ROOT/opt/freerouting/freerouting-executable.jar"
# Freerouting settings: no telemetry, no analytics, no network API, no GUI
mkdir -p "$KICAD_ROOT/root/.config/freerouting"
# the command-line runner needs a profile id (any UUID; it identifies nothing and is never sent)
FR_ID=$(cat /proc/sys/kernel/random/uuid)
cat > "$KICAD_ROOT/root/.config/freerouting/freerouting.json" <<EOF
{
  "profile": { "id": "$FR_ID", "email": "", "allow_telemetry": false, "allow_contact": false },
  "gui": { "enabled": false },
  "usage_and_diagnostic_data": { "disable_analytics": true, "track_window_changed": false, "track_button_clicked": false },
  "api_server": { "enabled": false },
  "mcp_server": { "enabled": false }
}
EOF

# 5. Python venv in the chroot that also sees KiCad's pcbnew (system site packages)
if [ ! -x "$KICAD_ROOT/opt/kicad-venv/bin/python3" ]; then
  log "venv with KiKit"
  k9root python3 -m venv --system-site-packages /opt/kicad-venv
fi
# kikit: panels and fabrication helpers; gerbonara: independent Gerber/Excellon reader used by
# tools/jlc/check_gerbers.py to check the fabrication files without KiCad
k9root /opt/kicad-venv/bin/pip install --quiet --disable-pip-version-check "kikit==1.8.1" "gerbonara==1.5.0" \
  "easyeda2kicad==0.8.0"

# 5b. CadQuery on the host (the STEP import check runs there), only if missing
if ! python3 -c "import cadquery" 2>/dev/null; then
  log "CadQuery on the host"
  python3 -m pip install "cadquery==2.8.0" || python3 -m pip install --break-system-packages "cadquery==2.8.0"
fi

# 6. Smoke test
log "versions"
kicad-cli version
kpython -c "import pcbnew; print('pcbnew', pcbnew.GetBuildVersion())"
freerouting --help >/dev/null 2>&1 && echo "freerouting $FR_VER runs" || echo "freerouting: --help returned non-zero (check the log)"
k9root java -version 2>&1 | head -1
k9root /opt/kicad-venv/bin/kikit --version
k9root gerbv --version | head -1
k9root /opt/kicad-venv/bin/python3 -c "import gerbonara, easyeda2kicad; print('gerbonara and easyeda2kicad import')"
python3 -c "import cadquery; print('cadquery', cadquery.__version__, '(host)')"
log "done; next: bash $HERE/../_flow_test/run_flow.sh"
