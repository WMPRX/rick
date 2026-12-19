// Box-built paper puppets with joints and code-drawn faces.
import * as THREE from '../vendor/three.module.js';
import { canvas, toTex, card, noise, edges, rng, plaid, knit, mud, stains, hairStrands } from './tex.js';

const lam = (map, extra = {}) => new THREE.MeshLambertMaterial({ map, ...extra });

// A box whose pivot sits at its top (hangs down -Y) or bottom (grows +Y).
function box(w, h, d, mats, up = false) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mats);
  m.position.y = up ? h / 2 : -h / 2;
  return m;
}
function joint(parent, x, y, z) { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; }

// ---------------------------------------------------------------- faces
// Static layer (skin, nose, stubble, hairline) cached; eyes/brows/mouth redrawn from params.
export class Face {
  constructor(spec) {
    this.s = spec; const W = 240, H = 384;
    this.c = canvas(W, H); this.ctx = this.c.getContext('2d');
    this.base = canvas(W, H); const b = this.base.getContext('2d'); const r = rng(spec.seed);
    b.fillStyle = spec.skin; b.fillRect(0, 0, W, H);
    const g = b.createRadialGradient(W / 2, H * 0.55, 20, W / 2, H * 0.55, H * 0.6);
    g.addColorStop(0, 'rgba(255,230,210,0.15)'); g.addColorStop(1, 'rgba(60,30,20,0.35)');
    b.fillStyle = g; b.fillRect(0, 0, W, H);
    if (spec.gaunt) { // hollow cheeks + wrinkles
      b.fillStyle = 'rgba(60,40,30,0.28)';
      for (const x of [W * 0.22, W * 0.78]) { b.beginPath(); b.ellipse(x, H * 0.66, 22, 46, 0, 0, 7); b.fill(); }
      b.strokeStyle = 'rgba(60,35,25,0.45)'; b.lineWidth = 2;
      for (let i = 0; i < 4; i++) { b.beginPath(); b.moveTo(W * 0.3, H * (0.3 + i * 0.022)); b.quadraticCurveTo(W / 2, H * (0.29 + i * 0.022), W * 0.7, H * (0.3 + i * 0.022)); b.stroke(); }
    }
    if (spec.stubble) {
      for (let i = 0; i < 900; i++) {
        const x = W * (0.15 + r() * 0.7), y = H * (0.68 + r() * 0.3);
        if (Math.abs(x - W / 2) < 30 && y < H * 0.86 && y > H * 0.76) continue;
        b.fillStyle = `rgba(40,30,25,${0.25 + r() * 0.35})`; b.fillRect(x, y, 1.6, 1.6);
      }
    }
    // nose
    b.strokeStyle = 'rgba(70,40,30,0.7)'; b.lineWidth = 3;
    b.beginPath(); b.moveTo(W * 0.5, H * 0.47); b.lineTo(W * 0.47, H * 0.63); b.quadraticCurveTo(W * 0.5, H * 0.67, W * 0.56, H * 0.63); b.stroke();
    b.fillStyle = 'rgba(70,40,30,0.35)'; b.beginPath(); b.ellipse(W * 0.5, H * 0.645, 18, 6, 0, 0, 7); b.fill();
    // hairline
    b.fillStyle = spec.hair;
    b.beginPath(); b.moveTo(0, 0); b.lineTo(W, 0); b.lineTo(W, H * spec.hairline);
    for (let x = W; x >= 0; x -= 12) b.lineTo(x, H * spec.hairline + (r() - 0.3) * 18 + (spec.parted ? Math.max(0, 30 - Math.abs(x - W * 0.35) * 0.4) : 0));
    b.closePath(); b.fill();
    hairStrands(b, W, H * spec.hairline * 1.1, r, 'rgba(0,0,0,0.5)', 60);
    noise(b, W, H, spec.seed, 14); edges(b, W, H, 0.35, 0.05);
    this.tex = toTex(this.c);
    this.draw({});
  }
  // p: lookX, lookY (-1..1), lid (0 open..1 shut), brow (-1 angry..1 scared), mouth (0..1), wide (eye size mult)
  draw(p) {
    const { ctx, s } = this; const W = 240, H = 384;
    const lookX = p.lookX ?? 0, lookY = p.lookY ?? 0, lid = p.lid ?? 0.15, brow = p.brow ?? 0, mouth = p.mouth ?? 0, wide = (p.wide ?? 1) * s.eye;
    ctx.drawImage(this.base, 0, 0);
    const ey = H * 0.42, ex = W * 0.22, rx = 30 * wide, ry = 24 * wide;
    for (const side of [-1, 1]) {
      const cx = W / 2 + side * ex;
      // socket shadow
      ctx.fillStyle = s.bags; ctx.beginPath(); ctx.ellipse(cx, ey + 6, rx + 10, ry + 14, 0, 0, 7); ctx.fill();
      ctx.save(); ctx.beginPath(); ctx.ellipse(cx, ey, rx, ry, 0, 0, 7); ctx.clip();
      ctx.fillStyle = s.sclera; ctx.fillRect(cx - rx, ey - ry, rx * 2, ry * 2);
      if (s.bloodshot) {
        ctx.strokeStyle = 'rgba(190,30,40,0.7)'; ctx.lineWidth = 1.4; const r = rng(7 + side);
        for (let i = 0; i < 16; i++) { const a = r() * 6.28; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * rx, ey + Math.sin(a) * ry); ctx.lineTo(cx + Math.cos(a) * rx * 0.45 + (r() - 0.5) * 8, ey + Math.sin(a) * ry * 0.45); ctx.stroke(); }
      }
      const px = cx + lookX * rx * 0.55, py = ey + lookY * ry * 0.5;
      ctx.fillStyle = s.iris; ctx.beginPath(); ctx.arc(px, py, 10 * s.pupil, 0, 7); ctx.fill();
      ctx.fillStyle = '#080605'; ctx.beginPath(); ctx.arc(px, py, 6.5 * s.pupil, 0, 7); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.beginPath(); ctx.arc(px - 3, py - 3, 2.4, 0, 7); ctx.fill();
      // eyelid
      ctx.fillStyle = s.lidCol; ctx.fillRect(cx - rx, ey - ry, rx * 2, ry * 2 * lid);
      ctx.restore();
      ctx.strokeStyle = '#2a1a14'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(cx, ey, rx, ry, 0, 0, 7); ctx.stroke();
      // brow
      ctx.save(); ctx.translate(cx, ey - ry - 18 - brow * 10); ctx.rotate(side * (brow * 0.32));
      ctx.fillStyle = s.hair; ctx.fillRect(-rx - 4, -5, rx * 2 + 8, 10); ctx.restore();
    }
    // mouth
    const my = H * 0.78, mw = 34 * (p.mouthW ?? 1), mh = 4 + mouth * 34;
    ctx.fillStyle = '#2a0d0b'; ctx.beginPath(); ctx.ellipse(W / 2, my, mw, mh, 0, 0, 7); ctx.fill();
    if (mouth > 0.25) { ctx.fillStyle = '#e8e0d0'; ctx.fillRect(W / 2 - mw * 0.7, my - mh + 2, mw * 1.4, Math.min(8, mh * 0.3)); }
    ctx.strokeStyle = 'rgba(120,50,40,0.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(W / 2, my, mw + 2, mh + 2, 0, 0, 7); ctx.stroke();
    if (s.strandsOver) hairStrands(ctx, W, H * 0.55, rng(s.seed + 3), s.hair, 18);
    this.tex.needsUpdate = true;
  }
}

// The thing's "photo" face: a realistic-looking printed face glued on, smile stretched far too wide.
export function photoFace() {
  const W = 300, H = 480, c = canvas(W, H), x = c.getContext('2d'), r = rng(404);
  // paper backing (glued, torn edge)
  x.fillStyle = '#8e8a80'; x.fillRect(0, 0, W, H);
  x.save(); x.beginPath();
  for (let i = 0; i <= 40; i++) { const a = (i / 40) * Math.PI * 2; const rr = 1 + (r() - 0.5) * 0.06; x.lineTo(W / 2 + Math.cos(a) * W * 0.47 * rr, H * 0.5 + Math.sin(a) * H * 0.47 * rr); }
  x.closePath(); x.clip();
  const sk = x.createRadialGradient(W * 0.45, H * 0.42, 30, W / 2, H / 2, H * 0.55);
  sk.addColorStop(0, '#e9cdb6'); sk.addColorStop(0.55, '#c99f86'); sk.addColorStop(1, '#5e4537');
  x.fillStyle = sk; x.fillRect(0, 0, W, H);
  // hair photo-ish
  const hg = x.createLinearGradient(0, 0, 0, H * 0.25); hg.addColorStop(0, '#2b2520'); hg.addColorStop(1, '#4a3d33');
  x.fillStyle = hg; x.beginPath(); x.ellipse(W / 2, H * 0.06, W * 0.55, H * 0.2, 0, 0, 7); x.fill();
  // soft photographic shading
  const sh = (cx, cy, rx, ry, col) => { const g = x.createRadialGradient(cx, cy, 0, cx, cy, Math.max(rx, ry)); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)'); x.save(); x.scale(1, ry / rx); x.fillStyle = g; x.beginPath(); x.arc(cx, cy * rx / ry, rx, 0, 7); x.fill(); x.restore(); };
  sh(W * 0.3, H * 0.4, 40, 30, 'rgba(70,40,30,0.45)'); sh(W * 0.7, H * 0.4, 40, 30, 'rgba(70,40,30,0.45)');
  sh(W * 0.5, H * 0.52, 22, 50, 'rgba(255,235,220,0.35)'); sh(W * 0.18, H * 0.6, 30, 70, 'rgba(60,35,25,0.3)'); sh(W * 0.82, H * 0.6, 30, 70, 'rgba(60,35,25,0.3)');
  // realistic eyes (small, fixed, too calm)
  for (const ex of [W * 0.32, W * 0.68]) {
    x.fillStyle = '#efe6dc'; x.beginPath(); x.ellipse(ex, H * 0.4, 24, 11, 0, 0, 7); x.fill();
    const ig = x.createRadialGradient(ex, H * 0.4, 1, ex, H * 0.4, 11); ig.addColorStop(0, '#111'); ig.addColorStop(0.4, '#3f5a52'); ig.addColorStop(1, '#1d2622');
    x.fillStyle = ig; x.beginPath(); x.arc(ex, H * 0.4, 10.5, 0, 7); x.fill();
    x.fillStyle = '#fff'; x.beginPath(); x.arc(ex - 3, H * 0.4 - 3, 2.5, 0, 7); x.fill();
    x.strokeStyle = 'rgba(50,25,20,0.8)'; x.lineWidth = 2.5; x.beginPath(); x.ellipse(ex, H * 0.4 - 1, 25, 12, 0, Math.PI * 1.05, Math.PI * 1.95); x.stroke();
    x.strokeStyle = 'rgba(60,40,30,0.6)'; x.lineWidth = 5; x.beginPath(); x.moveTo(ex - 28, H * 0.335); x.quadraticCurveTo(ex, H * 0.315, ex + 28, H * 0.335); x.stroke();
  }
  // nose
  x.strokeStyle = 'rgba(90,55,40,0.6)'; x.lineWidth = 3; x.beginPath(); x.moveTo(W * 0.47, H * 0.45); x.quadraticCurveTo(W * 0.44, H * 0.56, W * 0.47, H * 0.585); x.stroke();
  sh(W * 0.5, H * 0.585, 28, 10, 'rgba(80,45,35,0.5)');
  // smile stretched ear to ear — the jaw tears along this line (y = 0.66 H)
  x.fillStyle = '#3b0f0e'; x.beginPath(); x.moveTo(W * 0.04, H * 0.62); x.quadraticCurveTo(W * 0.5, H * 0.74, W * 0.96, H * 0.62); x.quadraticCurveTo(W * 0.5, H * 0.69, W * 0.04, H * 0.62); x.fill();
  x.fillStyle = '#efe7d6';
  for (let i = 0; i < 22; i++) { const u = 0.1 + i * 0.037; const yy = H * (0.62 + 0.07 * Math.sin(Math.PI * u)); x.fillRect(W * u, yy - 9, W * 0.03, 10); }
  x.strokeStyle = 'rgba(80,30,25,0.8)'; x.lineWidth = 2; x.beginPath(); x.moveTo(W * 0.04, H * 0.62); x.quadraticCurveTo(W * 0.5, H * 0.74, W * 0.96, H * 0.62); x.stroke();
  x.restore();
  // printed-photo artefacts: halftone dots + gloss streak
  x.globalAlpha = 0.07; x.fillStyle = '#000';
  for (let yy = 0; yy < H; yy += 4) for (let xx = (yy / 4) % 2 * 2; xx < W; xx += 4) x.fillRect(xx, yy, 1.3, 1.3);
  x.globalAlpha = 1;
  const gl = x.createLinearGradient(0, 0, W, H); gl.addColorStop(0.3, 'rgba(255,255,255,0)'); gl.addColorStop(0.42, 'rgba(255,255,255,0.12)'); gl.addColorStop(0.5, 'rgba(255,255,255,0)');
  x.fillStyle = gl; x.fillRect(0, 0, W, H);
  noise(x, W, H, 405, 10);
  return c;
}

// ---------------------------------------------------------------- puppets
export const DIM = {
  head: [0.19, 0.31, 0.2], neck: 0.07, torso: [0.33, 0.56, 0.17],
  upper: 0.3, fore: 0.27, hand: 0.1, thigh: 0.44, shin: 0.42,
};

export class Puppet {
  constructor(spec) {
    this.spec = spec; const D = { ...DIM, ...spec.dim };
    this.D = D; this.j = {};
    const root = this.root = new THREE.Group();
    const T = spec.tex;
    const hips = this.j.hips = joint(root, 0, 0, 0);
    const torso = this.j.torso = joint(hips, 0, 0, 0);
    torso.add(box(D.torso[0], D.torso[1], D.torso[2], [T.side, T.side, T.side, T.side, T.front, T.back], true));
    // hips block
    hips.add(box(D.torso[0] * 0.92, 0.1, D.torso[2] * 0.95, T.legs));
    const neck = this.j.neck = joint(torso, 0, D.torso[1], 0);
    neck.add(box(0.06, D.neck, 0.06, T.skin, true));
    const head = this.j.head = joint(neck, 0, D.neck, 0);
    if (spec.headBuild) spec.headBuild(head, D);
    else head.add(box(D.head[0], D.head[1], D.head[2], [T.hairSide, T.hairSide, T.hairTop, T.skin, T.face, T.hairBack], true));
    if (spec.hairExtra) spec.hairExtra(head, D);
    for (const s of [-1, 1]) {
      const L = s < 0 ? 'L' : 'R';
      const sh = this.j['sh' + L] = joint(torso, s * (D.torso[0] / 2 + 0.04), D.torso[1] - 0.05, 0);
      const segs = spec.armSegs || [D.upper, D.fore];
      let parent = sh; const armJ = [sh];
      segs.forEach((len, i) => {
        parent.add(box(i === 0 ? 0.075 : 0.065, len, i === 0 ? 0.08 : 0.07, T.arm));
        if (i < segs.length - 1) { parent = joint(parent, 0, -len, 0); armJ.push(parent); }
      });
      this.j['el' + L] = armJ[1]; if (armJ[2]) this.j['el2' + L] = armJ[2];
      const wr = this.j['wr' + L] = joint(parent, 0, -segs[segs.length - 1], 0);
      wr.add(box(0.07, 0.07, 0.03, T.hand));
      this.j['fing' + L] = [];
      const fl = spec.fingerLen || 0.055;
      for (let f = 0; f < 4; f++) {
        const fj = joint(wr, -0.026 + f * 0.0175, -0.07, 0);
        fj.add(box(0.013, fl, 0.014, T.hand));
        if (spec.fingerSegs) { const f2 = joint(fj, 0, -fl, 0); f2.add(box(0.011, fl, 0.012, T.hand)); fj.userData.tip = f2; }
        this.j['fing' + L].push(fj);
      }
      const hip = this.j['hip' + L] = joint(hips, s * 0.085, -0.03, 0);
      hip.add(box(0.11, D.thigh, 0.12, T.legs));
      if (spec.coat) { const cp = box(0.17, D.thigh * 0.95, 0.15, T.coat); cp.position.z = 0.005; hip.add(cp); }
      const kn = this.j['kn' + L] = joint(hip, 0, -D.thigh, 0);
      kn.add(box(0.09, D.shin, 0.1, T.legs));
      const an = this.j['an' + L] = joint(kn, 0, -D.shin, 0);
      const foot = box(0.1, 0.06, 0.24, T.shoe); foot.position.z = 0.06; an.add(foot);
    }
    this.legLen = D.thigh + D.shin + 0.06;
    this.restQ = {};
    for (const [k, v] of Object.entries(this.j)) if (v.isObject3D) this.restQ[k] = v.quaternion.clone();
  }
  reset() { for (const [k, q] of Object.entries(this.restQ)) this.j[k].quaternion.copy(q); for (const s of ['L', 'R']) this.curl(s, 0.3); }
  rot(name, x = 0, y = 0, z = 0) { this.j[name].rotation.set(x, y, z); }
  curl(side, a, point = false) { this.j['fing' + side].forEach((f, i) => { const v = point && i === 1 ? 0 : a; f.rotation.set(-v, 0, 0); if (f.userData.tip) f.userData.tip.rotation.set(-v * 0.8, 0, 0); }); }
  spread(side, a) { this.j['fing' + side].forEach((f, i) => { f.rotation.z = (i - 1.5) * a; }); }
  standing() { this.reset(); this.root.position.y = 0; this.j.hips.position.y = this.legLen; }
  seated() {
    this.reset(); this.j.hips.position.y = 0;
    for (const s of ['L', 'R']) { this.rot('hip' + s, -Math.PI / 2 - 0.1, 0, 0); this.rot('kn' + s, 0.9, 0, 0); }
  }
}

// ---------------------------------------------------------------- IK helpers
const _a = new THREE.Vector3(), _b = new THREE.Vector3(), _c = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4();
// Two-bone IK: put the wrist of (shoulder -> elbow) on `target`, elbow pointing toward `pole` (world space).
export function ik2(sh, el, target, pole, a, b) {
  sh.parent.updateWorldMatrix(true, false);
  const S = sh.getWorldPosition(_a);
  const pq = sh.parent.getWorldQuaternion(_q).invert();
  const dir = _b.copy(target).sub(S); let d = dir.length(); dir.normalize().applyQuaternion(pq);
  d = Math.min(Math.max(d, Math.abs(a - b) + 1e-3), a + b - 1e-3);
  const pv = _c.copy(pole).sub(S).applyQuaternion(pq);
  pv.sub(dir.clone().multiplyScalar(pv.dot(dir))).normalize();
  const y = dir.clone().negate(), z = pv.clone().negate(), x = new THREE.Vector3().crossVectors(y, z);
  _m.makeBasis(x, y, z); sh.quaternion.setFromRotationMatrix(_m);
  const gam = Math.acos((a * a + b * b - d * d) / (2 * a * b)), alp = Math.acos((a * a + d * d - b * b) / (2 * a * d));
  sh.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), alp));
  el.rotation.set(-(Math.PI - gam), 0, 0);
}
// Point a joint's -Y axis at a world target.
export function aim(j, target) {
  j.parent.updateWorldMatrix(true, false);
  const P = j.getWorldPosition(_a);
  const dir = _b.copy(target).sub(P).normalize().applyQuaternion(j.parent.getWorldQuaternion(_q).invert());
  j.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), dir);
}

// ---------------------------------------------------------------- cast
export function makeCast() {
  const T = (f) => lam(f);
  const skinTex = (col, seed) => card(128, 128, col, seed, null, { edgeK: 0.25 });

  // Mark
  const mSkin = lam(skinTex('#d4a68a', 11));
  const mNavy = lam(card(256, 256, '#1e2a44', 12, (c, w, h, r) => stains(c, w, h, r, 10)));
  const mShirtFront = lam(card(256, 448, '#1e2a44', 13, (c, w, h, r) => { c.save(); c.beginPath(); c.moveTo(w * 0.3, 0); c.lineTo(w * 0.7, 0); c.lineTo(w * 0.56, h); c.lineTo(w * 0.44, h); c.closePath(); c.clip(); c.fillStyle = '#8f2a22'; c.fillRect(0, 0, w, h); plaid(c, w, h, r); c.restore(); c.fillStyle = '#ccc'; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(w * 0.3, h * (0.3 + i * 0.2), 5, 0, 7); c.fill(); } }));
  const mHairTex = card(128, 128, '#2a1d16', 14, (c, w, h, r) => hairStrands(c, w, h, r, '#120c09', 80));
  const mHairSide = lam(card(128, 256, '#d4a68a', 15, (c, w, h, r) => { c.fillStyle = '#2a1d16'; c.fillRect(0, 0, w, h * 0.32); c.fillRect(w * 0.55, 0, w * 0.45, h * 0.55); hairStrands(c, w, h * 0.32, r, '#120c09', 40); }));
  const jeans = (seed) => lam(card(128, 256, '#262b33', seed, (c, w, h) => { c.strokeStyle = 'rgba(200,180,120,0.35)'; c.setLineDash([4, 4]); c.beginPath(); c.moveTo(w * 0.15, 0); c.lineTo(w * 0.15, h); c.stroke(); }));
  const shoe = lam(card(64, 64, '#17110d', 16));
  const markFace = new Face({ seed: 21, skin: '#d4a68a', hair: '#2a1d16', hairline: 0.2, stubble: true, eye: 1, pupil: 1, sclera: '#efe8dc', iris: '#4d3826', bags: 'rgba(90,50,40,0.3)', lidCol: '#c99a7e', parted: true });
  const mark = new Puppet({ tex: { skin: mSkin, side: mNavy, front: mShirtFront, back: mNavy, legs: jeans(17), arm: mNavy, hand: mSkin, shoe, face: lam(markFace.tex), hairTop: lam(mHairTex), hairSide: mHairSide, hairBack: lam(mHairTex) } });
  mark.face = markFace;

  // Ana
  const aSkin = lam(skinTex('#c99878', 31));
  const oat = lam(card(256, 256, '#c8b48f', 32, knit));
  const aFront = lam(card(256, 448, '#c8b48f', 33, (c, w, h, r) => { knit(c, w, h, r); c.fillStyle = '#3a3432'; c.fillRect(w * 0.36, 0, w * 0.28, h); c.fillStyle = '#e6dcc4'; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(w * 0.33, h * (0.25 + i * 0.17), 6, 0, 7); c.fill(); } }));
  const aHair = card(128, 128, '#1d1410', 34, (c, w, h, r) => { for (let i = 0; i < 60; i++) { c.strokeStyle = 'rgba(60,40,30,0.6)'; c.lineWidth = 2; c.beginPath(); c.arc(r() * w, r() * h, 3 + r() * 6, 0, 5); c.stroke(); } });
  const aHairSide = lam(card(128, 256, '#c99878', 35, (c, w, h, r) => { c.fillStyle = '#1d1410'; c.fillRect(0, 0, w, h * 0.3); c.fillRect(w * 0.45, 0, w * 0.55, h * 0.7); }));
  const anaFace = new Face({ seed: 41, skin: '#c99878', hair: '#1d1410', hairline: 0.19, eye: 1.05, pupil: 1, sclera: '#f1ebe0', iris: '#3a2a1c', bags: 'rgba(90,50,40,0.25)', lidCol: '#bb8a6c' });
  const ana = new Puppet({
    dim: { torso: [0.3, 0.52, 0.16], head: [0.18, 0.3, 0.19] },
    tex: { skin: aSkin, side: oat, front: aFront, back: oat, legs: jeans(36), arm: oat, hand: aSkin, shoe, face: lam(anaFace.tex), hairTop: lam(aHair), hairSide: aHairSide, hairBack: lam(aHair) },
    hairExtra: (head, D) => { const bun = box(0.11, 0.09, 0.08, lam(aHair), true); bun.position.set(0, D.head[1] * 0.78, -D.head[2] / 2 - 0.03); head.add(bun); },
  });
  ana.face = anaFace;

  // The man on the road
  const gSkin = lam(skinTex('#c7a184', 51));
  const coat = lam(card(256, 512, '#4f4a2e', 52, (c, w, h, r) => mud(c, w, h, r, 1.4)));
  const coatFront = lam(card(256, 448, '#4f4a2e', 53, (c, w, h, r) => { mud(c, w, h, r, 1); c.fillStyle = 'rgba(25,20,12,0.7)'; c.fillRect(w * 0.48, 0, 6, h); c.fillStyle = '#2a2016'; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(w * 0.42, h * (0.2 + i * 0.2), 7, 0, 7); c.fill(); } }));
  const wetHair = card(128, 256, '#15100c', 54, (c, w, h, r) => hairStrands(c, w, h, r, '#050302', 70));
  const manFace = new Face({ seed: 61, skin: '#c7a184', hair: '#15100c', hairline: 0.16, gaunt: true, bloodshot: true, eye: 1.3, pupil: 0.75, sclera: '#f4dcd8', iris: '#2a2420', bags: 'rgba(110,50,60,0.45)', lidCol: '#b38a6e', strandsOver: true });
  const man = new Puppet({
    coat: true,
    dim: { torso: [0.3, 0.6, 0.17], head: [0.18, 0.33, 0.19] },
    tex: { skin: gSkin, side: coat, front: coatFront, back: coat, legs: lam(card(128, 256, '#2b2620', 55, (c, w, h, r) => mud(c, w, h, r, 0.6))), arm: coat, hand: gSkin, shoe, coat, face: lam(manFace.tex), hairTop: lam(wetHair), hairSide: lam(wetHair), hairBack: lam(wetHair) },
    hairExtra: (head, D) => {
      const hm = lam(wetHair);
      for (const [x, z, len] of [[-0.1, 0.02, 0.22], [0.1, 0.02, 0.24], [-0.1, -0.06, 0.26], [0.1, -0.06, 0.2], [-0.05, 0.105, 0.12], [0.06, 0.105, 0.1]]) {
        const s = box(0.03, len, 0.025, hm); s.position.set(x, D.head[1] - len / 2 + 0.02, z); head.add(s);
      }
    },
  });
  man.face = manFace;
  // torch in right hand
  const torch = new THREE.Group();
  const tb = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.025, 0.22, 8), lam(card(64, 64, '#3a3a3a', 57)));
  torch.add(tb);
  const lens = new THREE.Mesh(new THREE.CircleGeometry(0.03, 12), new THREE.MeshBasicMaterial({ color: 0xfff3d0 }));
  lens.rotation.x = Math.PI / 2; lens.position.y = -0.111; torch.add(lens);
  torch.rotation.x = Math.PI; torch.position.set(0, -0.08, 0.05);
  man.j.wrR.add(torch); man.torch = torch;
  // the sign
  const signMat = lam(null); man.sign = new THREE.Group();
  man.signMat = signMat;
  const signMesh = new THREE.Mesh(new THREE.BoxGeometry(0.72, 0.5, 0.015), [lam(null, { color: 0x9a7650 }), lam(null, { color: 0x9a7650 }), lam(null, { color: 0x9a7650 }), lam(null, { color: 0x9a7650 }), signMat, lam(null, { color: 0x9a7650 })]);
  man.sign.add(signMesh); man.sign.visible = false;
  man.j.torso.add(man.sign); man.sign.position.set(0, 0.22, 0.27);

  // The thing in the back seat
  const grey = lam(card(256, 512, '#6e6b64', 71, (c, w, h, r) => { stains(c, w, h, r, 40); c.strokeStyle = 'rgba(30,28,24,0.5)'; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(0, r() * h); c.lineTo(w, r() * h); c.stroke(); } }));
  const pf = photoFace();
  const upTex = toTex(pf); upTex.repeat.set(1, 0.36); upTex.offset.set(0, 0.64 - 0.0); // top part of photo (y 0..0.64 of canvas = uv 0.36..1)
  upTex.repeat.set(1, 0.64); upTex.offset.set(0, 0.36);
  const loTex = toTex(pf); loTex.repeat.set(1, 0.36); loTex.offset.set(0, 0);
  const inside = new THREE.MeshBasicMaterial({ color: 0x120404 });
  const tornEdge = (() => { const c = canvas(256, 32), x = c.getContext('2d'), r = rng(9); x.fillStyle = '#e8e2d2'; x.beginPath(); x.moveTo(0, 0); for (let i = 0; i <= 32; i++) x.lineTo(i * 8, 8 + r() * 22); x.lineTo(256, 0); x.fill(); const t = toTex(c); return new THREE.MeshLambertMaterial({ map: t, transparent: true, alphaTest: 0.3, side: THREE.DoubleSide }); })();
  const thing = new Puppet({
    dim: { torso: [0.22, 0.72, 0.13], head: [0.21, 0.4, 0.17], neck: 0.13, thigh: 0.62, shin: 0.6 },
    armSegs: [0.34, 0.32, 0.3], fingerLen: 0.09, fingerSegs: true,
    tex: { skin: grey, side: grey, front: grey, back: grey, legs: grey, arm: grey, hand: grey, shoe: grey },
    headBuild: (head, D) => {
      const [w, h, d] = D.head; const hu = h * 0.64, hl = h * 0.36;
      const upper = box(w, hu, d, [grey, grey, grey, inside, lam(upTex), grey], true); upper.position.y = hl + hu / 2; head.add(upper);
      const te = new THREE.Mesh(new THREE.PlaneGeometry(w, 0.03), tornEdge); te.position.set(0, hl - 0.012, d / 2 + 0.002); te.rotation.z = Math.PI; head.add(te);
      const jaw = new THREE.Group(); jaw.position.set(0, hl, -d / 2); head.add(jaw);
      const lower = box(w, hl, d, [grey, grey, inside, grey, lam(loTex), grey]); lower.position.z = d / 2; jaw.add(lower);
      const te2 = new THREE.Mesh(new THREE.PlaneGeometry(w, 0.03), tornEdge); te2.position.set(0, 0.012, d + 0.002); jaw.add(te2);
      const cav = box(w * 0.9, h * 0.5, d * 0.85, inside); cav.position.set(0, hl + 0.02, 0); head.add(cav);
      head.userData.jaw = jaw;
    },
  });
  thing.jaw = thing.j.head.userData.jaw;

  return { mark, ana, man, thing };
}
