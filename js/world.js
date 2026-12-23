// The streets: themes, scenery, instanced drawing and light.
import { T, U, paint, loadPack, makeSky, bend } from './gfx.js';
export const LANE = 2.6, ROOF = 3.1, TILE = 10; const C = s => new T.Color(s), R = Math.random;
export const THEMES = {
  city: { sky: ['#2b86e8', '#7cc6f7', '#ffe3c0', '#fff0c8'], sun: [.55, .42, -.72], sunr: .055, cloud: .52, cloudc: '#ffffff', stars: 0, aur: 0, light: '#fff0d2', li: 3.1, env: .62, fogA: '#a9d8f7', fogB: '#e8dcc9', fog: [55, 185], win: .12, winDay: '#8fd0ff', glow: 1.7, rim: '#fff3df', bloom: .42, sat: 1.12, dust: '#ffffff',
    b: ['b1', 'b2', 'b3', 'b4', 'b5', 'b6'], bx: 10.2, bw: 9.3, near: [['tree', .5, 6.6], ['tree2', .5, 6.6], ['bench', .4, 6.1, 1], ['hydrant', .3, 5.7], ['kiosk', .16, 7.6, 1], ['bus', .12, 7.6]], lamp: 20, sky2: [['sky0', 'sky1', 'sky2', 'sky3'], 12, 150, 1.5, -26], trains: ['t1', 't2', 't3'] },
  jungle: { sky: ['#1f9fb5', '#7fe0c4', '#fff3b0', '#fff6c0'], sun: [-.5, .5, -.7], sunr: .06, cloud: .45, cloudc: '#fffdf0', stars: 0, aur: 0, light: '#fff3c4', li: 3.0, env: .66, fogA: '#a8e8c8', fogB: '#cfeab0', fog: [40, 165], win: 0, winDay: '#c8ffd0', glow: 1.7, rim: '#f4ffd0', bloom: .46, sat: 1.12, dust: '#eaffb0',
    b: ['b1', 'b2', 'b3', 'b4', 'b3', 'b4', 'b2'], bx: 11.5, bw: 10.5, near: [['tree', .5, 7.4], ['tree2', .5, 7.6], ['p1', .3, 6.4], ['p2', .4, 5.9], ['p3', .5, 5.9], ['p4', .5, 6.0], ['p5', .3, 7.4], ['b5', .14, 7.4, 1]], lamp: 0, sky2: [['sky0', 'sky1', 'sky2'], 7, 175, 1.5, -26], trains: ['t1', 't2'] },
  ice: { sky: ['#1c2f86', '#6f7fe0', '#ffc4d8', '#ffe2e0'], sun: [.42, .16, -.9], sunr: .07, cloud: .34, cloudc: '#ffd9ea', stars: .55, aur: .5, light: '#ffe0dc', li: 2.5, env: .8, fogA: '#c9b9ec', fogB: '#e9d3ee', fog: [45, 175], win: .75, winDay: '#bfe6ff', glow: 2, rim: '#dff2ff', bloom: .55, sat: 1.12, dust: '#ffffff', snow: 1,
    b: ['b1', 'b2', 'b3', 'b4', 'b1'], bx: 9.8, bw: 9.2, near: [['tree', .7, 7.2], ['tree2', .6, 7.9], ['p1', .16, 7.4], ['p2', .5, 7.0], ['p3', .4, 6.2, 1]], lamp: 20, sky2: [['sky0', 'sky1', 'sky2'], 8, 185, 1.35, -24], trains: ['t1', 't2', 't3'] },
  haunt: { sky: ['#0d0a34', '#3a2280', '#b05cc0', '#fff4d2'], sun: [-.32, .3, -.9], sunr: .13, cloud: .4, cloudc: '#7a55b8', stars: 1, aur: 0, light: '#c9c4ff', li: 2.5, env: .95, fogA: '#54308f', fogB: '#5a3a86', fog: [30, 150], win: 1, winDay: '#7a6acc', glow: 2.3, rim: '#c9a8ff', bloom: .7, sat: 1.15, dust: '#9dff8a',
    b: ['b1', 'b2', 'b3', 'b4'], bx: 11, bw: 10.2, near: [['tree', .5, 7], ['tree2', .5, 7.6], ['p1', .35, 6.8, 1], ['p2', .35, 6.8, 1], ['p3', .35, 6.6, 1], ['p4', .4, 6.4, 1]], lamp: 20, sky2: [['sky0', 'sky1', 'sky2'], 7, 180, 1.5, -26], trains: ['t1', 't2', 't3'] },
  space: { sky: ['#070a2c', '#1d2470', '#5b45b8', '#fff2d8'], sun: [.5, .4, -.8], sunr: .05, cloud: 0, cloudc: '#ffffff', stars: 1.4, aur: .35, light: '#fff0e0', li: 2.9, env: .9, fogA: '#2a2a80', fogB: '#40308f', fog: [55, 185], win: .9, winDay: '#7ae0ff', glow: 2.2, rim: '#a8c8ff', bloom: .65, sat: 1.14, dust: '#9fe4ff',
    b: ['b1', 'b2', 'b3', 'b4', 'b5'], bx: 9.6, bw: 9.6, near: [['tree', .5, 6.6], ['tree2', .5, 6.8], ['p1', .3, 7], ['p2', .3, 7]], lamp: 20, sky2: [['sky0', 'sky1', 'sky2'], 5, 230, 1.2, 4], trains: ['t1', 't2', 't3'] }
};
/** many copies of one model in one draw call */
export class Batch {
  constructor(geo, mat, cap, shadow) { const m = this.m = new T.InstancedMesh(geo, mat, cap); this.cap = cap; this.n = 0; this.near = 0; this.a = m.instanceMatrix.array; m.frustumCulled = false; m.count = 0; m.castShadow = !!shadow; m.receiveShadow = true; m.instanceMatrix.setUsage(T.DynamicDrawUsage);
    if (shadow) { let n = 0; m.onBeforeShadow = () => { n = m.count; m.count = Math.max(0, this.near); }; m.onAfterShadow = () => { m.count = n; }; } }
  begin() { this.n = this.near = 0; this.lim = Batch.shadowZ; }
  put(x, y, z, ry = 0, sx = 1, sy = sx, sz = sx, col) { if (this.n >= this.cap) return; const i = this.n++, a = this.a, o = i * 16, c = Math.cos(ry), s = Math.sin(ry); a[o] = c * sx; a[o + 1] = 0; a[o + 2] = -s * sx; a[o + 3] = 0; a[o + 4] = 0; a[o + 5] = sy; a[o + 6] = 0; a[o + 7] = 0; a[o + 8] = s * sz; a[o + 9] = 0; a[o + 10] = c * sz; a[o + 11] = 0; a[o + 12] = x; a[o + 13] = y; a[o + 14] = z; a[o + 15] = 1; if (col) this.m.setColorAt(i, col); if (z > this.lim) this.near = this.n; }
  end() { const m = this.m; m.count = this.n; m.visible = this.n > 0; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
}
Batch.shadowZ = -50;
const packs = {}; export const getPack = (id, cb) => packs[id] || (packs[id] = loadPack(THEMES[id].url || new URL(`../models/${id}.txt`, import.meta.url).href, cb).catch(e => { delete packs[id]; throw e; }));
const rnd = s => { let a = s * 2654435761 >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
export class World {
  constructor(r, scene, common) { this.r = r; this.scene = scene; this.common = common; this.mat = paint({ envMapIntensity: 1 }); this.far = paint({ fogK: .62, curve: 0 }); this.sky = makeSky(); scene.add(this.sky); this.org = 0; this.dist = 190; this.sets = {}; this.sq = 0; this.swayT = 0;
    const sun = this.sun = new T.DirectionalLight('#fff', 3); sun.castShadow = true; sun.shadow.bias = -.0006; sun.shadow.normalBias = .035; const c = sun.shadow.camera; c.left = -13; c.right = 13; c.top = 30; c.bottom = -14; c.near = 1; c.far = 90; scene.add(sun, sun.target);
    this.pm = new T.PMREMGenerator(r); this.obs = {}; this.grp = new T.Group(); scene.add(this.grp); }
  shadowSize(n) { const s = this.sun.shadow; if (s.mapSize.x === n) return; s.mapSize.set(n, n); if (s.map) { s.map.dispose(); s.map = null; } this.sun.castShadow = n > 0; }
  async use(id, onBytes) { const P = await getPack(id, onBytes); this.apply(id, P); }
  apply(id, P) { const th = THEMES[id]; this.id = id; this.th = th; this.P = P; this.grp.clear(); let s = this.sets[id];
    if (!s) { s = this.sets[id] = { st: {}, dy: {} }; const casts = /^(t\d|ramp|low|high|block|tree|tree2|lamp|fence|p\d|bench|kiosk|hydrant)$/; for (const k in P) { if (k === '_meta') continue; if (/^sky/.test(k)) { s.st[k] = new Batch(P[k], this.far, 14); s.st[k].m.renderOrder = -50; } else s.st[k] = new Batch(P[k], this.mat, /^(track|ground|fence)$/.test(k) ? 50 : 44, casts.test(k)); } for (const k of th.trains) s.dy[k] = new Batch(P[k], this.mat, 6, true); }
    this.st = s.st; this.dy = s.dy; for (const q of [s.st, s.dy]) for (const k in q) this.grp.add(q[k].m);
    const u = this.sky.userData.u; ['top', 'mid', 'low', 'sunc'].forEach((k, i) => u[k].value.set(th.sky[i])); u.sun.value.set(...th.sun).normalize(); u.sunr.value = th.sunr; u.cloud.value = th.cloud; u.cloudc.value.set(th.cloudc); u.stars.value = th.stars; u.aur.value = th.aur;
    U.uFogA.value.set(th.fogA); U.uFogB.value.set(th.fogB); U.uWin.value = th.win; U.uWinDay.value.set(th.winDay); U.uGlow.value = th.glow; U.uRim.value.set(th.rim); this.sun.color.set(th.light); this.sun.intensity = th.li; const v = new T.Vector3(...th.sun); v.y = Math.max(.75, v.y * 1.6); v.z *= -.35; this.dir = v.normalize(); this.setDist(this.dist);
    if (!s.env) { const es = new T.Scene(), sk = makeSky(); for (const k in u) if (k !== 't') sk.userData.u[k].value = u[k].value; sk.userData.u.stars.value = 0; es.add(sk); const f = new T.Mesh(new T.CircleGeometry(60, 24), new T.MeshBasicMaterial({ color: C(th.fogB).multiplyScalar(.55) })); f.rotation.x = -Math.PI / 2; f.position.y = -3; es.add(f); s.env = this.pm.fromScene(es, .03, .1, 500).texture; }
    this.scene.environment = s.env; this.scene.environmentIntensity = th.env; this.dirty = true; }
  setDist(d) { this.dist = d; const k = d / 190, f = this.th.fog; U.uFog.value.set(f[0] * k, f[1] * k); this.dirty = true; }
  z(d) { return -(d - this.org); }
  /** draws everything between just behind the runner and the fog */
  build(pd, list) { this.dirty = false; this.bd = pd; const { st, th } = this, Z = d => -(d - this.org), a0 = Math.floor((pd - 14) / TILE), a1 = Math.ceil((pd + this.dist) / TILE); for (const k in st) st[k].begin(); Batch.shadowZ = Z(pd + 46); for (const k in st) st[k].lim = Batch.shadowZ;
    for (let i = a0; i < a1; i++) { const z = Z(i * TILE), q = rnd(i + 7); st.track.put(0, 0, z); st.ground.put(-4.6, 0, z); st.ground.put(4.6, 0, z - TILE, Math.PI); if (!(this.id === 'city' && i % 9 === 4)) { st.fence.put(-4.95, 0, z); st.fence.put(4.95, 0, z); }
      if (th.lamp && i * TILE % th.lamp === 0) { st.lamp.put(-5.5, 0, z, 0); st.lamp.put(5.5, 0, z - TILE / 2, Math.PI); } if (i % 24 === 11) st.bridge.put(0, 0, z);
      for (const s of [-1, 1]) for (let h = 0; h < 2; h++) { let r = q(); for (const [k, p, x, face] of th.near) { const pp = p * .36; if (r < pp) { st[k].put(s * (x + q() * .8), 0, z - 2.4 - h * 5 - q() * 1.5, face ? -s * Math.PI / 2 : q() * 6.28 * (k !== 'bus'), .9 + q() * .25); break; } r -= pp; } } }
    const bw = th.bw, b0 = Math.floor((pd - 16) / bw), b1 = Math.ceil((pd + this.dist) / bw); for (let i = b0; i < b1; i++) for (const s of [-1, 1]) { const q = rnd(i * 2 + (s > 0) + 991); q(); if (this.id !== 'city' && q() < .16) continue; const k = th.b[q() * th.b.length | 0]; st[k].put(s * (th.bx + q() * 1.2), 0, Z(i * bw + (s > 0 ? bw / 2 : 0)), -s * Math.PI / 2, 1, .92 + q() * .2, 1); }
    const [ks, n, D, sc, y] = th.sky2; for (let i = 0; i < n; i++) { const q = rnd(i + 55), a = (i + .5) / n * 2 - 1; st[ks[i % ks.length]].put((a * 120 + q() * 9) * (Math.abs(a) < .12 ? 1.9 : 1), y + q() * 6, Z(pd) - D - q() * 40, q() * 6, sc * (.8 + q() * .5)); }
    for (const o of list) { if (o.dy || o.gone || o.d > pd + this.dist || o.d + (o.len || 0) < pd - 14) continue; const b = st[o.m]; b && b.put(o.lane * LANE, 0, Z(o.d), o.ry || 0); }
    for (const k in st) { st[k].end(); } }
  update(pd, x, t) { this.sky.position.set(0, 0, 0); const z = this.z(pd), s = this.sun; const snap = 1.2, zz = Math.round((z - 10) / snap) * snap; s.target.position.set(0, 0, zz); s.position.copy(this.dir); if (this.flip) s.position.z = -Math.abs(s.position.z) - .75, s.position.normalize(); s.position.multiplyScalar(45).add(s.target.position); s.target.updateMatrixWorld();
    if (this.dirty || pd - this.bd > TILE || pd < this.bd) return true; for (const k of this.th.sky2[0]) this.st[k].m.position.z = -(pd - this.bd); return false; }
}
