// Renderer: 8 sub-samples per frame (motion blur + aperture DOF + sub-pixel AA), post grade, text overlay.
import * as THREE from '../vendor/three.module.js';
import { makeWorld } from './world.js';
import { makeCast } from './puppet.js';
import { Film, FPS, SUBS, shotAt } from './film.js';

const W = 1080, H = 1920;
const params = new URLSearchParams(location.search);
const N = +(params.get('samples') || 8);
const SCALE = +(params.get('scale') || 1);
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);

await document.fonts.load('900 100px Inter'); await document.fonts.load('800 60px Inter'); await document.fonts.load('italic 600 60px Inter');

const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(RW, RH); renderer.autoClear = false;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const world = makeWorld(scene);
const cast = makeCast();
const film = new Film(scene, world, cast);
const cam = film.cam; cam.aspect = W / H;

const rtOpts = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
const sceneRT = new THREE.WebGLRenderTarget(RW, RH, { ...rtOpts, depthBuffer: true });
const accRT = new THREE.WebGLRenderTarget(RW, RH, { ...rtOpts, depthBuffer: false });
const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const quadGeo = new THREE.PlaneGeometry(2, 2);
const vs = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`;
const accMat = new THREE.ShaderMaterial({
  uniforms: { tex: { value: sceneRT.texture }, w: { value: 1 / N } }, vertexShader: vs,
  fragmentShader: `uniform sampler2D tex; uniform float w; varying vec2 vUv; void main(){ gl_FragColor = vec4(texture2D(tex, vUv).rgb * w, 1.); }`,
  blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthTest: false, depthWrite: false,
});
const finMat = new THREE.ShaderMaterial({
  uniforms: { tex: { value: accRT.texture }, uT: { value: 0 }, uExp: { value: 1.25 }, uRes: { value: new THREE.Vector2(RW, RH) } }, vertexShader: vs,
  fragmentShader: `uniform sampler2D tex; uniform float uT, uExp; uniform vec2 uRes; varying vec2 vUv;
    vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14), 0., 1.); }
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main(){
      vec3 c = aces(texture2D(tex, vUv).rgb * uExp);
      float l = dot(c, vec3(.299, .587, .114));
      c = mix(c, c * vec3(.82, .95, 1.15), (1. - l) * .55);
      c = pow(c, vec3(1. / 2.2));
      c = (c - .5) * 1.06 + .5;
      vec2 q = vUv - .5; q.y *= uRes.y / uRes.x * .62;
      c *= mix(.3, 1., smoothstep(.75, .18, length(q)));
      c += (h(vUv * uRes + fract(uT * 7.31) * 113.) - .5) * .065;
      gl_FragColor = vec4(clamp(c, 0., 1.), 1.);
    }`,
  depthTest: false, depthWrite: false,
});
const accQuad = new THREE.Mesh(quadGeo, accMat), finQuad = new THREE.Mesh(quadGeo, finMat);
const accScene = new THREE.Scene(); accScene.add(accQuad);
const finScene = new THREE.Scene(); finScene.add(finQuad);

const out = document.createElement('canvas'); out.width = W; out.height = H; const ctx = out.getContext('2d');

const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
const _r = new THREE.Vector3(), _u = new THREE.Vector3();

function renderFrame(frame) {
  const t = frame / FPS; const sh = shotAt(t);
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  if (sh.id !== 12) {
    renderer.setRenderTarget(accRT); renderer.setClearColor(0x000000, 1); renderer.clear();
    const shutter = 0.5 / FPS;
    for (let k = 0; k < N; k++) {
      const ts = Math.min(Math.max(t + ((k + 0.5) / N - 0.5) * shutter, sh.t0), sh.t1 - 1e-4);
      const { cam: c } = film.update(ts);
      cam.fov = c.fov; cam.position.copy(c.pos); cam.up.set(0, 1, 0); cam.lookAt(c.look); cam.updateMatrixWorld(true);
      // aperture: jitter the eye on a disk, keep the focus point fixed
      const ap = c.ap || 0;
      if (ap > 0) {
        const fp = (c.focus || c.look).clone();
        const a = 2 * Math.PI * halton(k + 1, 2), rr = Math.sqrt(halton(k + 1, 3)) * ap;
        _r.setFromMatrixColumn(cam.matrixWorld, 0); _u.setFromMatrixColumn(cam.matrixWorld, 1);
        cam.position.addScaledVector(_r, Math.cos(a) * rr).addScaledVector(_u, Math.sin(a) * rr);
        cam.lookAt(fp);
      }
      cam.setViewOffset(RW, RH, halton(k + 1, 2) - 0.5, halton(k + 1, 3) - 0.5, RW, RH);
      cam.updateProjectionMatrix();
      if (c.mirror) {
        const C = world.car; C.mirrorFace.visible = false;
        renderer.setRenderTarget(C.mirrorRT); renderer.setClearColor(scene.background, 1); renderer.clear(); renderer.render(scene, C.mirrorCam);
        C.mirrorFace.visible = true;
      }
      renderer.setRenderTarget(sceneRT); renderer.clear(); renderer.render(scene, cam);
      renderer.setRenderTarget(accRT); renderer.render(accScene, quadCam);
    }
    finMat.uniforms.uT.value = frame;
    renderer.setRenderTarget(null); renderer.render(finScene, quadCam);
    ctx.drawImage(renderer.domElement, 0, 0, W, H);
  }
  overlay(t, sh);
  return out.toDataURL('image/jpeg', 0.93);
}

function overlay(t, sh) {
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  if (sh.id === 12) {
    const a = Math.min(1, Math.max(0, (t - 28.3) / 0.5));
    ctx.globalAlpha = a;
    ctx.fillStyle = '#efe7d6'; ctx.font = '900 118px Inter'; ctx.fillText('WILL YOU', W / 2, H / 2 - 150);
    ctx.fillStyle = '#d0281f'; ctx.font = '900 210px Inter'; ctx.fillText('STOP', W / 2, H / 2 + 10);
    ctx.fillStyle = '#efe7d6'; ctx.font = '900 118px Inter'; ctx.fillText('THE CAR?', W / 2, H / 2 + 170);
    ctx.globalAlpha = 1; return;
  }
  for (const s of SUBS) {
    if (t < s.t0 || t >= s.t1) continue;
    const fade = Math.min(1, (t - s.t0) / 0.12, (s.t1 - t) / 0.12);
    ctx.globalAlpha = fade;
    if (s.scream) {
      ctx.font = '900 122px Inter'; ctx.lineWidth = 14; ctx.strokeStyle = 'rgba(0,0,0,0.85)'; ctx.fillStyle = '#e1261c';
      const j = Math.sin(t * 90) * 6;
      ctx.strokeText(s.text, W / 2 + j, H * 0.8); ctx.fillText(s.text, W / 2 + j, H * 0.8);
    } else {
      const y = H * 0.82;
      ctx.font = s.whisper ? 'italic 600 54px Inter' : '800 58px Inter';
      ctx.lineWidth = 10; ctx.strokeStyle = 'rgba(0,0,0,0.8)'; ctx.fillStyle = '#f3eee2';
      ctx.strokeText(s.text, W / 2, y); ctx.fillText(s.text, W / 2, y);
      ctx.font = '700 30px Inter'; ctx.fillStyle = '#c9a36a'; ctx.lineWidth = 6;
      ctx.strokeText(s.who, W / 2, y - 66); ctx.fillText(s.who, W / 2, y - 66);
    }
    ctx.globalAlpha = 1;
  }
}

window.renderFrame = renderFrame;
window.glInfo = () => { const g = renderer.getContext(); const e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : '?'; };
window.ready = true;
