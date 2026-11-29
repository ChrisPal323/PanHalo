/* Copied from cad/viewer.js by page/build_assets.py. Do not edit here; edit cad/viewer.js and rebuild. */
/* PanHalo 3D viewer. Needs global THREE (r128 UMD). No other dependencies.
   Usage: PanHaloViewer.mount(rootEl, {manifestUrl:'model.json', binUrl:'model.bin'})
   rootEl contains: <canvas>, optional <img class="pv-poster">, buttons with data-pv="explode|section|dome|pan|reset|zin|zout" */
(function () {
  'use strict';
  function lerp(a, b, t) { return a + (b - a) * t; }
  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

  function makeMaterials(T, env) {
    var S = function (o) {
      var m = new T.MeshStandardMaterial(o); m.envMap = env;
      if (m.color && m.color.convertSRGBToLinear) m.color.convertSRGBToLinear();
      if (o.emissive !== undefined && m.emissive.convertSRGBToLinear) m.emissive.convertSRGBToLinear();
      return m;
    };
    var glass = new T.MeshPhysicalMaterial({ color: 0xdfeef2, roughness: 0.03, metalness: 0.0, transparent: true, opacity: 0.13,
      side: T.DoubleSide, depthWrite: false, envMap: env, envMapIntensity: 0.9, clearcoat: 1.0, clearcoatRoughness: 0.03 });
    glass.color.convertSRGBToLinear();
    return {
      glass: glass,
      black: S({ color: 0x2e3034, roughness: 0.5, metalness: 0.05, envMapIntensity: 0.55 }),
      satin: S({ color: 0x1c1c1f, roughness: 0.5, metalness: 0.05, envMapIntensity: 0.35 }),
      graphite: S({ color: 0x35373c, roughness: 0.5, metalness: 0.1, envMapIntensity: 0.6 }),
      steel: S({ color: 0xc4c7cc, roughness: 0.3, metalness: 1.0, envMapIntensity: 1.0 }),
      steel_dark: S({ color: 0x55585e, roughness: 0.38, metalness: 1.0, envMapIntensity: 0.9 }),
      silicone: S({ color: 0x1b1b1d, roughness: 0.85, metalness: 0.0, envMapIntensity: 0.3 }),
      silicone_grey: S({ color: 0x6b6e73, roughness: 0.85, metalness: 0.0, envMapIntensity: 0.3 }),
      silicone_warm: S({ color: 0x46433f, roughness: 0.8, metalness: 0.0, envMapIntensity: 0.35 }),
      filter: S({ color: 0xe8e5dc, roughness: 0.95, metalness: 0.0, envMapIntensity: 0.25 }),
      carbon: S({ color: 0x121212, roughness: 0.98, metalness: 0.0, envMapIntensity: 0.15 }),
      halo: (function () { var h = new T.MeshBasicMaterial({ color: 0xffa64d }); h.color.convertSRGBToLinear(); return h; })(),
      pan: S({ color: 0x1a1a1c, roughness: 0.6, metalness: 0.45, envMapIntensity: 0.5 }),
      food: S({ color: 0x5b2a15, roughness: 0.6, metalness: 0.0, envMapIntensity: 0.4 }),
      pcb: S({ color: 0x0f5a2c, roughness: 0.5, metalness: 0.1, envMapIntensity: 0.5 }),
      cell: S({ color: 0x2c64b8, roughness: 0.4, metalness: 0.3, envMapIntensity: 0.7 }),
      copper: S({ color: 0xc87a4a, roughness: 0.35, metalness: 1.0, envMapIntensity: 0.9 }),
      fan: S({ color: 0x2a2b2f, roughness: 0.45, metalness: 0.1, envMapIntensity: 0.6 }),
      white: S({ color: 0xdedcd6, roughness: 0.6, metalness: 0.0, envMapIntensity: 0.4 }),
      lightpipe: S({ color: 0xf6f1e8, roughness: 0.3, metalness: 0.0, envMapIntensity: 0.6, emissive: 0xffd9a8, emissiveIntensity: 0.9 }),
      // V3
      shell: S({ color: 0x3e3b38, roughness: 0.62, metalness: 0.0, envMapIntensity: 0.55 }),
      pps: S({ color: 0x1d1d1e, roughness: 0.55, metalness: 0.0, envMapIntensity: 0.45 }),
      frit: S({ color: 0x1a1a1b, roughness: 0.22, metalness: 0.0, envMapIntensity: 0.9 }),
      honeycomb: S({ color: 0x1b1b1b, roughness: 0.95, metalness: 0.0, envMapIntensity: 0.15 }),
      cap_orange: S({ color: 0xe0621e, roughness: 0.45, metalness: 0.0, envMapIntensity: 0.5 }),
      felt: S({ color: 0x2c2c2e, roughness: 1.0, metalness: 0.0, envMapIntensity: 0.1 })
    };
  }

  function makeEnv(T, renderer) {
    var scene = new T.Scene();
    var room = new T.Mesh(new T.BoxGeometry(20, 20, 20), new T.MeshBasicMaterial({ color: 0x8d9299, side: T.BackSide }));
    scene.add(room);
    function panel(w, h, x, y, z, c) {
      var m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: c, side: T.DoubleSide }));
      m.position.set(x, y, z); m.lookAt(0, 0, 0); scene.add(m);
    }
    panel(9, 9, 0, 9.5, 0, 0xffffff);      // top softbox
    panel(8, 5, -9, 3, 4, 0xf4f6fa);       // left key
    panel(5, 7, 9, 2, -3, 0xbfc6d0);       // right fill
    panel(10, 3, 0, 1, -9.5, 0xe8ecf2);    // back strip
    panel(16, 16, 0, -9.5, 0, 0x3a3d42);   // floor (dark)
    var pm = new T.PMREMGenerator(renderer);
    var tex = pm.fromScene(scene, 0.03).texture;
    pm.dispose();
    return tex;
  }

  function shadowTexture(T) {
    var c = document.createElement('canvas'); c.width = c.height = 256;
    var g = c.getContext('2d');
    var gr = g.createRadialGradient(128, 128, 20, 128, 128, 128);
    gr.addColorStop(0, 'rgba(0,0,0,0.42)'); gr.addColorStop(0.55, 'rgba(0,0,0,0.16)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    return new T.CanvasTexture(c);
  }

  function mount(root, opts) {
    var T = window.THREE;
    var canvas = root.querySelector('canvas');
    var status = root.querySelector('.pv-status');
    function fail(msg) { root.classList.add('pv-failed'); if (status) status.textContent = msg; }
    if (!T) { fail('3D viewer unavailable (library did not load). Static renders are shown below.'); return null; }
    var renderer;
    try { renderer = new T.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true }); }
    catch (e) { fail('3D viewer unavailable (no WebGL). Static renders are shown below.'); return null; }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.outputEncoding = T.sRGBEncoding;
    renderer.toneMapping = T.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.05;
    renderer.localClippingEnabled = true;
    renderer.setClearColor(0x000000, 0);

    var scene = new T.Scene();
    var env = makeEnv(T, renderer);
    var mats = makeMaterials(T, env);
    var camera = new T.PerspectiveCamera(32, 1, 5, 5000);
    scene.add(new T.HemisphereLight(0xffffff, 0x3a3d42, 0.35));
    var key = new T.DirectionalLight(0xffffff, 1.5); key.position.set(350, 600, 420); scene.add(key);
    var rimL = new T.DirectionalLight(0xdfe8ff, 0.8); rimL.position.set(-420, 300, -380); scene.add(rimL);

    var world = new T.Group(); scene.add(world);        // z-up model -> y-up scene
    world.rotation.x = -Math.PI / 2;
    var shadow = new T.Mesh(new T.PlaneGeometry(620, 620), new T.MeshBasicMaterial({ map: shadowTexture(T), transparent: true, depthWrite: false }));
    shadow.position.z = -4.5; world.add(shadow);

    var clip = new T.Plane(new T.Vector3(0, -1, 0), 0);   // world-space plane: hides scene-z > 0 ... set below
    var parts = [], state = { explode: 0, explodeTarget: 0, section: false, hide: {} };
    var target = new T.Vector3(0, 110, 0), sph = { r: 780, th: 0.72, ph: 1.08 }, goal = { r: 780, th: 0.72, ph: 1.08 };
    var auto = true, dragging = false, needs = true, goalTy = target.y, goalTx = 0, goalTz = 0, curView = 'hero', RMAX = 4000;

    function applyCamera() {
      var sp = Math.sin(sph.ph), cp = Math.cos(sph.ph);
      camera.position.set(target.x + sph.r * sp * Math.sin(sph.th), target.y + sph.r * cp, target.z + sph.r * sp * Math.cos(sph.th));
      camera.lookAt(target);
    }
    function resize() {
      var w = root.clientWidth, h = root.clientHeight;
      if (!w || !h) return;
      renderer.setSize(w, h, false);
      camera.aspect = w / h; camera.updateProjectionMatrix(); needs = true;
    }
    if (window.ResizeObserver) new ResizeObserver(resize).observe(root); else window.addEventListener('resize', resize);
    resize();

    function build(manifest, buf) {
      manifest.parts.forEach(function (p) {
        var n = p.nverts;
        var q = new Uint16Array(buf, p.pos_offset, n * 3);
        var nq = new Int8Array(buf, p.nrm_offset, n * 3);
        var pos = new Float32Array(n * 3), nor = new Float32Array(n * 3);
        for (var i = 0; i < n * 3; i++) {
          var a = i % 3;
          pos[i] = p.bbox_min[a] + q[i] / 65535 * p.bbox_span[a];
          nor[i] = nq[i] / 127;
        }
        var g = new T.BufferGeometry();
        g.setAttribute('position', new T.BufferAttribute(pos, 3));
        g.setAttribute('normal', new T.BufferAttribute(nor, 3));
        var base = mats[p.material] || mats.black;
        var m = base.clone();
        m.clippingPlanes = [clip];
        if (p.material !== 'glass') m.side = T.DoubleSide;
        var mesh = new T.Mesh(g, m);
        var smp = [], step = Math.max(1, Math.floor(n / 400));          // sample points for auto framing (model coords)
        for (var si = 0; si < n; si += step) smp.push([pos[si * 3], pos[si * 3 + 1], pos[si * 3 + 2]]);
        mesh.userData_samples = smp;
        mesh.renderOrder = p.material === 'glass' ? 10 : 0;
        mesh.userData = p;
        world.add(mesh);
        parts.push(mesh);
      });
      root.classList.add('pv-ready');
      if (opts.onReady) { try { opts.onReady(parts); } catch (e) { if (window.console) console.warn(e); } }
      needs = true;
    }

    function setSection(on) {
      state.section = on;
      // plane normal in scene space; model y (scene -z after rotation) ... cut away the half facing the camera side (model -y)
      clip.set(new T.Vector3(0, 0, -1), on ? 0.01 : 1e6);
      needs = true;
    }
    setSection(false);

    function setGroupHidden(group, hidden) {
      state.hide[group] = hidden;
      parts.forEach(function (m) { if (m.userData.group === group || m.userData.name === group) m.visible = !hidden; });
      needs = true;
    }

    // --- interaction ---
    var pointers = {}, lastDist = 0;
    function pdist() { var k = Object.keys(pointers); if (k.length < 2) return 0; var a = pointers[k[0]], b = pointers[k[1]]; return Math.hypot(a.x - b.x, a.y - b.y); }
    canvas.addEventListener('pointerdown', function (e) {
      canvas.setPointerCapture(e.pointerId); pointers[e.pointerId] = { x: e.clientX, y: e.clientY };
      dragging = true; auto = false; lastDist = pdist(); root.classList.add('pv-used');
    });
    canvas.addEventListener('pointermove', function (e) {
      if (!pointers[e.pointerId]) return;
      var p = pointers[e.pointerId], dx = e.clientX - p.x, dy = e.clientY - p.y;
      p.x = e.clientX; p.y = e.clientY;
      var n = Object.keys(pointers).length;
      if (n === 1) { goal.th -= dx * 0.008; goal.ph = clamp(goal.ph - dy * 0.006, 0.12, 1.68); }
      else if (n === 2) { var d = pdist(); if (lastDist > 0 && d > 0) goal.r = clamp(goal.r * lastDist / d, 160, RMAX); lastDist = d; }
      needs = true;
    });
    function up(e) { delete pointers[e.pointerId]; dragging = Object.keys(pointers).length > 0; lastDist = pdist(); }
    canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
    canvas.addEventListener('wheel', function (e) {
      if (!root.classList.contains('pv-used')) return;   // do not hijack page scroll before the viewer is used
      e.preventDefault(); goal.r = clamp(goal.r * (1 + Math.sign(e.deltaY) * 0.08), 160, RMAX); needs = true;
    }, { passive: false });

    var views = {
      hero: { r: 800, th: 0.72, ph: 1.08, ty: 110 }, top: { r: 840, th: 0.0, ph: 0.14, ty: 100 },
      side: { r: 780, th: 0.0, ph: 1.52, ty: 110 }, under: { r: 640, th: 0.9, ph: 1.62, ty: 120 }
    };
    // ---- auto framing: centre the visible model and fill FILL of the box (default, exploded and cut-away views)
    var FILL = 0.8;
    function modelBox(k) {
      var mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9], any = false;
      parts.forEach(function (m) {
        if (!m.visible) return;
        var p = m.userData, ex = p.explode || [0, 0, 0], s = 1 + (p.explode_radial || 0) * k;
        for (var a = 0; a < 3; a++) {
          var lo = p.bbox_min[a], hi = lo + p.bbox_span[a];
          if (a < 2) { lo *= s; hi *= s; }
          lo += ex[a] * k; hi += ex[a] * k;
          if (lo < mn[a]) mn[a] = lo; if (hi > mx[a]) mx[a] = hi;
        }
        any = true;
      });
      return any ? { mn: mn, mx: mx } : null;
    }
    function fitView(v, k) {
      var b = modelBox(k);
      if (!b) return { r: v.r, ty: v.ty };
      var cy = 0.5 * (b.mn[2] + b.mx[2]);              // model z -> scene y
      var tx = 0.5 * (b.mn[0] + b.mx[0]), tz = -0.5 * (b.mn[1] + b.mx[1]);   // horizontal centre (scene x, z)
      var pts = [];
      parts.forEach(function (m) {
        if (!m.visible || !m.userData_samples) return;
        var p = m.userData, ex = p.explode || [0, 0, 0], s = 1 + (p.explode_radial || 0) * k;
        m.userData_samples.forEach(function (q0) {
          var x = q0[0] * s + ex[0] * k, y = q0[1] * s + ex[1] * k, z = q0[2] + ex[2] * k;
          pts.push(new T.Vector3(x, z, -y));             // model (x, y, z) -> scene (x, z, -y)
        });
      });
      var tgt = new T.Vector3(tx, cy, tz), cam = camera.clone(), q = new T.Vector3();
      function extent(r) {
        var sp = Math.sin(v.ph), cp = Math.cos(v.ph);
        cam.position.set(tx + r * sp * Math.sin(v.th), cy + r * cp, tz + r * sp * Math.cos(v.th));
        cam.lookAt(tgt); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
        var e = 0, ylo = 1e9, yhi = -1e9;
        pts.forEach(function (p) { q.copy(p).project(cam); e = Math.max(e, Math.abs(q.x)); ylo = Math.min(ylo, q.y); yhi = Math.max(yhi, q.y); });
        return { e: Math.max(e, 0.5 * (yhi - ylo)), yc: 0.5 * (yhi + ylo) };
      }
      var lo = 80, hi = RMAX;
      for (var it = 0; it < 40; it++) { var mid = 0.5 * (lo + hi); if (extent(mid).e > FILL) lo = mid; else hi = mid; }
      // re-centre vertically: shift the target by the projected offset of the box centre
      var ex_ = extent(hi), shift = ex_.yc * hi * Math.tan(camera.fov * Math.PI / 360);
      return { r: hi, ty: cy + shift * Math.sin(v.ph), tx: tx, tz: tz };
    }
    function refit() {
      var v = views[curView]; if (!v) return;
      var f = fitView(v, explodeScale * state.explodeTarget);
      goal.r = f.r; goalTy = f.ty; goalTx = f.tx; goalTz = f.tz; needs = true;
    }
    function setView(name) { var v = views[name]; if (!v) return; curView = name; goal.th = v.th; goal.ph = v.ph; refit(); auto = false; needs = true; }

    root.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-pv]') : null;
      if (!b) return;
      var a = b.getAttribute('data-pv');
      auto = false; root.classList.add('pv-used');
      if (a === 'explode') { state.explodeTarget = state.explodeTarget > 0.5 ? 0 : 1; b.setAttribute('aria-pressed', state.explodeTarget > 0.5); refit(); }
      else if (a === 'section') { setSection(!state.section); b.setAttribute('aria-pressed', state.section); if (state.section) setView('side'); }
      else if (a === 'dome' || a === 'context') { setGroupHidden(a, !state.hide[a]); b.setAttribute('aria-pressed', !!state.hide[a]); refit(); }
      else if (a === 'zin') { goal.r = clamp(goal.r * 0.82, 160, RMAX); }
      else if (a === 'zout') { goal.r = clamp(goal.r * 1.2, 160, RMAX); }
      else if (a.indexOf('view-') === 0) { setView(a.slice(5)); }
      needs = true;
    });

    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var visible = true;
    if (window.IntersectionObserver) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(root);
    function frame() {
      requestAnimationFrame(frame);
      if (!visible) return;
      if (auto && !reduce && !dragging) { goal.th += 0.0022; needs = true; }
      var moving = Math.abs(goal.th - sph.th) + Math.abs(goal.ph - sph.ph) + Math.abs(goal.r - sph.r) / 500 + Math.abs(state.explodeTarget - state.explode) + (Math.abs(goalTy - target.y) + Math.abs(goalTx - target.x) + Math.abs(goalTz - target.z)) / 500;
      if (moving > 1e-4) needs = true;
      if (!needs) return;
      sph.th = lerp(sph.th, goal.th, 0.16); sph.ph = lerp(sph.ph, goal.ph, 0.16); sph.r = lerp(sph.r, goal.r, 0.16); target.y = lerp(target.y, goalTy, 0.16); target.x = lerp(target.x, goalTx, 0.16); target.z = lerp(target.z, goalTz, 0.16);
      state.explode = lerp(state.explode, state.explodeTarget, 0.12);
      var k = explodeScale * state.explode;
      for (var i = 0; i < parts.length; i++) {
        var ud = parts[i].userData, ex = ud.explode || [0, 0, 0], er = 1 + (ud.explode_radial || 0) * k;
        parts[i].position.set(ex[0] * k, ex[1] * k, ex[2] * k);
        parts[i].scale.set(er, er, 1);          // explode_radial: rim moves "outward" (scaled about the axis)
      }
      applyCamera();
      renderer.render(scene, camera);
      needs = moving > 1e-4;
    }

    // explode scale: explicit option, else the manifest's explode_scale (the explode vectors are authored for renders)
    var explodeScale = 1;
    function start(manifest, buf) {
      explodeScale = opts.explodeScale || manifest.explode_scale || 1;
      build(manifest, buf);
      var f0 = fitView(views.hero, 0);                   // default view: centred, about 80 % of the box
      sph.r = goal.r = f0.r; target.y = goalTy = f0.ty; target.x = goalTx = f0.tx; target.z = goalTz = f0.tz;
      frame();
    }
  // The mesh pack is binary. Some hosts only serve data as JSON, so a binUrl ending in .json is
  // read as {"b64": "<base64 of the pack>"} and decoded; any other URL is read as raw bytes.
  function loadBin(url) {
    return fetch(url).then(function (r) {
      if (!r.ok) throw new Error('bin ' + r.status);
      if (/\.json(\?|#|$)/.test(url)) {
        return r.json().then(function (j) {
          var s = atob(j.b64), n = s.length, u = new Uint8Array(n);
          for (var i = 0; i < n; i++) u[i] = s.charCodeAt(i);
          return u.buffer;
        });
      }
      return r.arrayBuffer();
    });
  }
    var mp = opts.manifest ? Promise.resolve(opts.manifest) : fetch(opts.manifestUrl).then(function (r) { return r.json(); });
    Promise.all([mp, loadBin(opts.binUrl)])
      .then(function (res) { start(res[0], res[1]); })
      .catch(function (e) { fail('3D model failed to load. Static renders are shown below.'); if (window.console) console.warn(e); });
    return { setView: setView, setSection: setSection, setGroupHidden: setGroupHidden, parts: parts,
             redraw: function () { needs = true; } };
  }
  window.PanHaloViewer = { mount: mount };
})();
