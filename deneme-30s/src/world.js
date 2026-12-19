// The set: forest road, papercraft car, rain, fog, headlights, lightning.
import * as THREE from '../vendor/three.module.js';
import { card, rng, roadTex, seatTex, carTex, mileSign, lookSign, GlassDrops, canvas, toTex, stains } from './tex.js';

const lam = (o) => new THREE.MeshLambertMaterial(o);
function bx(w, h, d, mat, x, y, z, parent) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); if (parent) parent.add(m); return m; }

function mergeGeos(geos) {
  const pos = [], nor = [];
  for (const g of geos) { const n = g.index ? g.toNonIndexed() : g; pos.push(...n.attributes.position.array); nor.push(...n.attributes.normal.array); }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  return out;
}

function glowTex() {
  const c = canvas(128, 128), x = c.getContext('2d');
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, 'rgba(255,250,235,1)'); g.addColorStop(0.15, 'rgba(255,240,210,0.6)'); g.addColorStop(0.5, 'rgba(180,190,220,0.12)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = g; x.fillRect(0, 0, 128, 128); return toTex(c);
}

function beamMat(color, strength) {
  return new THREE.ShaderMaterial({
    uniforms: { uColor: { value: new THREE.Color(color) }, uK: { value: strength } },
    vertexShader: `varying float vY; varying vec3 vN; varying vec3 vV;
      void main(){ vY = uv.y; vec4 mv = modelViewMatrix*vec4(position,1.); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 uColor; uniform float uK; varying float vY; varying vec3 vN; varying vec3 vV;
      void main(){ float edge = pow(abs(dot(vN,vV)), 1.5); float a = uK * pow(vY, 2.2) * edge; gl_FragColor = vec4(uColor*a, 1.); }`,
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide,
  });
}

export function makeWorld(scene) {
  const W = {};
  // ---- atmosphere
  W.fogBase = new THREE.Color(0x152030);
  scene.fog = new THREE.FogExp2(W.fogBase.clone(), 0.045);
  scene.background = W.fogBase.clone();
  W.hemi = new THREE.HemisphereLight(0x3a5070, 0x080a0c, 0.45); scene.add(W.hemi);
  W.moon = new THREE.DirectionalLight(0x6f86b0, 0.5); W.moon.position.set(10, 30, 20); scene.add(W.moon);
  W.key = new THREE.PointLight(0xcfe0ff, 0, 3, 2); scene.add(W.key);
  W.bolt = new THREE.DirectionalLight(0xc8d8ff, 0); W.bolt.position.set(-20, 40, -30); scene.add(W.bolt); scene.add(W.bolt.target);

  // ---- ground frame (things that slide past the car)
  W.ground = new THREE.Group(); scene.add(W.ground);
  W.roadTex = roadTex();
  const road = new THREE.Mesh(new THREE.PlaneGeometry(7, 400), new THREE.MeshPhongMaterial({ map: W.roadTex, shininess: 60, specular: 0x30343a }));
  road.rotation.x = -Math.PI / 2; road.position.set(0, 0, -100); scene.add(road);
  const dirtT = card(256, 256, '#14170f', 3, (c, w, h, r) => stains(c, w, h, r, 30), { edges: false, repeat: [40, 40] });
  const dirt = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), lam({ map: dirtT }));
  dirt.rotation.x = -Math.PI / 2; dirt.position.set(0, -0.02, -100); scene.add(dirt);
  W.dirtT = dirtT;

  // ---- pines (instanced; treadmill along z)
  const tiers = [];
  for (let i = 0; i < 5; i++) { const g = new THREE.ConeGeometry(1.9 - i * 0.33, 2.8, 7); g.translate(0, 1.6 + i * 1.55 + 1.4, 0); tiers.push(g); }
  const trunk = new THREE.CylinderGeometry(0.12, 0.18, 2.2, 6); trunk.translate(0, 1.1, 0); tiers.push(trunk);
  const pineGeo = mergeGeos(tiers);
  const r = rng(99); W.treeN = 260; W.trees = [];
  for (let i = 0; i < W.treeN; i++) {
    const side = i % 2 ? 1 : -1;
    W.trees.push({ x: side * (4.8 + Math.pow(r(), 0.7) * 22), z0: r() * 260, s: 0.9 + r() * 0.9, rot: r() * 6 });
  }
  W.pines = new THREE.InstancedMesh(pineGeo, lam({ color: 0x0f1d17, flatShading: true }), W.treeN);
  scene.add(W.pines);

  // ---- MILE 14 sign
  W.mile = new THREE.Group();
  bx(0.08, 2.2, 0.08, lam({ color: 0x555a5c }), 0, 1.1, 0, W.mile);
  const panel = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.9, 0.03), [0, 0, 0, 0, 1, 0].map(i => i ? lam({ map: mileSign() }) : lam({ color: 0x1f3a2a })));
  panel.position.set(0, 2.25, 0.05); W.mile.add(panel); scene.add(W.mile);

  // ---- lightning bolt (billboard)
  W.boltGroup = new THREE.Group(); scene.add(W.boltGroup);
  const br = rng(1234); const pts = []; let p = new THREE.Vector2(0, 0);
  const segs = []; const walk = (start, n, w, dirx) => { let q = start.clone(); for (let i = 0; i < n; i++) { const nq = q.clone().add(new THREE.Vector2((br() - 0.5) * 3 + dirx, -2.2 - br() * 1.5)); segs.push([q, nq, w]); if (br() < 0.12 && w > 0.2) walk(nq, 5 + br() * 6 | 0, w * 0.5, (br() - 0.5) * 2); q = nq; w *= 0.97; } };
  walk(p, 26, 0.55, 0.1);
  const bp = [];
  for (const [a, b, w] of segs) { const d = b.clone().sub(a).normalize(); const n = new THREE.Vector2(-d.y, d.x).multiplyScalar(w / 2); bp.push(a.x - n.x, a.y - n.y, 0, a.x + n.x, a.y + n.y, 0, b.x + n.x, b.y + n.y, 0, a.x - n.x, a.y - n.y, 0, b.x + n.x, b.y + n.y, 0, b.x - n.x, b.y - n.y, 0); }
  const bg = new THREE.BufferGeometry(); bg.setAttribute('position', new THREE.Float32BufferAttribute(bp, 3));
  W.boltMat = new THREE.MeshBasicMaterial({ color: 0xe8f0ff, transparent: true, fog: false, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending });
  W.boltMesh = new THREE.Mesh(bg, W.boltMat); W.boltGroup.add(W.boltMesh);
  const gt = glowTex();
  W.boltGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: gt, color: 0x9fb4ff, transparent: true, fog: false, depthWrite: false, blending: THREE.AdditiveBlending }));
  W.boltGlow.scale.set(90, 90, 1); W.boltGlow.position.set(0, -20, -1); W.boltGroup.add(W.boltGlow);

  // ---- rain
  W.rainN = 2600;
  W.rain = new THREE.InstancedMesh(new THREE.BoxGeometry(0.008, 0.5, 0.008), new THREE.MeshBasicMaterial({ color: 0xa8b8cc, transparent: true, opacity: 0.32, depthWrite: false }), W.rainN);
  W.rain.frustumCulled = false; scene.add(W.rain);
  W.rainSeed = Array.from({ length: W.rainN }, () => [r(), r(), r()]);

  // ---- car
  W.car = makeCar(gt); scene.add(W.car.group);
  W.gt = gt; W.beamMat = beamMat;
  return W;
}

function makeCar(gt) {
  const C = { group: new THREE.Group() }; const g = C.group;
  const body = lam({ map: carTex() });
  const dark = lam({ color: 0x15161a });
  const trim = lam({ map: card(128, 128, '#2a2522', 61) });
  const seat = lam({ map: seatTex() });
  // shell
  bx(1.72, 0.08, 4.3, dark, 0, 0.27, 0, g);                       // floor
  for (const s of [-1, 1]) bx(0.06, 0.66, 4.4, body, s * 0.88, 0.66, 0, g); // doors
  bx(1.82, 0.62, 1.5, body, 0, 0.66, -1.45, g);                   // engine block
  bx(1.78, 0.05, 1.5, body, 0, 0.99, -1.45, g);                   // hood
  bx(1.82, 0.66, 0.08, body, 0, 0.66, 2.17, g);                   // tailgate
  bx(1.82, 0.12, 0.18, trim, 0, 0.42, -2.24, g);                  // bumpers
  bx(1.82, 0.12, 0.18, trim, 0, 0.42, 2.26, g);
  bx(1.76, 0.06, 2.95, body, 0, 1.75, 0.63, g);                   // roof
  for (const s of [-1, 1]) {
    const a = bx(0.06, 0.86, 0.07, body, s * 0.86, 1.36, -0.47, g); a.rotation.x = 0.56; // A pillar
    bx(0.07, 0.76, 0.1, body, s * 0.86, 1.37, 0.62, g);             // B
    bx(0.07, 0.76, 0.1, body, s * 0.86, 1.37, 1.62, g);             // C
    bx(0.07, 0.76, 0.12, body, s * 0.86, 1.37, 2.1, g);             // D
  }
  // wheels
  C.wheels = [];
  const wg = new THREE.CylinderGeometry(0.34, 0.34, 0.22, 14); wg.rotateZ(Math.PI / 2);
  const tire = lam({ map: card(128, 64, '#121212', 62, (c, w, h) => { c.fillStyle = '#333'; for (let x = 0; x < w; x += 10) c.fillRect(x, 0, 4, h); }) });
  for (const [x, z] of [[-0.86, -1.4], [0.86, -1.4], [-0.86, 1.4], [0.86, 1.4]]) { const m = new THREE.Mesh(wg, tire); m.position.set(x, 0.34, z); g.add(m); C.wheels.push(m); }
  // lights
  C.lensMat = new THREE.MeshBasicMaterial({ color: 0xfff4dc });
  C.glows = [];
  for (const s of [-1, 1]) {
    const l = new THREE.Mesh(new THREE.CircleGeometry(0.11, 16), C.lensMat); l.position.set(s * 0.62, 0.74, -2.205); l.rotation.y = Math.PI; g.add(l);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: gt, color: 0xfff0d0, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    sp.scale.set(2.2, 2.2, 1); sp.position.set(s * 0.62, 0.74, -2.3); g.add(sp); C.glows.push(sp);
    const tl = new THREE.Mesh(new THREE.PlaneGeometry(0.22, 0.12), new THREE.MeshBasicMaterial({ color: 0xff2a1a })); tl.position.set(s * 0.66, 0.78, 2.22); g.add(tl);
    const spot = new THREE.SpotLight(0xfff0d8, 900, 70, 0.42, 0.55, 2); spot.position.set(s * 0.62, 0.74, -2.3);
    spot.target.position.set(s * 0.4, 0, -24); g.add(spot); g.add(spot.target);
    const beam = new THREE.Mesh(new THREE.ConeGeometry(4.2, 24, 20, 1, true), beamMat(0xfff2dd, 0.05));
    beam.geometry.translate(0, -12, 0); beam.rotation.x = Math.PI / 2 - 0.035; beam.position.copy(spot.position); g.add(beam);
    (C.beams ||= []).push(beam);
  }
  // interior
  for (const s of [-1, 1]) {
    bx(0.46, 0.14, 0.5, seat, s * 0.36, 0.53, 0.2, g);
    const back = bx(0.46, 0.78, 0.12, seat, s * 0.36, 0.98, 0.44, g); back.rotation.x = 0.08;
    bx(0.22, 0.16, 0.1, seat, s * 0.36, 1.44, 0.49, g);
  }
  bx(1.62, 0.14, 0.55, seat, 0, 0.53, 1.3, g);
  const rb = bx(1.62, 0.8, 0.12, seat, 0, 0.98, 1.66, g); rb.rotation.x = 0.1;
  bx(1.66, 0.3, 0.32, dark, 0, 1.0, -0.66, g);                    // dashboard
  bx(1.66, 0.06, 0.4, trim, 0, 1.16, -0.68, g);
  C.gauge = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.14), new THREE.MeshBasicMaterial({ map: gaugeTex() }));
  C.gauge.position.set(-0.34, 1.06, -0.495); g.add(C.gauge);
  const wheel = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.018, 8, 24), dark); wheel.position.set(-0.34, 1.1, -0.33); wheel.rotation.x = -0.35; g.add(wheel); C.wheel = wheel;
  const col = bx(0.04, 0.04, 0.3, dark, -0.34, 1.06, -0.45, g); col.rotation.x = -0.35;
  // mirror
  C.mirror = new THREE.Group(); C.mirror.position.set(0, 1.56, -0.3); g.add(C.mirror);
  bx(0.02, 0.1, 0.02, dark, 0, 0.07, 0, C.mirror);
  bx(0.32, 0.11, 0.03, dark, 0, 0, 0, C.mirror);
  C.mirrorRT = new THREE.WebGLRenderTarget(640, 220, { type: THREE.HalfFloatType });
  const mg = new THREE.PlaneGeometry(0.3, 0.095); const uv = mg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setX(i, 1 - uv.getX(i));
  C.mirrorFace = new THREE.Mesh(mg, new THREE.MeshBasicMaterial({ map: C.mirrorRT.texture, color: 0xe0e6ee }));
  C.mirrorFace.position.z = 0.016; C.mirror.add(C.mirrorFace);
  C.mirrorCam = new THREE.PerspectiveCamera(34, 0.3 / 0.095, 0.05, 80);
  // glass
  C.drops = new GlassDrops(7, 190, { pivots: [[0.18, 0.02], [0.6, 0.02]], len: 0.82, max: 2.6, P: 1.25 });
  C.sideDrops = new GlassDrops(8, 150, null);
  const glassF = new THREE.MeshBasicMaterial({ map: C.drops.tex, transparent: true, depthWrite: false, side: THREE.DoubleSide });
  C.screen = new THREE.Group(); C.screen.position.set(0, 1.36, -0.475); C.screen.rotation.x = 0.56; g.add(C.screen);
  const ws = new THREE.Mesh(new THREE.PlaneGeometry(1.66, 0.85), glassF); C.screen.add(ws);
  const tint = new THREE.MeshBasicMaterial({ color: 0x0a1420, transparent: true, opacity: 0.18, depthWrite: false, side: THREE.DoubleSide });
  C.screen.add(new THREE.Mesh(new THREE.PlaneGeometry(1.66, 0.85), tint));
  C.wipers = [];
  for (const [u] of [[0.18], [0.6]]) {
    const piv = new THREE.Group(); piv.position.set(u * 1.66 - 0.83, -0.42 + 0.02, -0.02); C.screen.add(piv);
    const arm = bx(0.66, 0.018, 0.012, dark, 0.33, 0, 0, piv); C.wipers.push(piv);
  }
  const glassS = new THREE.MeshBasicMaterial({ map: C.sideDrops.tex, transparent: true, depthWrite: false, side: THREE.DoubleSide });
  for (const s of [-1, 1]) {
    for (const [z0, z1] of [[-0.45, 0.57], [0.67, 1.57], [1.67, 2.04]]) {
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(z1 - z0, 0.72), glassS); pl.rotation.y = Math.PI / 2; pl.position.set(s * 0.87, 1.37, (z0 + z1) / 2); g.add(pl);
      const t2 = new THREE.Mesh(pl.geometry, tint); t2.rotation.y = Math.PI / 2; t2.position.copy(pl.position); g.add(t2);
    }
  }
  const rw = new THREE.Mesh(new THREE.PlaneGeometry(1.64, 0.72), glassS); rw.position.set(0, 1.37, 2.15); g.add(rw);
  // interior lights
  C.dash = new THREE.PointLight(0xff3018, 0.12, 1.8, 2); C.dash.position.set(0, 1.12, -0.45); g.add(C.dash);
  C.dome = new THREE.PointLight(0xffd9a0, 0.6, 3.2, 2); C.dome.position.set(0, 1.66, 0.8); g.add(C.dome);
  // seat anchors
  C.seatMark = new THREE.Vector3(-0.34, 0.62, 0.25);
  C.seatAna = new THREE.Vector3(0.34, 0.62, 0.25);
  C.seatBack = new THREE.Vector3(0, 0.62, 1.36);
  return C;
}

function gaugeTex() {
  const c = canvas(256, 96), x = c.getContext('2d');
  x.fillStyle = '#120202'; x.fillRect(0, 0, 256, 96);
  for (const cx of [64, 192]) {
    const g = x.createRadialGradient(cx, 52, 4, cx, 52, 44); g.addColorStop(0, '#ff3b22'); g.addColorStop(1, '#3a0503');
    x.fillStyle = g; x.beginPath(); x.arc(cx, 52, 40, 0, 7); x.fill();
    x.strokeStyle = '#ffd0b0'; x.lineWidth = 2; for (let i = 0; i < 9; i++) { const a = Math.PI * (0.8 + i * 0.175); x.beginPath(); x.moveTo(cx + Math.cos(a) * 32, 52 + Math.sin(a) * 32); x.lineTo(cx + Math.cos(a) * 38, 52 + Math.sin(a) * 38); x.stroke(); }
  }
  return toTex(c);
}

export { lookSign };
