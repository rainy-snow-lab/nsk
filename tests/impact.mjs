// node tests/impact.mjs : the push between two cars, without the game. Momentum and angular momentum stay, energy never grows, a wall turns the nose away.
import { body, touch, strike, part, slide, MASS } from '../impact.js';
const P = Math.PI; let bad = 0; const ok = (c, t) => { if (!c) bad++; console.log((c ? 'ok   ' : 'WRONG ') + t); };
const L = b => b.m * (b.x * b.vz - b.z * b.vx) + b.I * b.w, E = b => 0.5 * b.m * (b.vx ** 2 + b.vz ** 2) + 0.5 * b.I * b.w ** 2;
function run(name, A, B, mu = 0.5) { const px = A.m * A.vx + B.m * B.vx, pz = A.m * A.vz + B.m * B.vz; let hit = false, x0 = B.x, z0 = B.z; for (let t = 0; t < 9; t += 1 / 60) { for (const b of [A, B]) if (hit) slide(b, 1 / 60, mu); else { b.x += b.vx / 60; b.z += b.vz / 60; }
    const C = touch(A, B); if (!C) continue; const e0 = E(A) + E(B), l0 = L(A) + L(B); strike(A, B, C); const e1 = E(A) + E(B), l1 = L(A) + L(B); if (!hit) { hit = true; x0 = B.x; z0 = B.z; ok(Math.hypot(A.m * A.vx + B.m * B.vx - px, A.m * A.vz + B.m * B.vz - pz) < 1e-6 * A.m, name + ': momentum'); } if (e1 > e0 * (1 + 1e-9) + 1e-6 || Math.abs(l1 - l0) > 1e-6 * (Math.abs(l0) + A.m)) ok(false, name + ': energy or turning'); part(A, B, C); }
  ok(hit, `${name}: the other one has moved ${Math.hypot(B.x - x0, B.z - z0).toFixed(1)} m and turned ${(B.h * 57.3).toFixed(0)}°`); return Math.hypot(B.x - x0, B.z - z0); }
run('head on', body({ z: -6, vz: 14 }), body({ z: 6, h: P, vz: -14 }));
const car = run('from behind, 50 km/h', body({ z: -6, vz: 14 }), body({ z: 3 })), bus = run('a bus from behind, 50 km/h', body({ z: -9, vz: 14 }), body({ z: 3, m: MASS.bus, hl: 6, hw: 1.27 }));
ok(bus < car / 8, 'a bus hardly moves'); ok(run('the same on ice', body({ z: -6, vz: 14 }), body({ z: 3 }), 0.17) > car * 2, 'on ice it slides much farther');
run('side, at the front wheel', body({ x: -7, z: 1.6, h: P / 2, vx: 11 }), body({})); run('a corner', body({ x: -4, z: -5, h: 0.6, vx: 12 * Math.sin(0.6), vz: 12 * Math.cos(0.6) }), body({}));
{ const c = body({ h: 0.25, vx: 14 * Math.sin(0.25), vz: 14 * Math.cos(0.25) }), s = Math.sin(c.h), q = Math.cos(c.h); strike(c, null, { nx: -1, nz: 0, pen: 0.05, n: 1, p: [[c.x + q * 0.92 + s * 2.2, c.z - s * 0.92 + q * 2.2, 0.05]] }, 0.3); ok(c.w > 0 && c.vz > 10, 'along a wall: the nose turns away and the car goes on'); }
process.exit(bad ? 1 : 0);
