// Cars as solid boxes that hit each other: who weighs how much, where they touch, what push they get and how they slide on afterwards with the wheels locked.
// Pure numbers, nothing is drawn here (the dents, the splinters and the people are in crash.js). The same signs as in motion.js: h = the way the car looks (sin h, cos h),
// w > 0 turns from +x to +z, which makes h smaller; so a point (lx, lz) from the centre moves with (vx - w lz, vz + w lx).
const G0 = 9.81, clamp = (v, a, b) => v < a ? a : v > b ? b : v, hyp = Math.hypot;
export const MASS = { hatch: 1080, logan: 1120, tucson: 1560, cruze: 1350, van: 2900, vaz07: 1030, niva: 1210, nexia: 1020, cx5: 1550, vaz04: 1020, uaz: 1750, bus: 13500, trolleybus: 12500, minibus: 4300, tram: 21000 };
export const body = o => { const b = Object.assign({ x: 0, z: 0, h: 0, vx: 0, vz: 0, w: 0, m: 1350, hl: 2.2, hw: 0.92 }, o); b.I = b.m * (b.hl * b.hl + b.hw * b.hw) / 3 * 1.05; return b; };

// two boxes: the axis of the least overlap, n from B towards A, and one or two points where they touch
const P0 = [0, 0, 0], P1 = [0, 0, 0], M = { nx: 0, nz: 0, pen: 0, n: 0, p: [P0, P1] };
export function touch(A, B) {
  const sa = Math.sin(A.h), ca = Math.cos(A.h), sb = Math.sin(B.h), cb = Math.cos(B.h), dx = A.x - B.x, dz = A.z - B.z, C = Math.abs(ca * cb + sa * sb), S = Math.abs(sa * cb - ca * sb); let best = 1e9, nx = 0, nz = 0, R = A;
  const axis = (ux, uz, r, w, k) => { const d = dx * ux + dz * uz, o = r - Math.abs(d); if (o <= 0) return false; if (o < best - k) { best = o; const g = d < 0 ? -1 : 1; nx = ux * g; nz = uz * g; R = w; } return true; };
  if (!axis(sa, ca, A.hl + B.hl * C + B.hw * S, A, 0) || !axis(ca, -sa, A.hw + B.hl * S + B.hw * C, A, 0) || !axis(sb, cb, B.hl + A.hl * C + A.hw * S, B, 0.01) || !axis(cb, -sb, B.hw + A.hl * S + A.hw * C, B, 0.01)) return null;
  // the face of the other box that looks at the chosen one, cut to its width
  const I = R === A ? B : A, g = R === A ? -1 : 1, rx = nx * g, rz = nz * g, si = Math.sin(I.h), ci = Math.cos(I.h), a = rx * si + rz * ci, b = rx * ci - rz * si; let ex, ez, tx, tz, l;   // (rx, rz): out of R
  if (Math.abs(a) > Math.abs(b)) { const q = a > 0 ? -I.hl : I.hl; ex = I.x + si * q; ez = I.z + ci * q; tx = ci; tz = -si; l = I.hw; } else { const q = b > 0 ? -I.hw : I.hw; ex = I.x + ci * q; ez = I.z - si * q; tx = si; tz = ci; l = I.hl; }
  const sr = Math.sin(R.h), cr = Math.cos(R.h), al = Math.abs(rx * sr + rz * cr) > 0.7, ux = al ? cr : sr, uz = al ? -sr : cr, hw = al ? R.hw : R.hl, hd = al ? R.hl : R.hw, m = (ex - R.x) * ux + (ez - R.z) * uz, k = tx * ux + tz * uz; let t0 = -l, t1 = l;
  if (Math.abs(k) > 1e-4) { const p = (-hw - m) / k, q = (hw - m) / k; t0 = Math.max(t0, Math.min(p, q)); t1 = Math.min(t1, Math.max(p, q)); } if (t1 < t0) { const c = clamp((t0 + t1) / 2, -l, l); t0 = t1 = c; }
  M.n = 0; for (const t of [t0, t1]) { const x = ex + tx * t, z = ez + tz * t, pen = hd - ((x - R.x) * rx + (z - R.z) * rz); if (pen <= 0) continue; const o = M.p[M.n++]; o[0] = x; o[1] = z; o[2] = pen; if (t1 - t0 < 0.05) break; }
  if (!M.n) return null; M.nx = nx; M.nz = nz; M.pen = best; return M; }

// the push itself: impulses at the points of contact, metal gives back little and the less the harder the blow. im = 0: a wall. Returns the whole push along the normal, kg m/s
const bounce = v => 0.07 + 0.25 * Math.max(0, 1 - v / 8);
export function strike(A, B, C, mu = 0.38, fixA = false, fixB = false) {
  const ia = fixA ? 0 : 1 / A.m, ib = fixB || !B ? 0 : 1 / B.m, ja = fixA ? 0 : 1 / A.I, jb = fixB || !B ? 0 : 1 / B.I, { nx, nz } = C, tx = -nz, tz = nx, n = C.n, Q = []; let sum = 0, vm = 0;
  const rel = q => { let x = A.vx - A.w * q.az, z = A.vz + A.w * q.ax; if (B) { x -= B.vx - B.w * q.bz; z -= B.vz + B.w * q.bx; } q.u = x * nx + z * nz; q.v = x * tx + z * tz; };
  for (let i = 0; i < n; i++) { const p = C.p[i], q = { ax: p[0] - A.x, az: p[1] - A.z, bx: B ? p[0] - B.x : 0, bz: B ? p[1] - B.z : 0, j: 0, t: 0, u: 0, v: 0 }, a = q.ax * nz - q.az * nx, b = q.bx * nz - q.bz * nx, c = q.ax * tz - q.az * tx, d = q.bx * tz - q.bz * tx; q.kn = 1 / (ia + ib + a * a * ja + b * b * jb || 1e-9); q.kt = 1 / (ia + ib + c * c * ja + d * d * jb || 1e-9); q.a = a; q.b = b; q.c = c; q.d = d; rel(q); q.e = q.u < -0.35 ? -q.u * bounce(-q.u) : 0; vm = Math.max(vm, -q.u); Q.push(q); }
  const push = (jn, jt, q) => { const x = nx * jn + tx * jt, z = nz * jn + tz * jt; A.vx += x * ia; A.vz += z * ia; A.w += (q.a * jn + q.c * jt) * ja; if (B) { B.vx -= x * ib; B.vz -= z * ib; B.w -= (q.b * jn + q.d * jt) * jb; } };
  for (let it = 0; it < 6; it++) for (const q of Q) { rel(q); let j = (q.e - q.u) * q.kn, o = q.j; q.j = Math.max(0, o + j); push(q.j - o, 0, q); rel(q); j = -q.v * q.kt; o = q.t; const m = mu * q.j; q.t = clamp(o + j, -m, m); push(0, q.t - o, q); }
  for (const q of Q) sum += q.j; C.v = vm; return sum; }
// moved apart, each by its share
export function part(A, B, C, fixA, fixB, k = 0.85) { const a = fixA ? 0 : 1 / A.m, b = fixB || !B ? 0 : 1 / B.m, s = a + b; if (!s) return; const d = Math.min(0.5, C.pen) * k / s; A.x += C.nx * d * a; A.z += C.nz * d * a; if (B) { B.x -= C.nx * d * b; B.z -= C.nz * d * b; } }

// a car nobody drives: the wheels are locked and it slides until the ground has stopped it. mu: grip, gx gz: slope of the ground. Returns true while it moves
export function slide(b, dt, mu, gx = 0, gz = 0) {
  const n = Math.max(1, Math.ceil(dt / 0.008)), h = dt / n, N = b.m * G0 / 2;
  for (let i = 0; i < n; i++) { const s = Math.sin(b.h), c = Math.cos(b.h); let fx = 0, fz = 0, t = 0; for (const q of [b.hl * 0.6, -b.hl * 0.6]) { const lx = s * q, lz = c * q, x = b.vx - b.w * lz, z = b.vz + b.w * lx, v = hyp(x, z); if (v < 1e-5) continue; const f = Math.min(mu * N, v * b.m * 0.5 / h * 0.7) / v; fx -= x * f; fz -= z * f; t += lx * -z * f - lz * -x * f; }
    const st = hyp(b.vx, b.vz) < 0.12 && hyp(gx, gz) < mu * 0.95; b.vx += (fx / b.m - (st ? 0 : G0 * gx)) * h; b.vz += (fz / b.m - (st ? 0 : G0 * gz)) * h; b.w += t / b.I * h; b.x += b.vx * h; b.z += b.vz * h; b.h -= b.w * h; }
  return hyp(b.vx, b.vz) > 0.04 || Math.abs(b.w) > 0.03; }
// the points of the outline by which a car feels walls and posts
export const RIM = [[1, 0.95], [-1, 0.95], [1, -0.95], [-1, -0.95], [1, 0.36], [-1, 0.36], [1, -0.36], [-1, -0.36], [0, 1], [0, -1]];
