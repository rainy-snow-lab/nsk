// Picture: film tone curve, haze that takes the colour of the sky behind it, a second far shadow map, ambient occlusion with contact shadows, sun shafts
export const AIR = { uFh: { value: { x: .5, y: .5, z: .5 } }, uFg: { value: { x: 0, y: 0, z: 0 } }, uFs: { value: { x: 0, y: 1, z: 0 } } };

export function patchChunks(THREE) { const SC = THREE.ShaderChunk, SL = THREE.ShaderLib, rep = (k, a, b) => { if (!SC[k].includes(a)) throw new Error('chunk ' + k); SC[k] = SC[k].replace(a, b); };
  // a model may hold a vertex without a normal: normalize(0) is not a number, and one such pixel is enough for the glow to black out half the screen
  rep('normal_vertex', 'vNormal = normalize( transformedNormal );', 'vNormal = dot(transformedNormal, transformedNormal) > 1e-12 ? normalize(transformedNormal) : vec3(0.0, 0.0, 1.0);');
  rep('normal_fragment_begin', 'vec3 normal = normalize( vNormal );', 'vec3 normal = dot(vNormal, vNormal) > 1e-10 ? normalize(vNormal) : vec3(0.0, 0.0, 1.0);');
  // AgX-like curve: bright colours lose saturation gently instead of turning into neon; a little contrast and warmth on top
  { const s = SC.tonemapping_pars_fragment, i = s.indexOf('vec3 ACESFilmicToneMapping'), j = s.indexOf('{', i); let d = 0, k = j; do { if (s[k] === '{') d++; else if (s[k] === '}') d--; k++; } while (d);
    SC.tonemapping_pars_fragment = s.slice(0, i) + `vec3 ACESFilmicToneMapping( vec3 color ) {
  color = mat3(0.842479062253094, 0.0423282422610123, 0.0423756549057051, 0.0784335999999992, 0.878468636469772, 0.0784336, 0.0792237451477643, 0.0791661274605434, 0.879142973793104) * max(color * toneMappingExposure, vec3(0.0));
  color = clamp((log2(max(color, vec3(1e-10))) + 12.47393) / 16.5, 0.0, 1.0); vec3 x2 = color * color, x4 = x2 * x2;
  color = 15.5 * x4 * x2 - 40.14 * x4 * color + 31.96 * x4 - 6.868 * x2 * color + 0.4298 * x2 + 0.1191 * color - 0.00232;
  color = max(color, vec3(0.0)); float l = dot(color, vec3(0.2126, 0.7152, 0.0722));
  color = pow(color, vec3(1.32, 1.34, 1.36)); float m = dot(color, vec3(0.2126, 0.7152, 0.0722)); color = max(vec3(m) + (color - m) * 1.34, vec3(0.0));
  color *= mix(vec3(0.97, 0.995, 1.035), vec3(1.02, 1.0, 0.975), smoothstep(0.1, 0.75, l));
  color = mat3(1.19687900512017, -0.0528968517574562, -0.0529716355144438, -0.0980208811401368, 1.15190312990417, -0.0980434501171241, -0.0990297440797205, -0.0989611768448433, 1.15107367264116) * color;
  return pow(clamp(color, 0.0, 1.0), vec3(2.2)); }` + s.slice(k); }
  // haze in linear light before the tone curve, coloured like the sky at the horizon in the same direction
  SC.common += '\nuniform vec3 uFh, uFg, uFs;\nvec3 airCol(vec3 d){ float s = max(dot(d, uFs), 0.0); return uFh + uFg * (pow(s, 5.0) * 0.55 + 0.28 * (0.35 + 0.65 * s)); }\n';
  SC.fog_pars_vertex = '#ifdef USE_FOG\n varying float vFogDepth; varying vec3 vFogDir;\n#endif'; SC.fog_vertex = '#ifdef USE_FOG\n vFogDepth = - mvPosition.z; vFogDir = (vec4(mvPosition.xyz, 0.0) * viewMatrix).xyz;\n#endif';
  SC.fog_pars_fragment = SC.fog_pars_fragment.replace('varying float vFogDepth;', 'varying float vFogDepth; varying vec3 vFogDir;');
  SC.fog_fragment = `#ifdef USE_FOG
 { float fx = clamp((length(vFogDir) - fogNear) / (fogFar - fogNear), 0.0, 1.0), ff = fx * fx * (3.0 - 2.0 * fx);
#ifdef FOG_ADD
 gl_FragColor.rgb *= 1.0 - ff;
#else
 gl_FragColor.rgb = mix(gl_FragColor.rgb, airCol(normalize(vFogDir)), ff);
#endif
 }
#endif`;
  for (const k in SL) { const f = SL[k].fragmentShader; if (f.includes('#include <fog_fragment>') && f.includes('#include <tonemapping_fragment>')) SL[k].fragmentShader = f.replace('#include <fog_fragment>', '').replace('#include <tonemapping_fragment>', '#include <fog_fragment>\n\t#include <tonemapping_fragment>'); Object.assign(SL[k].uniforms, AIR); }
  // light 0 is the sun, light 1 only lends its shadow map: a wide one for everything outside the sharp box around the player
  const a = 'directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;';
  rep('lights_fragment_begin', a, `#if UNROLLED_LOOP_INDEX == 0 && NUM_DIR_LIGHT_SHADOWS > 1
		if (receiveShadow) { vec3 sc0 = vDirectionalShadowCoord[ 0 ].xyz / vDirectionalShadowCoord[ 0 ].w; float kf = smoothstep(0.38, 0.5, max(abs(sc0.x - 0.5), abs(sc0.y - 0.5))), sh = 1.0;
			if (kf < 1.0) sh = getShadow( directionalShadowMap[ 0 ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ 0 ] );
			if (kf > 0.0) { DirectionalLightShadow fs = directionalLightShadows[ 1 ]; sh = min(sh, mix(1.0, getShadow( directionalShadowMap[ 1 ], fs.shadowMapSize, fs.shadowBias, fs.shadowRadius, vDirectionalShadowCoord[ 1 ] ), kf)); }
			directLight.color *= sh; }
		#else
		` + a + `
		#endif`);
  { const k = SC.lights_fragment_begin, i = k.indexOf('directionalLight = directionalLights[ i ]'), q = 'RE_Direct( directLight,', j = k.indexOf(q, i), e = k.indexOf(';', j) + 1; SC.lights_fragment_begin = k.slice(0, j) + '\n#if UNROLLED_LOOP_INDEX == 0 || NUM_DIR_LIGHT_SHADOWS < 2\n' + k.slice(j, e) + '\n#endif\n' + k.slice(e); }
}

// ---- the light of the city after dark. Every lamp, shop window, lit sign and headlight throws its light into a plan of the streets around the camera (two of them:
// 112 m sharp, 450 m coarse), and the light pass gives it back to whatever stands there: walls, people, cars, snow in the air. Left half of the plan: colour of the light on the ground and,
// weighed with it, the height of the lamps; right half: the way to them. The cost is the same for one lamp and for a thousand.
export const FIELD = `uniform sampler2D tF; uniform vec4 uF0, uF1; uniform float uFk;
  bool field(vec2 p, out vec4 a, out vec4 b){ vec2 q = (p - uF0.xy) / uF0.z; float e = max(abs(q.x), abs(q.y)), row = 0.0, k = 1.0; if (e > 0.96) { q = (p - uF1.xy) / uF1.z; e = max(abs(q.x), abs(q.y)); if (e > 0.98) return false; row = 0.5; k = 1.0 - smoothstep(0.8, 0.98, e); }
    vec2 u = clamp(q * 0.5 + 0.5, 0.002, 0.998) * 0.5; a = textureLod(tF, u + vec2(0.0, row), 0.0) * k; b = textureLod(tF, u + vec2(0.5, row), 0.0) * k; return b.b > 0.0004; }
  // what the lamps give at a point in the air; n: the way the surface looks (0 = something round, a flake or a body of fog)
  vec3 cityAt(vec3 P, vec3 n){ vec4 a, b; if (!field(P.xz, a, b)) return vec3(0.0); vec2 o = b.rg / b.b; float H = a.a / b.b, hg = b.a / b.b, dy = H - P.y, d2 = dot(o, o), q = d2 + dy * dy + 0.35, k = min((d2 + hg * hg + 0.35) / q, 7.0) * smoothstep(-0.5, 0.9, dy);
    if (dot(n, n) > 0.1) { vec3 L = vec3(o.x, max(dy, 0.0), o.y) / sqrt(q); k *= max(dot(n, L) * 0.86 + 0.14, 0.0); } return a.rgb * k; }`;
// lamps that stand outside the blocks of the map: posts of squares and parks, projectors that light a landmark. x, z, height, radius, colour
export const LAMPS = []; const lampK = new Set(); export function lampPost(x, z, h, r = 17, I = 34, c = [1, 0.70, 0.40]) { const k = Math.round(x / 1.5) + ',' + Math.round(z / 1.5); if (lampK.has(k)) return; lampK.add(k); LAMPS.push([x, z, h, r, I * c[0], I * c[1], I * c[2]]); }
export function cityLight(THREE) { const N = 512, MAX = 4096, rt = new THREE.WebGLRenderTarget(N * 2, N * 2, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false });
  const U = { tF: { value: rt.texture }, uF0: { value: new THREE.Vector4(1e6, 1e6, 112, 0) }, uF1: { value: new THREE.Vector4(1e6, 1e6, 450, 0) }, uFk: { value: 0 } };
  const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  const A = ['iA', 'iB', 'iC'].map(n => { const a = new THREE.InstancedBufferAttribute(new Float32Array(MAX * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, a); return a; }); g.instanceCount = 0;
  const V = { uC: { value: new THREE.Vector4() }, uS: { value: 0 } }, m = new THREE.ShaderMaterial({ uniforms: V, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide, toneMapped: false,
    vertexShader: `attribute vec4 iA, iB, iC; uniform vec4 uC; varying vec2 vO; varying vec4 vB, vC; varying vec2 vH; void main(){ vO = position.xy * iB.a; vB = iB; vC = iC; vH = iA.zw; gl_Position = vec4((iA.xy + vO - uC.xy) / uC.z, 0.0, 1.0); }`,
    fragmentShader: `uniform float uS; varying vec2 vO; varying vec4 vB, vC; varying vec2 vH; void main(){ float d2 = dot(vO, vO), r2 = vB.a * vB.a, w = 1.0 - d2 / r2; if (w <= 0.0) discard; w *= w; float h2 = vH.y * vH.y; w /= d2 + h2 + 0.35;
      if (vC.z > 0.0) { float c = dot(vO, vC.xy) / max(sqrt(d2), 1e-3); w *= vC.z > 1.5 ? smoothstep(0.80, 0.985, c) * (d2 + h2 + 0.35) / (d2 * 0.22 + 14.0) : mix(1.0, smoothstep(-0.25, 0.45, c), smoothstep(0.1, 0.9, d2)); }
      float l = max(vB.r, max(vB.g, vB.b)) * w; gl_FragColor = uS < 0.5 ? vec4(vB.rgb * w, l * vH.x) : vec4(-vO * l, l, l * vH.y); }` });
  const mesh = new THREE.Mesh(g, m), sc = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); mesh.frustumCulled = false; sc.add(mesh); let n0 = 0, n = 0, farK = '', col = new THREE.Color(), vp = new THREE.Vector4();
  const add = (x, z, y, hg, r, R, G, B, dx = 0, dz = 0, k = 0) => { if (n >= MAX) return; const i = n++ * 4, [a, b, c] = A; a.array[i] = x; a.array[i + 1] = z; a.array[i + 2] = y; a.array[i + 3] = hg; b.array[i] = R; b.array[i + 1] = G; b.array[i + 2] = B; b.array[i + 3] = r; c.array[i] = dx; c.array[i + 1] = dz; c.array[i + 2] = k; };
  // fixed(f): all standing lights anew; then every frame begin() - add(...) the moving ones - draw()
  return { U, rt, add, fixed(f) { n = 0; f(add); n0 = n; farK = ''; }, begin() { n = n0; }, get count() { return n; },
    draw(rn, x, z) { for (const a of A) { a.clearUpdateRanges(); a.addUpdateRange(0, n * 4); a.needsUpdate = true; } g.instanceCount = n; const t = 112 * 2 / N, cx = Math.round(x / t) * t, cz = Math.round(z / t) * t, T = 900 / N * 16, fx = Math.round(x / T) * T, fz = Math.round(z / T) * T, k = fx + ',' + fz + ',' + n0, ot = rn.getRenderTarget(), ac = rn.autoClear; rn.autoClear = false;
      U.uF0.value.set(cx, cz, 112, 0); U.uF1.value.set(fx, fz, 450, 0); const oc = rn.getClearColor(col).getHex(), oa = rn.getClearAlpha(); rn.setClearColor(0, 0);
      const part = (row, c) => { V.uC.value.copy(c); for (const s of [0, 1]) { V.uS.value = s; rt.viewport.set(s * N, row * N, N, N); rt.scissor.copy(rt.viewport); rt.scissorTest = true; rn.setRenderTarget(rt); rn.clearColor(); rn.render(sc, cam); } }; part(0, U.uF0.value); if (k !== farK) { farK = k; part(1, U.uF1.value); }
      rn.setClearColor(oc, oa); rn.autoClear = ac; rn.setRenderTarget(ot); } }; }

// the glow never starts from a broken value (also when the light pass is off)
export const SOUND = 'vec3 sound(vec3 v){ uvec3 e = floatBitsToUint(v) & 0x7f800000u; return e.x == 0x7f800000u || e.y == 0x7f800000u || e.z == 0x7f800000u ? vec3(0.0) : clamp(v, 0.0, 400.0); }\n';
const VS = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
// ambient occlusion (creases and house feet) + contact shadows + sun shafts, computed small and joined with the picture with respect to depth
export function lightPass(THREE, camera, city = null, flat = false) {
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), sc = new THREE.Scene(), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); quad.frustumCulled = false; sc.add(quad);
  const U = { tDiffuse: { value: null }, tDepth: { value: null }, tL: { value: null }, tR: { value: null }, uProj: { value: camera.projectionMatrix }, uInv: { value: camera.projectionMatrixInverse }, uLight: { value: new THREE.Vector3(0, 1, 0) }, uStr: { value: 0.5 }, uAo: { value: 0.95 }, uPx: { value: new THREE.Vector2() }, uSun: { value: new THREE.Vector3() }, uRay: { value: new THREE.Color(0, 0, 0) }, tV: { value: null }, tS: { value: null }, tC: { value: null }, tH: { value: null }, uPv: { value: new THREE.Matrix4() }, uFr: { value: 0 }, uCut: { value: 1 }, uCw: { value: camera.matrixWorld }, uAmb: { value: new THREE.Vector3(.3, .3, .3) }, uHaze: { value: 0.01 }, uFogR: { value: new THREE.Vector2(30, 900) }, ...(city ? city.U : {}) };
  const mk = f => new THREE.ShaderMaterial({ uniforms: U, vertexShader: VS, fragmentShader: 'uniform sampler2D tDiffuse, tDepth, tL, tR, tV, tS, tC, tH; uniform mat4 uProj, uInv, uCw, uPv; uniform float uFr, uCut; uniform vec3 uLight, uSun, uRay, uAmb; uniform vec2 uPx, uFogR; uniform float uStr, uAo, uHaze; varying vec2 vUv; float ign(vec2 p){ return fract(52.9829189 * fract(dot(p, vec2(0.06711056, 0.00583715)))); } float vz(float d){ return -uProj[3][2] / (uProj[2][2] + d * 2.0 - 1.0); } vec3 vpos(vec2 uv){ float z = vz(texture2D(tDepth, uv).x); return vec3((uv * 2.0 - 1.0) * vec2(-z / uProj[0][0], -z / uProj[1][1]), z); }\n' + f, depthTest: false, depthWrite: false });
  const mA = mk(`void main(){ float d = texture2D(tDepth, vUv).x; gl_FragColor = vec4(1.0); if (d >= 0.99999) return; vec3 P = vpos(vUv); float D = -P.z; if (D > 160.0) return;
    vec3 l = vpos(vUv - vec2(uPx.x, 0.0)), r = vpos(vUv + vec2(uPx.x, 0.0)), b = vpos(vUv - vec2(0.0, uPx.y)), t = vpos(vUv + vec2(0.0, uPx.y));
    vec3 dx = abs(l.z - P.z) < abs(r.z - P.z) ? P - l : r - P, dy = abs(b.z - P.z) < abs(t.z - P.z) ? P - b : t - P, N = normalize(cross(dx, dy)); float j = ign(gl_FragCoord.xy), sh = 0.0;
    if (uStr > 0.0 && D < 45.0 && dot(N, uLight) > 0.03) { float len = 0.3 + D * 0.018; vec3 st = uLight * len / 9.0, rp = P + N * (0.012 + D * 0.0025) + st * j;
      for (int i = 0; i < 9; i++) { rp += st; vec4 q = uProj * vec4(rp, 1.0); vec2 uv = q.xy / q.w * 0.5 + 0.5; if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) break; float df = vpos(uv).z - rp.z; if (df > 0.02 + D * 0.002 && df < 0.45) { sh = 1.0 - float(i) / 12.0; break; } } sh *= 1.0 - smoothstep(30.0, 45.0, D); }
    float R = 0.45 + min(D * 0.09, 3.2), pr = min(R * uProj[1][1] / D * 0.5, 0.22), oc = 0.0; vec2 as = vec2(uProj[0][0] / uProj[1][1], 1.0);   // cones around the pixel: near samples find creases, far ones the foot of a house
    for (int i = 0; i < 14; i++) { float f = (float(i) + j) / 14.0, a = (float(i) + j) * 2.39996; vec2 uv = vUv + vec2(cos(a), sin(a)) * as * pr * f * f * 1.0 + vec2(cos(a), sin(a)) * uPx; vec3 v = vpos(uv) - P; float L = length(v); oc += max(dot(N, v) / (L + 0.001) - 0.09 - D * 0.0006, 0.0) * (1.0 - smoothstep(R * 0.6, R * 1.3, L)); }
    float ao = clamp(1.0 - oc / 14.0 * 2.3, 0.0, 1.0); gl_FragColor = vec4(mix(ao, 1.0, smoothstep(90.0, 160.0, D)), 1.0 - sh, clamp(D / 160.0, 0.0, 1.0), 1.0); }`);
  const mR = mk(`void main(){ vec2 st = (uSun.xy - vUv) / 26.0 * 0.9; vec2 uv = vUv + st * ign(gl_FragCoord.xy); float s = 0.0, w = 1.0, t = 0.0; for (int i = 0; i < 26; i++) { vec2 q = clamp(uv, 0.001, 0.999); s += w * step(0.99999, texture2D(tDepth, q).x); t += w; w *= 0.965; uv += st; } vec2 e = (vUv - uSun.xy) * vec2(uProj[1][1] / uProj[0][0], 1.0); gl_FragColor = vec4(vec3(s / t * exp(-dot(e, e) * 1.6) * uSun.z), 1.0); }`);
  // lamp light in the air: a short walk along the view ray through the plan of the lights, so that the frosty air glows under every lamp and round every shop window
  const mV = mk(FIELD + `void main(){ gl_FragColor = vec4(0.0, 0.0, 0.0, 1.0); if (uFk <= 0.0) return; float d = texture2D(tDepth, vUv).x; vec3 P = vpos(vUv); float D = min(length(P), d >= 0.99999 ? 170.0 : 1e4), M = min(D, 170.0), j = ign(gl_FragCoord.xy + uFr * 5.588238), t0 = 0.0; vec3 dir = (uCw * vec4(normalize(P), 0.0)).xyz, o = uCw[3].xyz, s = vec3(0.0);
    for (int i = 0; i < 18; i++) { float f = (float(i) + 1.0) / 18.0, t1 = M * f * f, t = mix(t0, t1, j); vec3 q = cityAt(o + dir * t, vec3(0.0)); s += q / (1.0 + 0.9 * max(q.r, max(q.g, q.b))) * (t1 - t0) * exp(-t * 0.006); t0 = t1; } gl_FragColor = vec4(s * uHaze * uFk, 1.0); }`);
  // ice and wet asphalt mirror the street: where the ground has left less than one in the alpha channel, a ray goes from it over the depth picture; the wavy surface draws lamps and windows into long streaks
  const mS = mk(`vec3 hs(vec2 p){ vec3 q = fract(vec3(p.xyx) * vec3(0.1031, 0.1030, 0.0973)); q += dot(q, q.yxz + 33.33); return fract((q.xxy + q.yzz) * q.zyx); }
    void main(){ gl_FragColor = vec4(0.0); float a = texture2D(tDiffuse, vUv).a; if (a > 0.97) return; float d = texture2D(tDepth, vUv).x; if (d >= 0.99999) return; vec3 P = vpos(vUv); float D = length(P); if (D > 130.0) return; vec3 V = P / D, W = (uCw * vec4(P, 1.0)).xyz, r = hs(gl_FragCoord.xy + 0.5 + uFr * 7.31) - 0.5, w1 = hs(floor(W.xzx.xy * 7.0)) - 0.5; vec3 N = normalize((vec4(vec3(r.x * 0.05 + w1.x * 0.02, 1.0, r.y * 0.05 + w1.y * 0.02), 0.0) * uCw).xyz); vec3 R = reflect(V, N); if (dot(R, N) < 0.0) R -= 2.0 * dot(R, N) * N;
      float t = 0.25 + D * 0.012, f = 1.0 + ign(gl_FragCoord.xy + uFr * 5.588238) * 0.25; vec3 c = vec3(0.0); t *= f;
      for (int i = 0; i < 26; i++) { vec3 q = P + R * t; if (q.z > -0.3) break; vec4 k = uProj * vec4(q, 1.0); vec2 uv = k.xy / k.w * 0.5 + 0.5; if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) break; float df = vpos(uv).z - q.z, th = 0.25 + t * 0.32; if (df > 0.02 + t * 0.002 && df < th) { vec3 g = texture2D(tDiffuse, uv).rgb; vec2 e = smoothstep(vec2(0.0), vec2(0.06), uv) * smoothstep(vec2(1.0), vec2(0.94), uv); c = min(g, vec3(7.0)) * e.x * e.y; break; } t *= 1.27; }
      float fr = 0.05 + 0.95 * pow(1.0 - clamp(-dot(V, N), 0.0, 1.0), 4.0); gl_FragColor = vec4(c * fr * (1.0 - smoothstep(80.0, 130.0, D)), 1.0); }`);
  // the grain of the two passes above changes from frame to frame and is averaged over the last ones: the old picture is looked up where the point was seen before, and held within what its neighbours show now
  const mT = mk(`void main(){ vec4 c = texture2D(tC, vUv); if (uCut > 0.5) { gl_FragColor = c; return; } vec3 P = vpos(vUv); vec4 q = uPv * vec4((uCw * vec4(P, 1.0)).xyz, 1.0); vec2 h = q.xy / q.w * 0.5 + 0.5; if (q.w <= 0.0 || h.x < 0.0 || h.x > 1.0 || h.y < 0.0 || h.y > 1.0) { gl_FragColor = c; return; }
      vec2 px = 1.0 / vec2(textureSize(tC, 0)); vec4 lo = c, hi = c, m = c; for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { if (x == 0 && y == 0) continue; vec4 s = texture2D(tC, vUv + vec2(float(x), float(y)) * px); lo = min(lo, s); hi = max(hi, s); m += s; } m /= 9.0; vec4 r = (hi - lo) * 0.25; gl_FragColor = mix(clamp(texture2D(tH, h), lo - r, hi + r), mix(c, m, 0.5), 0.13); }`);
  // a single broken value (not a number, or infinite) would be smeared by the glow into a black rectangle over half the screen: such a pixel takes the colour of its sound neighbours
  const mkC = lite => mk((lite ? '#define LITE\n' : '') + (flat ? '#define FLATN\n' : '') + (city ? FIELD : '') + `bool bad(vec3 v){ uvec3 e = floatBitsToUint(v) & 0x7f800000u; return e.x == 0x7f800000u || e.y == 0x7f800000u || e.z == 0x7f800000u; }
    float wet = 0.0; vec4 clean(){ ivec2 p = ivec2(gl_FragCoord.xy), m = textureSize(tDiffuse, 0) - 1; vec4 c = texelFetch(tDiffuse, p, 0); wet = 1.0 - c.a; if (bad(c.rgb)) { vec3 s = vec3(0.0); float n = 0.0; for (int i = 0; i < 8; i++) { int r = i < 4 ? 1 : 3; ivec2 o = (i & 1) == 0 ? ivec2((i & 2) == 0 ? r : -r, 0) : ivec2(0, (i & 2) == 0 ? r : -r); vec3 q = texelFetch(tDiffuse, clamp(p + o, ivec2(0), m), 0).rgb; if (!bad(q)) { s += clamp(q, 0.0, 400.0); n += 1.0; } } c.rgb = n > 0.0 ? s / n : vec3(0.0); } return vec4(clamp(c.rgb, 0.0, 400.0), 1.0); }
    void main(){ vec4 c = clean(); float d = texture2D(tDepth, vUv).x; if (d < 0.99999) { float ao = 1.0;
${city ? `      if (uFk > 0.0) { vec3 P = vpos(vUv); float D = length(P); if (D < 560.0) { vec3 N = vec3(0.0);
#ifndef FLATN
          vec2 px = 1.0 / vec2(textureSize(tDepth, 0)); vec3 l = vpos(vUv - vec2(px.x, 0.0)), r = vpos(vUv + vec2(px.x, 0.0)), b = vpos(vUv - vec2(0.0, px.y)), t = vpos(vUv + vec2(0.0, px.y)); N = normalize(cross(abs(l.z - P.z) < abs(r.z - P.z) ? P - l : r - P, abs(b.z - P.z) < abs(t.z - P.z) ? P - b : t - P)); N = (uCw * vec4(N, 0.0)).xyz;
#endif
          vec3 E = cityAt((uCw * vec4(P, 1.0)).xyz, N) * uFk; E /= 1.0 + 0.42 * max(E.r, max(E.g, E.b)); E *= 1.12 * clamp(1.0 + wet, 0.0, 1.0); if (E.r + E.g + E.b > 0.0004) { float fx = clamp((D - uFogR.x) / (uFogR.y - uFogR.x), 0.0, 1.0), ff = 1.0 - fx * fx * (3.0 - 2.0 * fx);
            vec3 al = c.rgb / uAmb; al = al / (1.0 + al * 0.32); al = mix(vec3(dot(al, vec3(0.3, 0.55, 0.15))), al, 0.76); float hot = smoothstep(2.2, 6.0, max(c.r, max(c.g, c.b))); c.rgb += al * E * ff * (1.0 - hot); } } }` : ''}
#ifndef LITE
      if (uFk > 0.0 && wet > 0.03) { vec2 vp = 1.0 / vec2(textureSize(tS, 0)); vec4 s = vec4(0.0); for (int y = -3; y <= 3; y++) for (int x = -1; x <= 1; x++) { vec4 q = texture2D(tS, vUv + vec2(float(x), float(y)) * vp); float w = q.a * exp(-float(y * y) * 0.16 - float(x * x) * 0.7); s += vec4(q.rgb * w, w); } if (s.w > 0.0) c.rgb += s.rgb / s.w * min(wet * 1.25, 1.0); }
      float D = clamp(-vz(d) / 160.0, 0.0, 1.0), wt = 0.0; vec2 s = vec2(0.0);
      for (int y = -2; y <= 1; y++) for (int x = -2; x <= 1; x++) { vec4 a = texture2D(tL, vUv + (vec2(float(x), float(y)) + 0.5) * uPx); float w = 1.0 / (0.02 + abs(a.z - D) / (D + 0.004) * 6.0); s += a.xy * w; wt += w; } s /= wt;
      ao = mix(1.0, s.x, uAo); float k = smoothstep(1.6, 4.5, max(c.r, max(c.g, c.b))); vec3 tint = mix(vec3(0.9, 0.96, 1.1), vec3(1.0), ao); c.rgb *= mix(vec3(ao) * tint, vec3(1.0), k) * mix(1.0, s.y, uStr * (1.0 - k));
#endif
      }
    c.rgb += uRay * texture2D(tR, vUv).r;${city ? ' if (uFk > 0.0) { vec2 vp = 1.0 / vec2(textureSize(tV, 0)); c.rgb += (texture2D(tV, vUv + vp * vec2(-0.5, -0.5)).rgb + texture2D(tV, vUv + vp * vec2(0.5, -0.5)).rgb + texture2D(tV, vUv + vp * vec2(-0.5, 0.5)).rgb + texture2D(tV, vUv + vp * vec2(0.5, 0.5)).rgb) * 0.25; }' : ''} gl_FragColor = vec4(c.rgb, d < 0.99999 ? -vz(d) : 1500.0); }`);   // the alpha carries the distance for the blur of speed
  const mC = mkC(false), mL = mkC(true);
  const o = { type: THREE.UnsignedByteType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }, rA = new THREE.WebGLRenderTarget(2, 2, { ...o, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }), rR = new THREE.WebGLRenderTarget(2, 2, o), rV = new THREE.WebGLRenderTarget(2, 2, { ...o, type: THREE.HalfFloatType }), rS = new THREE.WebGLRenderTarget(2, 2, { ...o, type: THREE.HalfFloatType }), hV = [0, 1].map(() => rV.clone()), hS = [0, 1].map(() => rS.clone()), cw = new THREE.Vector3(1e6, 0, 0), cq = new THREE.Vector3(); let ph = 0, v = new THREE.Vector3(), w = new THREE.Vector3();
  return { uniforms: U, enabled: true, needsSwap: true, clear: false, renderToScreen: false, sunDir: v, ray: new THREE.Color(0, 0, 0), lite: false,
    setSize(x, y) { rA.setSize(Math.ceil(x / 2), Math.ceil(y / 2)); rR.setSize(Math.ceil(x / 4), Math.ceil(y / 4)); rV.setSize(Math.ceil(x / 4), Math.ceil(y / 4)); rS.setSize(Math.ceil(x / 2), Math.ceil(y / 2)); hV.forEach(t => t.setSize(rV.width, rV.height)); hS.forEach(t => t.setSize(rS.width, rS.height)); cw.x = 1e6; U.uPx.value.set(1 / Math.ceil(x / 2), 1 / Math.ceil(y / 2)); }, dispose() { rA.dispose(); rR.dispose(); rV.dispose(); rS.dispose(); [...hV, ...hS].forEach(t => t.dispose()); [mA, mR, mC, mL, mV, mS, mT].forEach(m => m.dispose()); },
    render(rn, wb, rb) { const tm = rn.toneMapping, go = (m, t) => { quad.material = m; rn.setRenderTarget(t); rn.render(sc, cam); }; U.tDepth.value = rb.depthTexture; U.tDiffuse.value = rb.texture; U.tL.value = U.tR.value = U.tV.value = U.tS.value = null; if (!this.lite) go(mA, rA); let oV = rV, oS = rS; const lit = city && U.uFk.value > 0; if (lit) { U.uFr.value = this.lite ? 0 : (U.uFr.value + 1) % 16; go(mV, rV); if (!this.lite) { go(mS, rS); cq.setFromMatrixPosition(camera.matrixWorld); U.uCut.value = cq.distanceTo(cw) > 6 ? 1 : 0; cw.copy(cq); ph ^= 1; U.tC.value = rV.texture; U.tH.value = hV[ph ^ 1].texture; go(mT, oV = hV[ph]); U.tC.value = rS.texture; U.tH.value = hS[ph ^ 1].texture; go(mT, oS = hS[ph]); U.tC.value = U.tH.value = null; } } else cw.x = 1e6;
      w.copy(v).transformDirection(camera.matrixWorldInverse); const f = -w.z; if (!this.lite && f > 0.05 && this.ray.r + this.ray.g + this.ray.b > 0.001) { const P = camera.projectionMatrix.elements; U.uSun.value.set(w.x / f * P[0] * 0.5 + 0.5, w.y / f * P[5] * 0.5 + 0.5, Math.min(1, (f - 0.05) * 3)); U.uRay.value.copy(this.ray); go(mR, rR); } else U.uRay.value.setRGB(0, 0, 0);
      U.tL.value = rA.texture; U.tR.value = rR.texture; U.tV.value = oV.texture; U.tS.value = oS.texture; go(this.lite ? mL : mC, wb); U.uPv.value.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse); } };
}

// a light blur of speed for the one who drives: every point of the street is drawn out along the way it has moved over the screen since the last frame. The cabin around the driver and the driver's own car stay sharp
export function speedPass(THREE, camera, ShaderPass) { const now = new THREE.Matrix4(), prev = new THREE.Matrix4(); let first = true;
  const p = new ShaderPass({ uniforms: { tDiffuse: { value: null }, uProj: { value: camera.projectionMatrix }, uCw: { value: camera.matrixWorld }, uPv: { value: prev }, uAmt: { value: 0 }, uCar: { value: new THREE.Vector4(0, 0, 0, 0) } }, vertexShader: VS,
    fragmentShader: `uniform sampler2D tDiffuse; uniform mat4 uProj, uCw, uPv; uniform float uAmt; uniform vec4 uCar; varying vec2 vUv; float ign(vec2 p){ return fract(52.9829189 * fract(dot(p, vec2(0.06711056, 0.00583715)))); }
      vec2 way(vec2 uv, float D){ vec3 W = (uCw * vec4((uv * 2.0 - 1.0) * vec2(D / uProj[0][0], D / uProj[1][1]), -D, 1.0)).xyz; if (D < 2.4 || uCar.w > 0.5 && distance(W.xz, uCar.xy) < uCar.z) return vec2(0.0); vec4 q = uPv * vec4(W, 1.0); vec2 v = (uv - (q.xy / q.w * 0.5 + 0.5)) * uAmt; float l = length(v); return v * min(1.0, 0.030 / max(l, 1e-5)); }
      void main(){ vec4 c = texture2D(tDiffuse, vUv); vec2 v = way(vUv, c.a); if (dot(v, v) < 1e-7) { gl_FragColor = vec4(c.rgb, 1.0); return; } vec3 s = c.rgb; float w = 1.0, j = ign(gl_FragCoord.xy) - 0.5;
        for (int i = 0; i < 8; i++) { vec2 u = clamp(vUv + v * ((float(i) + 0.5 + j) / 8.0 - 0.5), 0.001, 0.999); vec4 q = texture2D(tDiffuse, u); float k = q.a < 2.4 || dot(way(u, q.a), v) <= 0.0 ? 0.0 : 1.0; s += min(q.rgb, vec3(12.0)) * k; w += k; } gl_FragColor = vec4(s / w, 1.0); }` });
  Object.assign(p.uniforms.uProj, { value: camera.projectionMatrix }); Object.assign(p.uniforms.uCw, { value: camera.matrixWorld }); Object.assign(p.uniforms.uPv, { value: prev });   // the pass keeps copies of what it is given
  const r = p.render.bind(p); p.enabled = false; p.render = (...a) => { now.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse); if (first) prev.copy(now); first = false; r(...a); prev.copy(now); }; p.cut = () => { first = true; }; return p; }

// wide shadow map around the camera, redrawn only now and then
export function farShadow(THREE, scene, R = 430) { const l = new THREE.DirectionalLight(0xffffff, 1e-6), c = l.shadow.camera; l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -0.0012; l.shadow.normalBias = 0.9; l.shadow.autoUpdate = false; c.left = c.bottom = -R; c.right = c.top = R; c.near = 1; c.far = 1700; c.updateProjectionMatrix(); l.visible = false; scene.add(l, l.target);
  const p = new THREE.Vector3(1e9, 0, 0), d = new THREE.Vector3(); let n = 0;
  return { light: l, set(on) { if (l.visible !== on) { l.visible = on; p.x = 1e9; } }, update(x, y, z, dir) { if (!l.visible) return false; n++; if (Math.hypot(x - p.x, z - p.z) < 45 && d.distanceTo(dir) < 0.004 && n < 240) return false; n = 0; p.set(x, y, z); d.copy(dir); l.target.position.copy(p); l.position.copy(p).addScaledVector(dir, 800); l.target.updateMatrixWorld(); l.updateMatrixWorld(); l.shadow.needsUpdate = true; return true; } }; }

export const SKY_FS = NOISE => `varying vec3 vDir; uniform vec3 top, hor, glow, sunDir, sunCol, moonDir; uniform float stars, uTime, moon, uCl, uSt, uFr; ${NOISE}
    float cd(vec2 p, float t){ float a = fbm(p + t), b = fbm(p * 2.7 - t * 1.7 + a); return a * 0.72 + b * 0.36; }
    void main(){ vec3 d = normalize(vDir); float h = max(d.y, 0.0), sd = max(dot(d, sunDir), 0.0); vec3 c = mix(hor, top, 1.0 - pow(1.0 - h, 2.6)), g0 = glow * (pow(sd, 5.0) * 0.55 + 0.28 * (0.35 + 0.65 * sd) * pow(1.0 - h, 6.0)); c += g0;
      float dayS = step(0.02, sunCol.r); c += sunCol * (0.10 * pow(sd, 24.0) + 0.45 * pow(sd, 350.0) + 9.0 * smoothstep(0.99985, 0.99995, sd));
      if (stars > 0.0) { vec3 q = d * 190.0, ip = floor(q); float sv = h21(ip.xy + ip.z * 17.3); float st = step(0.9975, sv) * smoothstep(0.32, 0.0, length(fract(q) - 0.5)) * smoothstep(0.04, 0.3, d.y) * (0.6 + 0.4 * sin(uTime * 2.0 + sv * 900.0)); c += vec3(st) * stars * 1.6; }
      if (moon > 0.0) { float md = distance(d, moonDir); if (md < 0.4) { vec3 mu = normalize(cross(moonDir, vec3(0.0, 1.0, 0.0))), mv = cross(mu, moonDir); vec2 q = vec2(dot(d, mu), dot(d, mv)) / 0.030; float disc = smoothstep(1.0, 0.93, length(q)), nz = sqrt(max(0.0, 1.0 - dot(q, q))), sea = smoothstep(0.42, 0.62, vn(q * 1.6 + 3.1) * 0.62 + vn(q * 3.7 + 9.0) * 0.38), lit = smoothstep(-0.08, 0.30, dot(vec3(q, nz), normalize(vec3(-0.55, 0.25, 0.75))));   // seas, and a little of the disc in shadow
        c = mix(c, vec3(1.0, 0.97, 0.90) * (0.30 + 1.55 * lit) * (1.0 - 0.34 * sea) * (0.90 + 0.2 * vn(q * 11.0)), disc * moon); c += vec3(0.92, 0.94, 1.0) * moon * (0.13 * exp(-md * 12.0) + 0.20 * exp(-md * 55.0)) * (1.0 - disc); } }
      if (d.y > 0.0) { vec2 cp = d.xz / (d.y + 0.16), wd = vec2(0.86, 0.51); float t = uTime * 0.0035;
        float ci = fbm(vec2(dot(cp, wd) * 0.55, dot(cp, vec2(-wd.y, wd.x)) * 2.1) + t * 0.5 + 9.0); ci = smoothstep(0.42 + uCl * 0.5, 0.95, ci) * 0.5 * smoothstep(0.02, 0.25, d.y); c = mix(c, hor * 1.12 + glow * 0.3 + sunCol * 0.10 * (0.3 + pow(sd, 6.0)), ci);   // thin high clouds
        float lo = 0.60 + uCl * 0.75, k = cd(cp * 0.85, t), a = smoothstep(lo, lo + 0.24, k) * smoothstep(0.015, 0.16, d.y); if (a > 0.004) { vec2 s = normalize(sunDir.xz + 1e-4) * 0.16; float dn = max(k - lo, 0.0) * 1.6 + max(cd(cp * 0.85 + s, t) - lo, 0.0) * 2.6 + max(cd(cp * 0.85 + s * 2.4, t) - lo, 0.0) * 1.7, li = exp(-dn * 2.1);   // light reaching the cloud through its neighbours
          vec3 sh = mix(hor, top, 0.35) * 0.72 + glow * 0.10, lt = hor * 0.95 + sunCol * (0.20 + 0.65 * pow(sd, 8.0) * exp(-dn * 3.0)) + glow * (0.25 + 0.6 * sd); c = mix(c, mix(sh, lt, li), a * 0.94); } }
      if (uFr > 0.0 && sunCol.r > 0.02) {   // hard frost: crystals in the air draw a pillar over the sun, a ring round it and two mock suns
        float da = acos(clamp(dot(normalize(d.xz + 1e-5), normalize(sunDir.xz)), -1.0, 1.0)), dy = d.y - sunDir.y, an = acos(clamp(dot(d, sunDir), -1.0, 1.0));
        c += sunCol * uFr * (0.85 * exp(-da * da * 1500.0) * exp(-abs(dy) * (dy > 0.0 ? 4.6 : 7.0)) + 0.20 * exp(-pow((an - 0.384) / 0.016, 2.0)) + 0.9 * exp(-pow((da - 0.40) / 0.022, 2.0)) * exp(-pow(dy / 0.045, 2.0))); }
      gl_FragColor = vec4(c, 1.0); vec3 fl = hor;
      gl_FragColor.rgb = mix(gl_FragColor.rgb, fl, uSt);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`;
