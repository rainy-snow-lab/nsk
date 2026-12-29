// The staging of the New Year evening (story.js): scenes with a camera of their own, gestures of the people, chapter titles, a quiet tune under the talk, the old postcard and the pictures of the evening.
import { Rig, mkSkel } from './pose.js';
const hyp = Math.hypot, PI = Math.PI, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), ease = t => t * t * (3 - 2 * t);
const el = (q, c, x) => { const e = document.createElement(q); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };

// ------------------------------------------------------------------ gestures: a walker's pose is bent by the arms and the head
// Model axes: x = its left, y up, z forward. 7-9 the left arm, 15-17 the right one. T(t) gives the places of the hands; w = how much of the gesture is there (0..1)
const G2 = {
  // the elbow stays low and bent, the hand is at the shoulder: a straight raised arm must never be seen in this game
  wave: t => ({ L: [0.35 + 0.05 * Math.sin(t * 8.5), 1.47, 0.24], lh: [0.35, -1, -0.15], lf: [0.32 * Math.sin(t * 8.5), 1, 0.08], ln: [0, 0.05, 1] }),
  cold: t => { const k = 0.012 * Math.sin(t * 13); return { L: [0.05, 1.33 + k, 0.23], R: [-0.05, 1.33 - k, 0.23], lh: [0.8, -0.8, 0], rh: [-0.8, -0.8, 0], lf: [-0.25, 1, 0.1], rf: [0.25, 1, 0.1], ln: [-1, 0, 0], rn: [1, 0, 0], hd: 0.22 }; },
  // an open hand, palm up, at the height of the waist
  point: t => ({ L: [0.34, 1.12 + 0.015 * Math.sin(t * 2), 0.36], lh: [0.35, -1, -0.35], lf: [0.45, 0.25, 1], ln: [0, 1, -0.2] }),
  // a sip from a paper cup held in the right hand
  sip: t => { const k = clamp(Math.sin(clamp(t / 2.6, 0, 1) * PI) * 1.7, 0, 1); return { R: [-0.20 + 0.10 * k, 1.12 + 0.33 * k, 0.30 - 0.09 * k], rh: [-0.6, -1, -0.2], rf: [0.55, 0.25, 0.8], rn: [0.6, 0, -0.5], hd: -0.10 * k }; },
  phone: t => ({ R: [-0.12, 1.33 + 0.01 * Math.sin(t * 1.7), 0.33], rh: [-0.4, -1, -0.2], rf: [0.1, 1, 0.25], rn: [0, 0.2, -1] }),
  clap: t => { const k = 0.035 + 0.13 * Math.abs(Math.sin(t * 9)); return { L: [k, 1.3, 0.34], R: [-k, 1.3, 0.34], lh: [0.8, -0.8, 0], rh: [-0.8, -0.8, 0], lf: [0, 0.8, 0.6], rf: [0, 0.8, 0.6], ln: [-1, 0, 0], rn: [1, 0, 0] }; },
  cheer: t => { const k = 0.035 * Math.sin(t * 8); return { L: [0.27, 1.46 + k, 0.25], R: [-0.27, 1.46 - k, 0.25], lh: [0.5, -1, -0.1], rh: [-0.5, -1, -0.1], lf: [0, 1, 0.15], rf: [0, 1, 0.15], ln: [-1, 0, 0.2], rn: [1, 0, 0.2], hop: 0.03 * Math.abs(Math.sin(t * 8)) }; },
  hug: () => ({ L: [0.17, 1.36, 0.43], R: [-0.19, 1.24, 0.43], lh: [1, -0.2, 0], rh: [-1, -0.2, 0], lf: [-0.75, 0.1, 0.5], rf: [0.75, 0.1, 0.5], ln: [0, 0, -1], rn: [0, 0, -1], hd: 0.1 }),
  spark: t => ({ R: [-0.3 + 0.07 * Math.sin(t * 2.3), 1.5 + 0.05 * Math.sin(t * 3.1), 0.42], rh: [-0.8, -0.6, 0], rf: [0, 0.75, 0.6], rn: [0.8, 0, -0.3] }),
  card: () => ({ L: [0.1, 1.2, 0.34], R: [-0.1, 1.2, 0.34], lh: [0.8, -0.8, -0.1], rh: [-0.8, -0.8, -0.1], lf: [-0.4, 0.7, 0.5], rf: [0.4, 0.7, 0.5], ln: [0, 0.4, -1], rn: [0, 0.4, -1], hd: 0.34 }),
  push: t => ({ L: [0.17, 0.98 + 0.03 * Math.sin(t * 5), 0.5], R: [-0.17, 0.98 - 0.03 * Math.sin(t * 5), 0.5], lh: [0.8, -0.6, -0.2], rh: [-0.8, -0.6, -0.2], lf: [0, 0.6, 0.8], rf: [0, 0.6, 0.8], ln: [0, -0.5, 1], rn: [0, -0.5, 1], hd: 0.2 }),
  raise: () => ({ L: [0.22, 1.22, 0.42], R: [-0.22, 1.22, 0.42], lh: [0.8, -0.7, 0], rh: [-0.8, -0.7, 0], lf: [-0.2, 0.7, 0.7], rf: [0.2, 0.7, 0.7], ln: [-0.6, 0.6, 0], rn: [0.6, 0.6, 0] }),
  ball: t => ({ R: [-0.12, 1.24 + 0.012 * Math.sin(t * 3), 0.4], rh: [-0.9, -0.6, 0], rf: [0.25, 0.1, 1], rn: [0, 1, 0], hd: 0.18 }),
  bag: () => ({ R: [-0.27, 0.86, -0.06], rh: [-0.4, 0, -1], rf: [0, -1, 0.05], rn: [1, 0, 0] }),
  // u of the throw: 0 the arm goes back, 1 the ball leaves the hand
  throw: t => { const u = clamp(t / 0.42, 0, 1), k = u < 0.6 ? ease(u / 0.6) : 1 - ease((u - 0.6) / 0.4) * 1; return { R: u < 0.6 ? [-0.3 - 0.12 * k, 1.35 + 0.35 * k, 0.15 - 0.4 * k] : [-0.42 + 0.3 * (1 - k), 1.7 - 0.12 * (1 - k), -0.25 + 0.85 * (1 - k)], rh: [-1, -0.2, -0.3], rf: [0, 0.8, 0.5], rn: [0, 0, 1] }; },
  // looking at the watch on the left wrist; arms spread for balance; a telephone held out in front of oneself
  watch: t => ({ L: [0.04, 1.27 + 0.006 * Math.sin(t * 2), 0.3], lh: [1, -0.5, 0.1], lf: [-1, 0.12, 0.1], ln: [0, 0.8, -0.6], hd: 0.3 }),
  arms: t => ({ L: [0.68, 1.36 + 0.1 * Math.sin(t * 5.3), 0.05], R: [-0.68, 1.36 + 0.1 * Math.sin(t * 5.3 + 2.4), 0.05], lh: [0.3, -1, -0.2], rh: [-0.3, -1, -0.2], lf: [1, 0.1, 0.1], rf: [-1, 0.1, 0.1], ln: [0, -1, 0], rn: [0, -1, 0] }),
  selfie: t => ({ R: [-0.44, 1.6 + 0.01 * Math.sin(t * 1.3), 0.52], rh: [-0.6, -0.8, 0], rf: [0.1, 0.8, 0.5], rn: [0, 0.2, -1] }),
  duck: () => ({ L: [0.16, 1.5, 0.22], R: [-0.16, 1.5, 0.22], lh: [1, -0.5, 0], rh: [-1, -0.5, 0], hd: 0.5 }),
};
export function createBody(W) {
  const { THREE } = W;
  // o: g gesture, gt its time, nod 0..1 (speaking), look = turn of the head, fl = the bouquet (an object kept in the right hand), it = a thing in the right hand
  return function body(p, m, o) {
    if (p.rigM !== m) { p.rig = new Rig(W.joints(m)); p.sk = mkSkel(THREE); p.rigM = m; }
    const r = p.rig.from(m.skeleton.boneMatrices), q = o.g && G2[o.g] ? G2[o.g](o.gt) : null, w = q ? ease(clamp(o.w ?? o.gt / 0.35, 0, 1)) : 0, mix = (a, b) => a.map((v, i) => v + (b[i] - v) * w), t = o.t || 0;
    if (o.nod) { r.rot(5, [1, 0, 0], 0.05 * Math.sin(t * 5.1) * o.nod); r.rot(5, [0, 0, 1], 0.045 * Math.sin(t * 2.3) * o.nod); r.rot(3, [0, 1, 0], 0.03 * Math.sin(t * 1.7) * o.nod); }
    if (o.look) { r.rot(4, [0, 1, 0], clamp(o.look, -1, 1) * 0.35); r.rot(5, [0, 1, 0], clamp(o.look, -1, 1) * 0.4); }
    // a light run: leaning forward, the elbows bent, the hands swinging as they swung in the step
    if (o.jog) { const k = o.jog; r.rot(1, [1, 0, 0], 0.13 * k); for (const [a, b, h, s] of [[7, 8, 9, 1], [15, 16, 17, -1]]) { if (s < 0 && o.fl) continue; const p0 = r.pos(h), T = [s * 0.2, 1.12 + Math.max(0, p0[2]) * 0.35, 0.16 + p0[2] * 0.75]; r.ik(a, b, h, p0.map((v, i) => v + (T[i] - v) * k), [s * 0.5, -0.3, -1]); } }
    if (q && q.hd) r.rot(5, [1, 0, 0], q.hd * w);
    if (o.fl) { const c = r.pos(3); r.ik(15, 16, 17, [-0.1, c[1] - 0.17, c[2] + 0.27], [-0.8, -0.7, -0.1]); const h = r.pos(17); r.palm(17, [0.75, 0.25, 0.6], [0.45, 0, -0.9]); o.fl.position.set(h[0] + 0.035, h[1] + 0.09, h[2] + 0.05); o.fl.rotation.set(0.32, 0, -0.12); }
    if (q) { if (q.L) { r.ik(7, 8, 9, mix(r.pos(9), q.L), q.lh); if (q.lf && w > 0.6) r.palm(9, q.lf, q.ln); } if (q.R && !o.fl) { r.ik(15, 16, 17, mix(r.pos(17), q.R), q.rh); if (q.rf && w > 0.6) r.palm(17, q.rf, q.rn); } if (q.hop) r.move(0, q.hop * w, 0); }
    if (o.it) { const h = r.pos(17); o.it.position.set(h[0], h[1] - 0.02, h[2] + 0.02); }
    m.skeleton = p.sk.set(r); return r;
  };
}

// ------------------------------------------------------------------ the camera of a scene
export function createCine(W) {
  const { THREE, camera, player } = W, css = el('style');
  css.textContent = `#cnA,#cnB{position:fixed;left:0;right:0;height:10vh;background:#04060c;z-index:4;pointer-events:none;transition:transform .55s cubic-bezier(.2,.7,.2,1)}#cnA{top:0;transform:translateY(-102%)}#cnB{bottom:0;transform:translateY(102%)}body.cine #cnA,body.cine #cnB{transform:none}
body.cine #hud,body.cine #map,body.cine #hint,body.cine #keys,body.cine #board,body.cine #goal,body.cine #speed,body.cine #say,body.cine #bS,body.cine #talk,body.cine #touch>*{visibility:hidden!important}body.cine #tip,body.cine #stc,body.cine #phn,body.cine #bZ,body.cine #job,body.cine #jobc,body.titled #stc,body.titled #tip{display:none!important}body.titled #goal,body.titled #hint{visibility:hidden}
#cnS{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:calc(5vh - 17px);z-index:6;display:none;font:600 13.5px/1 "Segoe UI",Roboto,system-ui,sans-serif;color:#dfe5f2;background:#ffffff1c;border:0;border-radius:9px;min-height:34px;padding:0 13px;cursor:pointer;touch-action:manipulation}#cnS kbd{font:inherit;color:#fff;background:#ffffff38;border:0;box-shadow:none;text-shadow:none;border-radius:5px;padding:3px 7px;margin-left:9px}body.touch #cnS kbd{display:none}body.cine #cnS{display:block}body.noskip #cnS{display:none!important}#cnS:focus-visible{outline:2px solid #fff;outline-offset:2px}
#cnT{position:fixed;left:0;right:0;top:19vh;z-index:5;text-align:center;color:#fff6e2;pointer-events:none;opacity:0;transform:translateY(10px);transition:opacity 1s,transform 1.4s;text-shadow:0 2px 18px #000b,0 0 40px #0008;padding:0 16px}#cnT.on{opacity:1;transform:none}#cnT small{display:block;font:600 clamp(13px,1.7vw,18px)/1.3 "Segoe UI",Roboto,system-ui,sans-serif;color:#ffd99a}#cnT b{display:block;font:500 clamp(30px,5.6vw,68px)/1.12 Georgia,"Times New Roman",serif;margin-top:4px}#cnT i{display:block;width:92px;height:2px;margin:14px auto 0;background:#ffd99a;opacity:.8}
.photo #cnT,.setopen #cnT{display:none}@media (max-height:520px){#cnT{top:15vh}}@media (max-width:520px){#cnA,#cnB{height:8vh}}@media (prefers-reduced-motion:reduce){#cnA,#cnB,#cnT{transition-duration:.01s}}`; document.head.append(css);
  const bA = el('div'), bB = el('div'), sk = el('button', '', 'Пропустить сцену'), tt = el('div'), t1 = el('small'), t2 = el('b'); bA.id = 'cnA'; bB.id = 'cnB'; sk.id = 'cnS'; sk.type = 'button'; sk.append(el('kbd', '', 'X')); tt.id = 'cnT'; tt.append(t1, t2, el('i')); document.body.append(bA, bB, sk, tt); sk.addEventListener('click', e => { e.stopPropagation(); sk.blur(); C.onSkip && C.onSkip(); });
  let on = false, sh = null, t = 0, tm = 0; const H = { x: 0, z: 0, yaw: 0 }, F = { x: 0, z: 0, yaw: 0 };   // H the hero, F the one he talks to
  const clear = (x, z, r = 0.25) => !W.blocked(x, z, r), sees = (ax, az, bx, bz) => { for (const k of [0.2, 0.35, 0.5, 0.65, 0.8]) if (!clear(ax + (bx - ax) * k, az + (bz - az) * k, 0.1)) return false; return true; };
  // the camera stands cy above the ground of the person it looks at, not above its own
  function put(cx, cy, cz, tx, ty, tz, fov) { const g = W.hD(tx, tz) - W.hD(cx, cz); camera.position.set(cx, Math.max(0.3, cy + g), cz); camera.lookAt(tx, ty + g, tz); W.fov(fov); }
  // the first free place of several: both sides, then nearer
  function pick(f) { for (const k of [1, 0.75, 0.5]) for (const s of [side, -side]) { const p = f(s, k); if (clear(p[0], p[1]) && sees(p[0], p[1], p[2], p[3]) && (!p[4] || sees(p[0], p[1], H.x, H.z) && sees(p[0], p[1], F.x, F.z))) { return { s, k }; } } return { s: side, k: 0.5 }; }
  let side = 1, cut = false; const S = {
    // over the hero's shoulder at the friend, and the other way round
    a: o => { const ux = F.x - H.x, uz = F.z - H.z, l = hyp(ux, uz) || 1, e = [ux / l, uz / l], P = (s, k) => [H.x - e[0] * 0.05 + e[1] * 0.46 * s * k, H.z - e[1] * 0.05 - e[0] * 0.46 * s * k, F.x, F.z]; const c = sh.c || (sh.c = pick(P)), p = P(c.s, c.k), d = Math.min(0.16, t * 0.025); put(p[0] + e[0] * d, 1.6, p[1] + e[1] * d, F.x - e[1] * 0.14 * c.s, F.ey || 1.47, F.z + e[0] * 0.14 * c.s, 40); },
    m: o => { const ux = H.x - F.x, uz = H.z - F.z, l = hyp(ux, uz) || 1, e = [ux / l, uz / l], P = (s, k) => [F.x - e[0] * 0.05 - e[1] * 0.46 * s * k, F.z - e[1] * 0.05 + e[0] * 0.46 * s * k, H.x, H.z]; const c = sh.c || (sh.c = pick(P)), p = P(c.s, c.k), d = Math.min(0.16, t * 0.025); put(p[0] + e[0] * d, 1.62, p[1] + e[1] * d, H.x + e[1] * 0.14 * c.s, 1.53, H.z - e[0] * 0.14 * c.s, 40); },
    // both from the side
    two: o => { const mx = (H.x + F.x) / 2, mz = (H.z + F.z) / 2, ux = F.x - H.x, uz = F.z - H.z, l = hyp(ux, uz) || 1, D = o.d || 3, P = (s, k) => [mx + uz / l * D * s * k, mz - ux / l * D * s * k, mx, mz, 1]; const c = sh.c || (sh.c = pick(P)), a = (o.sw ?? 0.05) * Math.sin(t * 0.35), p = P(c.s, c.k), dx = p[0] - mx, dz = p[1] - mz, ca = Math.cos(a), sa = Math.sin(a), z = 1 - Math.min(0.12, t * 0.012); put(mx + (dx * ca - dz * sa) * z, o.y || 1.5, mz + (dx * sa + dz * ca) * z, mx, o.ty || 1.28, mz, o.fov || 38); },
    // from behind the two at what they look at: o.x, o.z, o.y
    see: o => { const mx = (H.x + F.x) / 2, mz = (H.z + F.z) / 2, dx = o.x - mx, dz = o.z - mz, l = hyp(dx, dz) || 1, e = [dx / l, dz / l], D = o.d || 3.4, P = (s, k) => [mx - e[0] * D * k + e[1] * 0.5 * s, mz - e[1] * D * k - e[0] * 0.5 * s, mx, mz]; const c = sh.c || (sh.c = pick(P)), p = P(c.s, c.k), q = Math.min(0.5, t * 0.05); const X = p[0] + e[0] * q, Z = p[1] + e[1] * q, far = Math.min(l, 30), k = far / l; put(X, o.h || 1.75, Z, X + (o.x - X) * k, (o.h || 1.75) + ((o.y || 8) - 1.75) * k, Z + (o.z - Z) * k, o.fov || 52); },
    // a fixed place, slowly moving from a to b: [x, y, z], looking from A to B
    pan: o => { const k = ease(clamp(t / (o.t || 6), 0, 1)), m = (a, b) => a.map((v, i) => v + (b[i] - v) * k), c = m(o.a, o.b || o.a), l = m(o.A, o.B || o.A); put(c[0], c[1], c[2], l[0], l[1], l[2], o.fov || 50); },
    orbit: o => { const a = o.a0 + t * o.v; put(o.x + Math.sin(a) * o.r, o.y, o.z + Math.cos(a) * o.r, o.x, o.ty, o.z, o.fov || 50); },
    // worked out by the story itself: f(t) gives the camera, what it looks at and the lens
    fn: o => { const q = o.f(t); put(q[0], q[1], q[2], q[3], q[4], q[5], q[6] || 48); },
    // ahead of somebody who walks: p {x, z, yaw}
    track: o => { const p = o.p, a = p.yaw + (o.o ?? 0.35), D = o.d || 3; put(p.x + Math.sin(a) * D, o.y || 1.5, p.z + Math.cos(a) * D, p.x, o.ty || 1.3, p.z, o.fov || 40); },
  };
  const C = { H, F, get on() { return on; }, get kind() { return sh ? sh.k : ''; }, get t() { return t; }, get look() { return sh && sh.o; }, onSkip: null, G2,
    own: 0, fresh() { sh = null; },   // own: the scene belongs to nils.js, story.js leaves its keys alone
    begin(s = 1) { side = s; if (!on) { on = true; document.body.classList.add('cine'); W.lock(true); } sh = null; t = 0; },
    shot(k, o = {}) { if (sh && sh.k === k && k.length < 4 && !o.new) return; sh = { k, o }; t = 0; cut = true; },
    end() { if (!on) return; on = false; sh = null; document.body.classList.remove('cine'); W.lock(false); W.near(false); },
    // called instead of the walk of the player
    hold(dt) { if (!on) return false; t += dt; W.fill(0.38); cut = false; if (sh) S[sh.k](sh.o); W.near(true); return true; },
    // the shot was changed after the camera had been placed: once more, or somebody already hidden for the new shot is missing from the last picture of the old one
    late() { if (!on || !cut || !sh) return; cut = false; S[sh.k](sh.o); },
    title(a, b, s = 5) { t1.textContent = a; t2.textContent = b; tt.classList.add('on'); document.body.classList.add('titled'); clearTimeout(tm); tm = setTimeout(C.untitle, s * 1000); W.chord([392, 494, 587, 784], 0.045); }, untitle() { clearTimeout(tm); tt.classList.remove('on'); document.body.classList.remove('titled'); } };
  return C;
}

// ------------------------------------------------------------------ a tune under the scenes: slow broken chords of a celesta, made up for the game
export function createScore(W) {
  const CH = { warm: [[57, 64, 69, 72, 76], [53, 60, 69, 72, 77], [48, 60, 67, 72, 76], [55, 62, 67, 71, 74]], hope: [[48, 60, 64, 67, 72], [57, 60, 64, 69, 76], [53, 60, 65, 69, 77], [55, 62, 65, 71, 79]], joy: [[53, 65, 69, 72, 77], [48, 64, 67, 72, 79], [50, 65, 69, 74, 81], [46, 65, 70, 74, 82]] }, ORD = [0, 1, 2, 3, 4, 3, 2, 3], f = n => 440 * 2 ** ((n - 69) / 12);
  let k = null, n = 0, at = 0; return { get on() { return !!k; }, play(x) { if (k === x) return; k = x; n = 0; at = 0; }, stop() { k = null; },
    update(dt) { if (!k || (at -= dt) > 0) return; const st = k === 'joy' ? 0.24 : 0.36; at += st; if (at < -st) at = 0; const c = CH[k][(n >> 3) % 4], i = ORD[n % 8], v = (i ? 0.02 : 0.034) * (0.8 + Math.random() * 0.4); W.tone(f(c[i]), v, i ? 1.5 : 2.8, 0.02, 'triangle'); W.tone(f(c[i] + 12), v * 0.35, 0.9, 0.02); if (n % 16 === 12) W.tone(f(c[4] + 12), 0.016, 2.2, 0.2); n++; } };
}

// ------------------------------------------------------------------ the postcard of 1961: drawn by the program
export const CARD = { front: null, back: null };
export function drawCard(side) {
  if (CARD[side]) return CARD[side]; const c = el('canvas'); c.width = 960; c.height = 640; const g = c.getContext('2d'), rnd = (s => () => (s = s * 16807 % 2147483647) / 2147483647)(1961);
  if (side === 'front') { let q = g.createLinearGradient(0, 0, 0, 640); q.addColorStop(0, '#1f3557'); q.addColorStop(0.55, '#5d7693'); q.addColorStop(1, '#d9c9ab'); g.fillStyle = q; g.fillRect(0, 0, 960, 640); q = g.createRadialGradient(735, 130, 8, 735, 130, 130); q.addColorStop(0, '#fff2cc'); q.addColorStop(0.24, '#f7e3b0'); q.addColorStop(0.27, '#f7e3b033'); q.addColorStop(1, '#f7e3b000'); g.fillStyle = q; g.fillRect(580, 0, 380, 300);
    // the theatre: the great dome, the wings, the portico with twelve columns
    g.fillStyle = '#9c8a6c'; g.beginPath(); g.ellipse(520, 322, 196, 122, 0, Math.PI, 0); g.fill(); g.strokeStyle = '#7d6d53'; g.lineWidth = 3; for (let i = 1; i < 8; i++) { g.beginPath(); g.ellipse(520, 322, 196 * Math.abs(Math.cos(i * PI / 8)), 122, 0, Math.PI, 0); g.stroke(); } g.fillStyle = '#b7a583'; g.fillRect(508, 180, 24, 24); g.fillStyle = '#c9b893'; g.fillRect(300, 316, 440, 130); g.fillStyle = '#d9c9a6'; g.fillRect(376, 300, 288, 148); g.fillStyle = '#efe1c0'; g.fillRect(366, 292, 308, 20); g.beginPath(); g.moveTo(366, 292); g.lineTo(520, 254); g.lineTo(674, 292); g.fill(); g.fillStyle = '#6b5a45'; g.fillRect(388, 322, 264, 124); for (let i = 0; i < 12; i++) { g.fillStyle = '#efe3c6'; g.fillRect(386 + i * 23, 316, 13, 132); g.fillStyle = '#f7c56b'; if (i < 11) g.fillRect(401 + i * 23, 350, 6, 60); } for (const x of [312, 340, 684, 712]) { g.fillStyle = '#f2c26a'; g.fillRect(x, 346, 15, 40); g.fillRect(x, 398, 15, 28); } g.fillStyle = '#e9ddc4'; g.fillRect(286, 446, 470, 14);
    // snow, a fir with toys, the two
    g.fillStyle = '#f2eee3'; g.beginPath(); g.moveTo(0, 470); g.bezierCurveTo(200, 430, 420, 462, 560, 456); g.bezierCurveTo(740, 448, 860, 470, 960, 452); g.lineTo(960, 640); g.lineTo(0, 640); g.fill(); g.fillStyle = '#d3d2cf'; g.beginPath(); g.moveTo(300, 640); g.quadraticCurveTo(500, 500, 640, 460); g.lineTo(690, 460); g.quadraticCurveTo(600, 520, 560, 640); g.fill();
    for (let i = 0; i < 6; i++) { const y = 210 + i * 58, w = 44 + i * 21; g.fillStyle = i & 1 ? '#23503a' : '#1c4431'; g.beginPath(); g.moveTo(168, y - 62); g.lineTo(168 - w, y + 34); g.quadraticCurveTo(168, y + 14, 168 + w, y + 34); g.fill(); } g.fillStyle = '#5a3a24'; g.fillRect(158, 532, 20, 34); for (let i = 0; i < 38; i++) { const y = 200 + rnd() * 320, w = (y - 160) * 0.34; g.fillStyle = ['#c8372d', '#e9b949', '#f2eee3', '#5a93b8'][i & 3]; g.beginPath(); g.arc(168 + (rnd() * 2 - 1) * w, y, 5 + rnd() * 3, 0, 7); g.fill(); } g.fillStyle = '#c8372d'; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -PI / 2 + i * PI / 5, r = i & 1 ? 10 : 25; g.lineTo(168 + Math.cos(a) * r, 142 + Math.sin(a) * r); } g.fill();
    const man = (x, y, c, h, sc, w) => { g.fillStyle = '#3a3430'; g.fillRect(x - 11, y + 96, 9, 36); g.fillRect(x + 3, y + 96, 9, 36); g.fillStyle = c; g.beginPath(); g.moveTo(x - 19, y + 20); g.lineTo(x + 19, y + 20); g.lineTo(x + w, y + 104); g.lineTo(x - w, y + 104); g.fill(); g.fillStyle = '#e8c3a0'; g.beginPath(); g.arc(x, y + 2, 13, 0, 7); g.fill(); g.fillStyle = h; g.beginPath(); g.arc(x, y - 4, 15, PI, 0); g.fill(); g.fillRect(x - 17, y - 6, 34, 6); g.fillStyle = sc; g.fillRect(x - 15, y + 14, 30, 9); }; man(400, 440, '#3b4a5c', '#2a2522', '#7b8794', 23); man(446, 448, '#b0382f', '#e9e2d2', '#e9b949', 27); g.strokeStyle = '#3b4a5c'; g.lineWidth = 11; g.lineCap = 'round'; g.beginPath(); g.moveTo(417, 466); g.lineTo(432, 496); g.stroke();
    g.fillStyle = '#fffaf0'; for (let i = 0; i < 260; i++) { g.globalAlpha = 0.35 + rnd() * 0.6; g.beginPath(); g.arc(rnd() * 960, rnd() * 640, 1 + rnd() * 3.2, 0, 7); g.fill(); } g.globalAlpha = 1; g.fillStyle = '#c8372d'; g.font = 'italic 700 74px Georgia, serif'; g.textAlign = 'center'; g.strokeStyle = '#fbf3df'; g.lineWidth = 10; g.lineJoin = 'round'; g.strokeText('С Новым годом!', 662, 566); g.fillText('С Новым годом!', 662, 566); g.font = '600 24px Georgia, serif'; g.fillStyle = '#4a4238'; g.fillText('НОВОСИБИРСК · ТЕАТР ОПЕРЫ И БАЛЕТА', 662, 602);
  } else { g.fillStyle = '#efe4c9'; g.fillRect(0, 0, 960, 640); g.strokeStyle = '#8d8069'; g.lineWidth = 2; g.beginPath(); g.moveTo(590, 60); g.lineTo(590, 590); g.stroke(); for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(626, 340 + i * 62); g.lineTo(910, 340 + i * 62); g.stroke(); } g.fillStyle = '#c94b3c'; g.fillRect(790, 56, 120, 146); g.fillStyle = '#f1dfb8'; g.fillRect(800, 66, 100, 126); g.fillStyle = '#2f5a80'; g.beginPath(); g.arc(850, 122, 32, PI, 0); g.fill(); g.fillRect(812, 122, 76, 34); g.font = '700 17px Georgia, serif'; g.textAlign = 'center'; g.fillText('4 КОП.', 850, 182); g.strokeStyle = '#2b2b3aaa'; g.lineWidth = 4; g.beginPath(); g.arc(780, 190, 58, 0, 7); g.stroke(); g.beginPath(); g.arc(780, 190, 42, 0, 7); g.stroke(); g.fillStyle = '#2b2b3acc'; g.font = '700 17px Arial'; g.fillText('НОВОСИБИРСК', 780, 170); g.fillText('31.12.61', 780, 197);
    g.fillStyle = '#26396e'; g.textAlign = 'left'; const ln = (s, x, y, z = 35, r = -0.012) => { g.save(); g.translate(x, y); g.rotate(r); g.font = 'italic ' + z + 'px "Segoe Script","Bradley Hand","Snell Roundhand",Georgia,serif'; let k = z; while (g.measureText(s).width > (x > 600 ? 290 : 505) && k > 18) { k -= 1; g.font = 'italic ' + k + 'px "Segoe Script","Bradley Hand","Snell Roundhand",Georgia,serif'; } g.fillText(s, 0, 0); g.restore(); }; ['Лида, милая!', 'Если потеряемся, ищи меня', 'там, где купол,', 'там, где стрелки,', 'там, где река.', 'А в полночь — под ёлкой.', 'Твой Миша'].forEach((s, i) => ln(s, i > 1 && i < 5 ? 84 : i === 6 ? 330 : 48, 110 + i * 70, i ? 34 : 40)); ln('Лидии', 640, 332, 34); ln('до востребования,', 640, 394, 30); ln('вокзал', 640, 456, 30); g.fillStyle = '#6b6152'; ln('ищи у стены, под часами', 60, 610, 22, 0.006); }
  // age: yellow edges, creases, a stain
  let q = g.createRadialGradient(480, 320, 260, 480, 320, 610); q.addColorStop(0, '#a9742300'); q.addColorStop(1, '#8a5a2068'); g.fillStyle = q; g.fillRect(0, 0, 960, 640); for (let i = 0; i < 700; i++) { g.globalAlpha = 0.03 + rnd() * 0.06; g.fillStyle = rnd() < 0.5 ? '#5a3f1a' : '#fff'; g.fillRect(rnd() * 960, rnd() * 640, 1 + rnd() * 3, 1 + rnd() * 2); } g.globalAlpha = 0.35; g.strokeStyle = '#fff6df'; g.lineWidth = 2; g.beginPath(); g.moveTo(870, 0); g.lineTo(960, 96); g.moveTo(0, 560); g.lineTo(74, 640); g.stroke(); g.globalAlpha = 1; g.strokeStyle = '#f4ead2'; g.lineWidth = 26; g.strokeRect(6, 6, 948, 628); return CARD[side] = c;
}
