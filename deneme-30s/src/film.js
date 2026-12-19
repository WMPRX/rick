// 30-second trial cut. Every value is a function of film time t (seconds).
import * as THREE from '../vendor/three.module.js';
import { ik2, aim } from './puppet.js';
import { lookSign } from './world.js';

export const FPS = 30, DUR = 30;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const wob = (t, f, s) => Math.sin(t * f + s) * 0.6 + Math.sin(t * f * 2.13 + s * 1.7) * 0.4;

export const SHOTS = [
  { id: 1, t0: 0, t1: 3, name: 'Yolda alçak açı: adam farlara atlar, araba patinaj yapar' },
  { id: 2, t0: 3, t1: 6, name: 'Arka koltuktan, iki kafanın arası' },
  { id: 3, t0: 6, t1: 9, name: 'Uzun geniş plan: minik araba, çamlar, MILE 14, şimşek' },
  { id: 4, t0: 9, t1: 12, name: 'Ön camdan: aynı adam el sallıyor' },
  { id: 5, t0: 12, t1: 13, name: 'Adama yakın: arabanın arkasını gösteriyor' },
  { id: 6, t0: 13, t1: 16, name: "Mark'ın camı: MILE 14 yine geçiyor" },
  { id: 7, t0: 16, t1: 19, name: 'Adam yolda, tabela: LOOK IN THE BACK' },
  { id: 8, t0: 19, t1: 21.5, name: 'Ana aynayı yavaşça eğiyor' },
  { id: 9, t0: 21.5, t1: 24, name: 'Ayna yakın: arka koltuk boş' },
  { id: 10, t0: 24, t1: 26.6, name: 'Gösterge panelinden: ortada karanlık koltuk' },
  { id: 11, t0: 26.6, t1: 27.8, name: 'JUMP SCARE' },
  { id: 12, t0: 27.8, t1: 30, name: 'Siyah: WILL YOU STOP THE CAR?' },
];
export const shotAt = (t) => SHOTS.find(s => t >= s.t0 && t < s.t1) || SHOTS[SHOTS.length - 1];

export const SUBS = [
  { t0: 0.25, t1: 1.8, who: 'ANA', text: 'MARK!! LOOK OUT!' },
  { t0: 3.2, t1: 4.55, who: 'MARK', text: 'Jesus... did you SEE that guy?!' },
  { t0: 4.65, t1: 5.95, who: 'ANA', text: "Don't stop! Just... just DRIVE!" },
  { t0: 9.7, t1: 11.8, who: 'ANA', text: "Mark... that's the SAME guy." },
  { t0: 14.0, t1: 15.2, who: 'MARK', text: "That's marker fourteen... AGAIN!" },
  { t0: 15.3, t1: 16.0, who: 'ANA', text: 'Go FASTER! GO!' },
  { t0: 20.1, t1: 21.4, who: 'ANA', text: 'Mark...', whisper: true },
  { t0: 22.1, t1: 23.8, who: 'MARK', text: "There's... there's nothing there." },
  { t0: 24.3, t1: 25.6, who: 'ANA', text: 'Okay... okay.', whisper: true },
  { t0: 26.68, t1: 27.8, who: '', text: 'STOP THE CAR!', scream: true },
];
const talking = (t, who) => { for (const s of SUBS) if (s.who === who && t >= s.t0 && t < s.t1) return 0.12 + 0.6 * Math.abs(Math.sin(t * 17.3) * Math.sin(t * 7.1 + 1)); return 0; };

const FLASHES = [
  { t: 1.88, d: 0.1, a: 1.6 }, { t: 3.5, d: 0.35, a: 0.5 }, { t: 7.0, d: 0.5, a: 1.4, bolt: true },
  { t: 12.2, d: 0.45, a: 1.2, bolt: true }, { t: 17.25, d: 0.45, a: 0.9 }, { t: 25.15, d: 0.35, a: 0.6 }, { t: 26.6, d: 0.16, a: 1.0 },
];
export function flashAt(t) {
  let f = 0, bolt = 0;
  for (const e of FLASHES) { const x = (t - e.t) / e.d; if (x < 0 || x > 1) continue; const v = e.a * Math.pow(1 - x, 1.3) * (0.62 + 0.38 * Math.cos(x * 31)); f += v; if (e.bolt) bolt = Math.max(bolt, v); }
  return { f, bolt };
}
// distance travelled (the world slides +Z past the car)
const dist = (t) => 13 * t + (t > 13 ? 1.6 * (t - 13) ** 2 : 0);

export class Film {
  constructor(scene, world, cast) {
    Object.assign(this, { scene, W: world, C: world.car, cast });
    const { mark, ana, man, thing } = cast;
    const g = this.C.group;
    for (const p of [mark, ana, thing]) g.add(p.root);
    scene.add(man.root);
    man.signMat.map = lookSign(); man.signMat.needsUpdate = true;
    this.torchLight = new THREE.PointLight(0xffd9a0, 3, 9, 2); man.torch.add(this.torchLight); this.torchLight.position.y = -0.2;
    const tg = new THREE.Sprite(new THREE.SpriteMaterial({ map: world.gt, color: 0xffe2b0, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    tg.scale.set(0.5, 0.5, 1); tg.position.y = -0.13; man.torch.add(tg);
    const tb = new THREE.Mesh(new THREE.ConeGeometry(1.2, 6, 14, 1, true), world.beamMat(0xffe8c0, 0.08)); tb.geometry.translate(0, -3, 0); tb.position.y = -0.12; man.torch.add(tb);
    thing.faceMats = [];
    thing.root.traverse(o => { if (o.isMesh && Array.isArray(o.material)) o.material.forEach(m => { if (m.map && m.map.image && m.map.image.width === 300) { m.emissive = new THREE.Color(0x0c0b0a); thing.faceMats.push(m); } }); });
    this.cam = new THREE.PerspectiveCamera(50, 1080 / 1920, 0.03, 400);
  }

  toWorld(v) { this.C.group.updateMatrixWorld(true); return this.C.group.localToWorld(v.clone()); }

  // Mark's hands on the wheel, Ana's in her lap.
  baseSeats(t) {
    const { mark, ana, thing } = this.cast; const C = this.C;
    for (const [p, s] of [[mark, C.seatMark], [ana, C.seatAna]]) { p.seated(); p.root.position.copy(s); p.root.rotation.set(0, Math.PI, 0); p.root.visible = true; }
    mark.j.torso.rotation.x = 0.06; ana.j.torso.rotation.x = 0.02;
    this.C.group.updateMatrixWorld(true);
    const steer = 0.08 * wob(t, 1.3, 2);
    C.wheel.rotation.z = steer;
    for (const s of ['L', 'R']) {
      const side = s === 'L' ? 1 : -1; // L = local -X = car +X after the 180° turn
      const grip = this.toWorld(V(-0.34 + side * 0.15, 1.13 + side * steer * 0.1, -0.31));
      ik2(mark.j['sh' + s], mark.j['el' + s], grip, this.toWorld(V(-0.34 + side * 0.5, 0.6, 0.3)), 0.3, 0.27);
      mark.j['wr' + s].rotation.set(0.6, 0, 0); mark.curl(s, 1.2);
      const lap = this.toWorld(V(0.34 + side * 0.09, 0.72, -0.08));
      ik2(ana.j['sh' + s], ana.j['el' + s], lap, this.toWorld(V(0.34 + side * 0.5, 0.7, 0.6)), 0.3, 0.27);
      ana.curl(s, 0.5);
    }
    // the thing, hunched in the middle of the back seat, knees to chest
    thing.seated(); thing.root.position.copy(C.seatBack); thing.root.rotation.set(0, Math.PI, 0); thing.root.visible = false;
    for (const s of ['L', 'R']) { thing.rot('hip' + s, -2.2, 0, s === 'L' ? -0.1 : 0.1); thing.rot('kn' + s, 2.5, 0, 0); }
    thing.j.torso.rotation.set(0.5, 0, 0); thing.j.neck.rotation.set(0.0, 0, 0.12); thing.j.head.rotation.set(0.05, 0, 0.14);
    for (const s of ['L', 'R']) { thing.rot('sh' + s, -0.35, 0, s === 'L' ? -0.12 : 0.12); thing.rot('el' + s, -0.3, 0, 0); thing.rot('el2' + s, -0.3, 0, 0); }
    thing.jaw.rotation.x = 0;
  }

  // ----------------------------------------------------------------- per-sample update
  update(t) {
    const { W, C, cast } = this; const { mark, ana, man, thing } = cast;
    const sh = shotAt(t); const u = t - sh.t0; const d = dist(t);
    C.group.position.set(0, 0, 0); C.group.rotation.set(0, 0, 0);
    this.baseSeats(t);
    man.root.visible = false; man.sign.visible = false; man.torch.visible = true; this.torchLight.intensity = 3;
    W.mile.visible = false; W.boltGroup.visible = false;
    C.mirror.rotation.set(0, -0.12, 0);
    let fog = 0.045, ground = false, interior = false;
    const faces = { mark: { lid: 0.2, lookX: 0, mouth: talking(t, 'MARK') }, ana: { lid: 0.2, mouth: talking(t, 'ANA') }, man: { lid: 0.05, wide: 1.1, mouth: 0.2, brow: 0.8 } };
    const blink = (t, s) => (Math.sin(t * 1.7 + s) > 0.985 ? 0.9 : 0);
    let cam;

    switch (sh.id) {
      case 1: { // man leaps into the headlights, car skids past
        ground = true;
        const s = clamp((u + 0.45) / 1.7);
        man.standing(); man.root.visible = true;
        man.root.position.set(lerp(3.4, -2.1, s), Math.sin(Math.PI * s) * 1.25, -17 + 13 * u);
        man.root.rotation.set(0, -Math.PI / 2 + 0.75, (s - 0.5) * 0.4);
        man.rot('hipL', -1.1 + s * 0.6, 0, 0.1); man.rot('knL', 1.3, 0, 0); man.rot('hipR', 0.7, 0, -0.1); man.rot('knR', 1.0, 0, 0);
        man.rot('shL', -2.5, 0, 0.5); man.rot('elL', -0.4, 0, 0); man.rot('shR', -2.0, 0, -0.6); man.rot('elR', -0.3, 0, 0);
        man.j.torso.rotation.x = 0.25; man.j.head.rotation.set(-0.15, 0.4, 0);
        man.curl('L', 0.1); man.spread('L', 0.25);
        faces.man = { lid: 0, wide: 1.25, mouth: 0.9, brow: 1, lookX: 0.6 };
        const sk = sstep(0.85, 2.1, u);
        C.group.rotation.y = -0.42 * sk + 0.06 * Math.sin(u * 9) * sk;
        C.group.position.x = 1.1 * sstep(0.9, 2.6, u);
        thing.root.visible = true;
        faces.mark = { lid: 0, wide: 1.2, mouth: 0.5, brow: 1 }; faces.ana = { lid: 0, wide: 1.2, mouth: talking(t, 'ANA') + 0.3, brow: 1 };
        const cp = V(-3.3, 0.55, -20.2 + 13 * u);
        const mp = man.root.position.clone().add(V(0, 1.1, 0)), cpos = C.group.position.clone().add(V(0, 0.9, -0.6));
        cam = { pos: cp, look: mp.lerp(cpos, sstep(0.9, 1.7, u)), fov: 66, ap: 0.008 };
        break;
      }
      case 2: { // back seat POV between their heads
        interior = true;
        mark.j.head.rotation.set(0, -0.15 * sstep(3.2, 3.5, t) * (1 - sstep(4.5, 4.8, t)), 0);
        ana.j.head.rotation.set(0.05, 0.55 * (1 - sstep(4.6, 5.0, t)), 0);
        faces.ana.lookX = 0.7 * (1 - sstep(4.6, 5, t)); faces.ana.brow = 0.8; faces.ana.lid = 0.05;
        faces.mark = { ...faces.mark, brow: 0.6, lid: 0.1 + blink(t, 1), lookX: -0.3 };
        const p = V(0.0, 1.45, 1.0 - 0.08 * u).add(V(wob(t, 3, 1) * 0.006, wob(t, 2.6, 4) * 0.005, 0));
        cam = { pos: p, look: V(0, 0.75, -12), fov: 80, ap: 0.004, focus: V(0, 1.38, 0.25) };
        break;
      }
      case 3: { // tall wide: tiny car, pines, MILE 14, lightning bolt
        ground = true; fog = 0.022;
        W.mile.visible = true; W.mile.position.set(4.3, 0, -38 + 13 * u); W.mile.rotation.y = Math.PI + 0.6;
        W.boltGroup.visible = true; W.boltGroup.position.set(-22, 70, 160);
        const cz = -46 + 13 * u;
        cam = { pos: V(1.6, 1.4, cz), look: V(0.4, 6.5, cz + 30), fov: 72, ap: 0.0 };
        thing.root.visible = true;
        break;
      }
      case 4: { // through the windscreen: same man, waving
        interior = true; fog = 0.035;
        man.standing(); man.root.visible = true; man.torch.visible = false; this.torchLight.intensity = 0;
        man.root.position.set(0.5, 0, -14.5 + 3 * u); man.root.rotation.set(0, 0.1, 0);
        const wv = Math.sin(t * 7);
        man.j.torso.rotation.x = 0.05;
        for (const s of ['L', 'R']) {
          const sd = s === 'L' ? -1 : 1;
          const tgt = man.root.position.clone().add(V(sd * (0.35 + 0.25 * wv * sd), 2.25 + 0.1 * Math.cos(t * 7), 0.15));
          ik2(man.j['sh' + s], man.j['el' + s], tgt, man.root.position.clone().add(V(sd * 2, 1.0, -1)), 0.3, 0.27);
          man.spread(s, 0.25); man.curl(s, 0.1);
        }
        man.j.head.rotation.set(-0.05, 0, 0.08 * wv);
        faces.man = { lid: 0, wide: 1.25, mouth: 0.75 + 0.2 * Math.sin(t * 9), brow: 1 };
        mark.j.head.rotation.set(0, 0.1 * sstep(10.5, 11, t), 0); ana.j.head.rotation.set(0, 0.25 * sstep(9.6, 10, t), 0);
        faces.ana.lookX = 0.4; faces.ana.brow = 1; faces.mark.brow = 0.8;
        const focus = man.root.position.clone().add(V(0, 1.7, 0));
        cam = { pos: V(0.05, 1.4, 0.6 - 0.1 * u), look: focus.clone().add(V(0, -0.75, 0)), fov: 44, ap: 0.005, focus };
        break;
      }
      case 5: { // close on him: pointing straight at the back of the car
        ground = true; fog = 0.03;
        man.standing(); man.root.visible = true;
        const mz = -6 + 13 * u; man.root.position.set(-4.0, 0, mz); man.root.rotation.set(0, Math.PI / 2 - 0.5, 0);
        man.j.torso.rotation.x = -0.05;
        const rear = this.toWorld(V(0, 1.2, 2.2));
        aim(man.j.shL, rear); man.rot('elL', 0, 0, 0); man.curl('L', 1.4, true);
        man.rot('shR', -0.2, 0, -0.15); man.rot('elR', -0.6, 0, 0);
        man.j.head.rotation.set(0.05, -0.35, 0.05);
        faces.man = { lid: 0, wide: 1.3, mouth: 0.55, brow: 1, lookX: -0.4 };
        W.boltGroup.visible = true; W.boltGroup.position.set(-80, 40, mz + 25);
        const head = V(-4.0, 1.75, mz);
        cam = { pos: V(-2.35, 1.6, mz - 0.6), look: head.clone().add(V(0, -0.12, 0.2)), fov: 46, ap: 0.012, focus: head };
        break;
      }
      case 6: { // Mark's window: MILE 14 slides past again
        interior = true;
        W.mile.visible = true; W.mile.position.set(-4.1, 0, -30 + 13 * u + 1.6 * u * u); W.mile.rotation.y = Math.PI / 2 - 0.3;
        const sp = this.toWorld(W.mile.position.clone().add(V(0, 2.2, 0)));
        mark.j.head.rotation.set(0.05, 0.15 + 0.45 * sstep(14.4, 15.4, t), 0);
        faces.mark = { lid: 0, wide: 1.15, brow: 0.9, mouth: talking(t, 'MARK'), lookX: 0.6 - 0.4 * sstep(14, 15.4, t) };
        const focus = V(-0.34, 1.42, 0.2);
        cam = { pos: V(0.16, 1.42, -0.46), look: V(-0.62, 1.36, 0.3), fov: 64, ap: 0.004, focus };
        break;
      }
      case 7: { // he stands still in the road, holding the sign
        fog = 0.03;
        man.standing(); man.root.visible = true; man.torch.visible = false; this.torchLight.intensity = 0; man.sign.visible = true;
        const mz = -40 + 12 * u - 1.5 * u * u; man.root.position.set(0.2, 0, mz); man.root.rotation.set(0, 0, 0);
        man.root.updateMatrixWorld(true);
        for (const s of ['L', 'R']) {
          const sd = s === 'L' ? -1 : 1;
          const tgt = man.sign.localToWorld(V(sd * 0.3, 0.02, -0.02));
          ik2(man.j['sh' + s], man.j['el' + s], tgt, man.root.position.clone().add(V(sd * 1.5, 0.6, -0.5)), 0.3, 0.27);
          man.curl(s, 1.0);
        }
        man.j.head.rotation.set(0.12, 0, 0.12);
        faces.man = { lid: 0, wide: 1.25, mouth: 0.12, brow: 0.6, lookY: 0.1 };
        const focus = V(0.2, 1.3, mz);
        cam = { pos: V(0.0, 1.08, -2.6), look: focus, fov: lerp(30, 17, sstep(0, 3, u)), ap: 0.004, focus };
        break;
      }
      case 8: { // Ana slowly tilts the mirror
        interior = true;
        const tilt = lerp(-0.12, 0.3, sstep(0.2, 2.2, u)); C.mirror.rotation.set(0.05, tilt, 0);
        C.group.updateMatrixWorld(true);
        const grip = C.mirror.localToWorld(V(0.15, -0.02, 0.0));
        ana.j.torso.rotation.set(0.12, 0, 0);
        ana.j.head.rotation.set(-0.12, 0.35, 0);
        ik2(ana.j.shR, ana.j.elR, grip, this.toWorld(V(0.7, 0.9, -0.2)), 0.3, 0.27); ana.curl('R', 0.9);
        faces.ana = { lid: 0.05, wide: 1.1, brow: 1, mouth: talking(t, 'ANA') * 0.4, lookX: 0.55, lookY: -0.6 };
        const focus = this.toWorld(V(0.34, 1.42, 0.17));
        const mp8 = this.toWorld(V(0, 1.54, -0.3));
        cam = { pos: V(0.5, 1.56, 0.52), look: mp8.clone().add(V(0.12, -0.1, 0)), fov: 54, ap: 0.003, focus: mp8, mirror: true };
        break;
      }
      case 9: { // the mirror, close: the back seat is empty
        interior = true;
        C.mirror.rotation.set(0.05, 0.3 + 0.05 * Math.sin(u * 0.8), 0);
        faces.mark = { lid: 0, wide: 1.1, brow: 1, mouth: talking(t, 'MARK'), lookX: -0.5, lookY: -0.4 };
        const mpos = this.toWorld(V(0, 1.56, -0.3));
        cam = { pos: V(0.03, 1.5, 0.06 - 0.03 * u), look: mpos, fov: 40, ap: 0.0015, focus: mpos, mirror: true };
        break;
      }
      case 10: { // from the dashboard: both at the edges, the dark seat in the middle
        interior = true;
        thing.root.visible = true;
        mark.j.head.rotation.set(0.05, -0.05, 0); ana.j.head.rotation.set(0.05, 0.05, 0);
        faces.mark = { lid: 0, wide: 1.15, brow: 1, lookX: 0.2, mouth: 0.05 };
        faces.ana = { lid: 0.05, wide: 1.1, brow: 1, lookX: -0.2, mouth: talking(t, 'ANA') * 0.5 };
        this.C.dome.intensity = 0.05;
        const focus = V(0, 1.2, 1.25);
        W.hemi.userData.k = 0.33;
        cam = { pos: V(0, 1.24, -0.52 + 0.08 * u), look: V(0, 1.12, 1.4), fov: 90, ap: 0.004, focus };
        break;
      }
      case 11: { // JUMP SCARE
        interior = true;
        thing.root.visible = true;
        const k = sstep(0.0, 0.32, u);
        thing.root.position.set(0, lerp(0.62, 0.72, k), lerp(1.36, 0.82, k));
        thing.rot('hipL', lerp(-2.2, -1.2, k), 0, -0.1); thing.rot('hipR', lerp(-2.2, -1.2, k), 0, 0.1);
        thing.j.torso.rotation.set(lerp(0.5, 0.85, k), 0, 0.05 * Math.sin(u * 40));
        thing.j.neck.rotation.set(lerp(0.0, -0.75, k), 0, lerp(0.12, 0.0, k));
        thing.j.head.rotation.set(lerp(0.05, -0.35, k), 0, lerp(0.14, -0.08, k));
        const camP = V(0, 1.24, -0.32);
        for (const s of ['L', 'R']) {
          const sd = s === 'L' ? -1 : 1;
          thing.rot('sh' + s, lerp(-0.35, -2.0, k), 0, sd * lerp(0.12, 0.7, k)); thing.rot('el' + s, lerp(-0.3, -0.3, k), 0, 0); thing.rot('el2' + s, lerp(-0.3, -0.2, k), 0, 0);
          thing.curl(s, lerp(1.0, 0.25, k)); thing.spread(s, 0.3 * k);
        }
        thing.jaw.rotation.x = 0.8 * sstep(0.06, 0.3, u) + 0.06 * Math.sin(u * 55) * k;
        for (const m of thing.faceMats) m.emissive.setRGB(0.03 + 0.1 * k, 0.03 + 0.095 * k, 0.03 + 0.09 * k);
        W.key.position.copy(this.toWorld(V(0.15, 1.45, -0.4))); W.key.intensity = 0.2 + 0.9 * k;
        mark.j.head.rotation.set(0, 0.35 * k, 0.15 * k); ana.j.head.rotation.set(0, -0.35 * k, -0.15 * k);
        faces.mark = { lid: 0, wide: 1.3, brow: 1, mouth: 0.8 * k }; faces.ana = { lid: 0, wide: 1.3, brow: 1, mouth: 0.9 * k };
        const shake = 0.012 * k;
        thing.root.updateMatrixWorld(true); const hp = thing.j.head.localToWorld(V(0, 0.2, 0));
        cam = { pos: camP.clone().add(V(wob(t, 41, 1) * shake, wob(t, 37, 3) * shake, 0)), look: V(0, 1.15, 1.4).lerp(hp, k), fov: lerp(90, 70, k), ap: 0.0 };
        break;
      }
      default: cam = { pos: V(0, 1, 0), look: V(0, 1, -1), fov: 50, black: true };
    }
    if (sh.id !== 10 && sh.id !== 11) this.C.dome.intensity = 0.6;
    for (const m of thing.faceMats) if (sh.id !== 11) m.emissive.setRGB(0.025, 0.024, 0.022);
    if (sh.id !== 11) W.key.intensity = 0;

    // faces
    for (const [p, key] of [[mark, 'mark'], [ana, 'ana'], [man, 'man']]) {
      const f = faces[key]; if (f.lid === undefined) f.lid = 0.15;
      if (key !== 'man') f.lid = Math.max(f.lid, blink(t, key === 'mark' ? 0 : 2.3));
      if (p.root.visible) p.face.draw(f);
    }

    // world sliding past
    const tr = W.trees, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3();
    for (let i = 0; i < W.treeN; i++) {
      const T = tr[i]; const z = ((T.z0 + d) % 260 + 260) % 260 - 200;
      q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), T.rot); sc.setScalar(T.s * 1.4);
      m4.compose(V(T.x, 0, z), q, sc); W.pines.setMatrixAt(i, m4);
    }
    W.pines.instanceMatrix.needsUpdate = true;
    W.roadTex.offset.y = d / 16; W.dirtT.offset.y = d / 10;
    for (const w of C.wheels) w.rotation.x = -d / 0.34;

    // wipers + glass
    const wp = (t / 1.25) % 1, wa = 2.6 * (wp < 0.5 ? wp * 2 : 2 - wp * 2);
    for (const w of C.wipers) w.rotation.z = wa;
    if (interior) { C.drops.draw(t); C.sideDrops.draw(t * 0.25); }
    W.moon.intensity = interior ? 0.12 : 0.5;

    // lightning
    const { f, bolt } = flashAt(t);
    W.bolt.intensity = f * 6; W.hemi.intensity = 0.45 * (W.hemi.userData.k ?? 1) + f * 3.2; W.hemi.userData.k = 1;
    const fc = W.fogBase.clone().lerp(new THREE.Color(0x6a7da0), clamp(f * 0.55));
    this.scene.fog.color.copy(fc); this.scene.background.copy(fc); this.scene.fog.density = fog;
    W.boltMat.opacity = clamp(bolt * 1.2); W.boltGlow.material.opacity = clamp(bolt * 0.8);

    // rain (relative to the camera)
    const rv = ground ? 0 : 13 + (t > 13 ? 3.2 * (t - 13) : 0);
    const dir = V(1.5, -9, rv).normalize(); const rq = new THREE.Quaternion().setFromUnitVectors(V(0, -1, 0), dir);
    const Rx = 18, Ry = 12, Rz = 32; const P = cam.pos; const one = V(1, 1, 1), zero = V(0, 0, 0);
    const fr = (x) => x - Math.floor(x);
    for (let i = 0; i < W.rainN; i++) {
      const [a, b, c] = W.rainSeed[i];
      const x = P.x + (fr(a + 1.5 * t / Rx) - 0.5) * Rx, y = P.y + (fr(b - 9 * t / Ry) - 0.5) * Ry, z = P.z + (fr(c + rv * t / Rz) - 0.5) * Rz;
      const inCar = Math.abs(x - C.group.position.x) < 1.0 && y < 1.85 && Math.abs(z) < 2.4;
      m4.compose(V(x, y, z), rq, (y < 0 || inCar) ? zero : one); W.rain.setMatrixAt(i, m4);
    }
    W.rain.instanceMatrix.needsUpdate = true;
    W.rain.material.opacity = 0.28 + f * 0.3;

    // mirror camera (shows an empty back seat — the thing is hidden from it)
    if (cam.mirror) {
      C.group.updateMatrixWorld(true);
      const mp = C.mirror.getWorldPosition(V(0, 0, 0));
      const n = V(0, 0, 1).applyQuaternion(C.mirror.getWorldQuaternion(new THREE.Quaternion()));
      C.mirrorCam.position.copy(mp); C.mirrorCam.lookAt(mp.clone().add(V(n.x * 2.5 - 0.15, -0.42, 1.6 + n.z * 0.4)));
    }
    return { cam, sh, flash: f };
  }
}
