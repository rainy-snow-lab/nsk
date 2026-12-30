// Memory: what the graphics card already has is not kept a second time in the page. Phones close a tab that grows too big, and iPhones
// have a separate small limit for canvases. After a lost graphics context the page starts again from the saved place (guard.js), so the copies are never needed.
const drop = t => { const i = t.image; if (!i || !i.width || i.width < 9) return; t.onUpdate = null; t.image = { width: i.width, height: i.height, depth: i.depth || 1, data: null }; t.userData.up = t.version; if (i.getContext) i.width = i.height = 0; else if (i.close) i.close(); };
// a texture that is drawn once: its picture is let go after the upload. A texture that has been cloned shares the picture and keeps it
export function slim(t) { const c = t.clone; t.onUpdate = () => { if (!t.userData.keep) drop(t); }; t.clone = function () { t.userData.keep = 1; return c.call(t); }; return t; }
export function keep(t) { t.userData.keep = 1; return t; }
// a picture that is made only when the graphics card asks for it for the first time: the signs of a station nobody has entered cost nothing
export function lazy(t, make) { let d = null, f = make; Object.defineProperty(t.source, 'data', { configurable: true, enumerable: true, get() { if (f) { const m = f; f = null; d = m(); } return d; }, set(v) { f = null; d = v; } }); t.needsUpdate = true; return t; }
// Long lists of numbers for the builders of the town. They keep their memory and hand it on to the next list: a street built at the wheel used to leave hundreds of megabytes of litter behind,
// and the browser stopped the game to sweep it up
const POOL = new Map(), NONE = new Map(), KEEP = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches ? 24e6 : 96e6; let pooled = 0;
const take = (T, n) => { let z = 1024; while (z < n) z *= 2; const l = POOL.get(T) && POOL.get(T).get(z); if (l && l.length) { pooled -= z * T.BYTES_PER_ELEMENT; return l.pop(); } return new T(z); };
const give = a => { const T = a.constructor, z = a.length; if (!z || pooled > KEEP) return; let M = POOL.get(T); if (!M) POOL.set(T, M = new Map()); const l = M.get(z); if (l) l.push(a); else M.set(z, [a]); pooled += a.byteLength; };
export class Vec {
  constructor(T = Float64Array) { this.a = NONE.get(T) || (NONE.set(T, new T(0)), NONE.get(T)); this.length = 0; }
  static of(L) { const v = new Vec(); v.room(L.length); v.a.set(L); v.length = L.length; return v; }
  room(n) { if (n <= this.a.length) return; const b = take(this.a.constructor, n); if (this.length) b.set(this.a.subarray(0, this.length)); give(this.a); this.a = b; }
  push() { const m = arguments.length, n = this.length; if (n + m > this.a.length) this.room(n + m); const a = this.a; for (let i = 0; i < m; i++) a[n + i] = arguments[i]; this.length = n + m; }
  push3(x, y, z) { const n = this.length; if (n + 3 > this.a.length) this.room(n + 3); const a = this.a; a[n] = x; a[n + 1] = y; a[n + 2] = z; this.length = n + 3; }
  add(v, s = 0, e = v.length) { if (e <= s) return; const n = this.length; this.room(n + e - s); this.a.set(v.a.subarray(s, e), n); this.length = n + e - s; }   // a stretch of another list
  view() { return this.a.subarray(0, this.length); }
  out(T = this.a.constructor) { return T === this.a.constructor ? this.a.slice(0, this.length) : new T(this.view()); }
  free() { give(this.a); this.a = NONE.get(this.a.constructor); this.length = 0; }
}
// equal corners become one: the card works every corner out once and takes it again for the neighbours (loose triangles cost it three corners each)
export function weld(T, g) { const w = weldG(T, g); let q; do q = w.next(); while (!q.done); return q.value; }
export function* weldG(T, g) { const N = g.attributes.position.count, L = []; for (const k in g.attributes) { const a = g.attributes[k], q = a.data || a, w = (a.data ? q.stride : a.itemSize) * q.array.BYTES_PER_ELEMENT; if (w & 3) return g; L.push([q, new Int32Array(q.array.buffer, q.array.byteOffset, q.array.byteLength >> 2), w >> 2, w / q.array.BYTES_PER_ELEMENT]); }
  let z = 16; while (z < N * 2) z *= 2; const H = new Int32Array(z), I = new Uint32Array(N), nl = L.length; let m = 0;
  for (let i = 0; i < N; i++) { if ((i & 1023) === 1023) yield; let h = 0; for (let q = 0; q < nl; q++) { const V = L[q][1], s = L[q][2]; for (let k = i * s, e = k + s; k < e; k++) h = Math.imul(h ^ V[k], 0x9E3779B1) ^ h >>> 15; } h = (h ^ h >>> 16) & z - 1;
    for (;;) { const j = H[h] - 1; if (j < 0) { for (let q = 0; q < nl; q++) { const V = L[q][1], s = L[q][2]; for (let k = 0; k < s; k++) V[m * s + k] = V[i * s + k]; } H[h] = ++m; I[i] = m - 1; break; }
      let same = true; for (let q = 0; q < nl && same; q++) { const V = L[q][1], s = L[q][2]; for (let k = 0; k < s; k++) if (V[j * s + k] !== V[i * s + k]) { same = false; break; } } if (same) { I[i] = j; break; } h = h + 1 & z - 1; } }
  yield; for (const [q, , , w] of L) { q.array = q.array.slice(0, m * w); q.count = q.isInterleavedBuffer ? m : m * w / q.itemSize; } g.setIndex(new T.BufferAttribute(m > 65535 ? I : new Uint16Array(I), 1)); return g; }
const gone = function () { this.array = null; };
// geometry that nobody reads after it is drawn for the first time
export function gpuOnly(g) { if (g.index) g.index.onUpload(gone); for (const k in g.attributes) { const a = g.attributes[k]; (a.data || a).onUpload(gone); } return g; }
// normals in 8 bytes and colours in 4 instead of 12 and 12; the shaders see the same values
export function normals(T, n) { const N = n.length / 3, a = new Int16Array(N * 4); for (let i = 0, j = 0; i < N * 3; i += 3, j += 4) { a[j] = Math.round(n[i] * 32767); a[j + 1] = Math.round(n[i + 1] * 32767); a[j + 2] = Math.round(n[i + 2] * 32767); } return new T.InterleavedBufferAttribute(new T.InterleavedBuffer(a, 4), 3, 0, true); }
export function colors(T, c) { const N = c.length / 3; for (let i = 0; i < c.length; i++) if (c[i] > 1 || c[i] < 0) return new T.Float32BufferAttribute(c, 3); const a = new Uint8Array(N * 4); for (let i = 0, j = 0; i < N * 3; i += 3, j += 4) { a[j] = c[i] * 255 + 0.5; a[j + 1] = c[i + 1] * 255 + 0.5; a[j + 2] = c[i + 2] * 255 + 0.5; } return new T.InterleavedBufferAttribute(new T.InterleavedBuffer(a, 4), 3, 0, true); }

// Packed binary parts of the .json files: numbers of one kind lie together and as differences, so the server's gzip makes them much smaller.
// z = { n: size, s: [[offset, count, components, bytes, mode], ...] }; mode 0: as it is, 1: split into planes, 2: differences split into planes, 3: 16-bit differences of floats
export function unpack(t, z) {
  const b = atob(t), src = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) src[i] = b.charCodeAt(i); if (!z) return src.buffer;
  const buf = new ArrayBuffer(z.n), u8 = new Uint8Array(buf); let p = 0;
  for (const [o, n, c, w, m] of z.s) {
    if (!m) { u8.set(src.subarray(p, p + n * c * w), o); p += n * c * w; continue; }
    const N = n * c, out = w === 4 ? new Float32Array(buf, o, N) : w === 2 ? new Uint16Array(buf, o, N) : new Uint8Array(buf, o, N);
    for (let k = 0; k < c; k++) { let v = 0; const q = p + k * n; for (let i = 0; i < n; i++) { let a = src[q + i]; if (w > 1) a |= src[q + N + i] << 8; if (m > 1) { a = a >> 1 ^ -(a & 1); v = a = v + a; } out[i * c + k] = m === 3 ? (a << 16 >> 16) * z.f : a; } }
    p += N * (w > 1 ? 2 : 1); }
  return buf;
}
