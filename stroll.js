// How a companion walks: with a pace, a turn of the body and a moment of thought of her own, and not as a shadow of the player.
// She starts a little later than he does, speeds up and slows down gradually, walks where she faces, keeps to his side by rough agreement, lets him potter about without following every step,
// jogs only when she has really fallen behind and goes round corners the way he went.
const hyp = Math.hypot, PI = Math.PI, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
export function createStroll({ blocked, stride }) {
  const path = []; let t = 0;
  const line = (p, x, z, r = 0.3) => { const l = hyp(x - p.x, z - p.z), n = Math.ceil(l / 0.45); for (let i = 1; i <= n; i++) if (blocked(p.x + (x - p.x) * i / n, p.z + (z - p.z) * i / n, r)) return false; return true; };
  const fresh = (p, H) => { p.w = { v: 0, on: false, late: 0, jog: false, stay: 0, hx: -Math.sin(H.yaw), hz: -Math.cos(H.yaw), side: p.w ? p.w.side : 1, look: 0, k: 0, tx: p.x, tz: p.z, stuck: 0 }; path.length = 0; };
  return { path, reset: fresh,
    // p { x, z, yaw, ph }: she; H { x, z, vx, vz, yaw }: he; tall: a narrow screen. Returns whether she is moving
    step(p, H, dt, tall) { if (!p.w) fresh(p, H); t += dt; const w = p.w, pv = hyp(H.vx, H.vz), d = hyp(H.x - p.x, H.z - p.z), e = path[path.length - 1];
      if (!e || hyp(e[0] - H.x, e[1] - H.z) > 0.6) { path.push([H.x, H.z]); if (path.length > 90) path.shift(); }
      if (pv > 0.6) { const q = Math.min(1, dt * 1.1); w.hx += (H.vx / pv - w.hx) * q; w.hz += (H.vz / pv - w.hz) * q; const l = hyp(w.hx, w.hz); if (l > 0.05) { w.hx /= l; w.hz /= l; } w.stay = 0; } else w.stay += dt;   // his way as she understands it: short turns do not count
      // to go or to stand
      const vx = pv > 0.6 ? H.vx / pv : 0, vz = pv > 0.6 ? H.vz / pv : 0, inway = pv > 0.6 && d < 2 && ((p.x - H.x) * vx + (p.z - H.z) * vz) / (d || 1) > 0.88, close = d < 0.85 || inway, off = pv > 0.6 ? d > 1.6 : d > 3.1; if (!w.on) { w.late = off || close ? w.late + dt : 0; if (w.late > (close ? 0.06 : d > 5 ? 0.1 : w.rt ?? 0.35)) { w.on = true; w.k = 0; w.rt = 0.22 + Math.random() * 0.3; const s = (p.x - H.x) * -w.hz + (p.z - H.z) * w.hx; if (Math.abs(s) > 0.3) w.side = Math.sign(s); w.aside = close; } }
      if (w.on && !w.aside && inway && d < 1.35) { w.aside = true; w.k = 0; }
      let tx = p.x, tz = p.z, want = 0;
      if (w.on) { if ((w.k -= dt) <= 0) { w.k = 0.18; const far = d > 4.2; let g = null;
          if (w.aside && pv > 0.6) { const s = Math.sign((p.x - H.x) * -vz + (p.z - H.z) * vx) || 1; for (const q of [s, -s]) { const x = H.x + vx * 1.3 - vz * 1.15 * q, z = H.z + vz * 1.3 + vx * 1.15 * q; if (!blocked(x, z, 0.3)) { g = [x, z]; break; } } }   // he is coming straight at her: she lets him pass
          else if (w.aside) { const l = d || 1, ux = d > 0.05 ? (p.x - H.x) / l : w.hz, uz = d > 0.05 ? (p.z - H.z) / l : -w.hx; for (const a of [0, 0.7, -0.7, 1.4, -1.4]) { const c = Math.cos(a), s = Math.sin(a), x = H.x + (ux * c - uz * s) * 1.45, z = H.z + (ux * s + uz * c) * 1.45; if (!blocked(x, z, 0.3)) { g = [x, z]; break; } } }
          else if (pv > 0.6 && !far) { const ah = (tall ? 1.7 : 1.05) + 0.4 * Math.sin(t * 0.21), sd = (tall ? 0.7 : 0.95) + 0.12 * Math.sin(t * 0.33 + 2); for (const s of [w.side, -w.side]) { const x = H.x + w.hx * ah - w.hz * sd * s, z = H.z + w.hz * ah + w.hx * sd * s; if (!blocked(x, z, 0.32) && line(p, x, z)) { if (s !== w.side) w.side = s; g = [x, z]; break; } } if (!g) g = [H.x - w.hx * 1.3, H.z - w.hz * 1.3]; }   // side by side; in a narrow place behind him
          else { const l = d || 1; g = [H.x + (p.x - H.x) / l * 1.5, H.z + (p.z - H.z) / l * 1.5]; if (!line(p, g[0], g[1])) { g = null; for (let i = path.length - 1; i >= 0; i -= 2) if (hyp(path[i][0] - p.x, path[i][1] - p.z) > 0.8 && line(p, path[i][0], path[i][1], 0.25)) { g = path[i]; break; } if (!g) { let b = 1e9; for (const q of path) { const l2 = hyp(q[0] - p.x, q[1] - p.z); if (l2 > 0.9 && l2 < b) { b = l2; g = q; } } } } }
          if (g) { w.tx = g[0]; w.tz = g[1]; } }
        tx = w.tx; tz = w.tz; const l = hyp(tx - p.x, tz - p.z);
        if (w.aside) { want = pv > 0.6 ? 2 : 1.2; if (l < 0.25 || d > 1.5 && !inway) { w.on = w.aside = false; w.late = 0; } } else {
          if (!w.jog && (d > 6 || pv > 3.4 && d > 4)) w.jog = true; else if (w.jog && d < (pv > 3.4 ? 2.6 : 3.4)) w.jog = false;
          want = w.jog ? clamp(3.1 + (d - 5) * 0.16, 3, 4.6) : pv > 0.6 ? clamp(Math.min(pv, 2.5) * (0.74 + 0.34 * l), 0.7, 3.2) : clamp(0.5 + l * 0.6, 0.6, 1.75); if (pv > 0.6 && !w.jog && d < 4.2) { const fw = (tx - p.x) * w.hx + (tz - p.z) * w.hz; want = clamp(Math.min(pv, 2.6) + fw * (fw > 0 ? 0.42 : 0.9), 0.35, 3.2); }   // she has gone ahead: she slows down and waits for him, she does not turn back
          if (pv < 0.4 && (d < 2 || l < 0.3)) { w.on = false; w.late = 0; } } }
      // the body: turn first, then the step goes where she faces
      const l = hyp(tx - p.x, tz - p.z), ahead = pv > 0.6 && !w.jog && l < 1.4 && !w.aside && (tx - p.x) * w.hx + (tz - p.z) * w.hz < 0.3; let a = p.yaw; if (want > 0) { a = ahead ? Math.atan2(w.hx + (tx - p.x) * 0.25, w.hz + (tz - p.z) * 0.25) : Math.atan2(tx - p.x, tz - p.z); let best = a, ok = false; for (const q of [0, 0.4, -0.4, 0.8, -0.8, 1.25, -1.25, 1.8, -1.8]) if (!blocked(p.x + Math.sin(a + q) * 0.75, p.z + Math.cos(a + q) * 0.75, 0.28)) { best = a + q; ok = true; break; } a = ok ? best : a; }
      const da = wrap(a - p.yaw), rate = 2.4 + Math.min(1.6, w.v * 0.5); if (want > 0) p.yaw += clamp(da, -rate * dt, rate * dt) * Math.min(1, Math.abs(da) * 2.5 + 0.25); want *= clamp(1.25 - Math.abs(da) * 0.75, 0.12, 1);
      const acc = want > w.v ? w.jog ? 2.6 : 1.7 : 2.6; w.v += clamp(want - w.v, -acc * dt, acc * dt); let mv = false;
      if (w.v > 0.06) { const st = w.v * dt; let ok = false; for (const q of [0, 0.5, -0.5, 1, -1, 1.5, -1.5]) { const x = p.x + Math.sin(p.yaw + q) * st, z = p.z + Math.cos(p.yaw + q) * st; const near = hyp(x - H.x, z - H.z); if (near < 0.62 && near < d || blocked(x, z, 0.25)) continue; p.x = x; p.z = z; ok = true; break; } if (ok) { p.ph += st / (stride(p) * (1 + Math.max(0, w.v - 1.3) * 0.2)); w.stuck = Math.max(0, w.stuck - dt); mv = w.v > 0.14; } else { w.v *= 0.5; w.stuck += dt; } }
      // the head turns to him before the body does
      const to = wrap(Math.atan2(H.x - p.x, H.z - p.z) - p.yaw), lk = mv ? Math.abs(to) < 1.7 && Math.sin(t * 0.37) > 0.35 ? to : 0 : Math.abs(to) < 2.2 ? to : 0; w.look += (clamp(lk, -1.15, 1.15) - w.look) * Math.min(1, dt * 3.2);
      if (!mv && want === 0 && !p.eye && Math.abs(to) > (w.turn ? 0.25 : 1.05)) { w.turn = true; p.yaw += clamp(to, -2 * dt, 2 * dt); } else w.turn = false;
      return mv; } };
}
