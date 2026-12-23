// The child's monster: fur body in any colour, eyes that look around and blink, and a mouth that really talks.
import { T, U, bend, paint } from '../../js/gfx.js';
let P, M; const C = s => new T.Color(s), deg = Math.PI / 180, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), mix = (a, b, k) => a + (b - a) * k;
export const setPack = p => { P = p; M = p._meta; };
export const COLORS = [['green', '#1fbf5f', '#d6ff9e'], ['blue', '#1c96d8', '#bdf1ff'], ['red', '#f0415f', '#ffd3b8'], ['purple', '#8a5cff', '#e9d2ff'], ['orange', '#ff8a14', '#ffe9a8'], ['yellow', '#f7bd12', '#fff6c4'], ['pink', '#ff6fb2', '#ffe2f0'], ['black', '#3b3d63', '#b9bde6']];
const IRIS = { green: '#8a5a2a', blue: '#ff9a2e', red: '#36b3c9', purple: '#35c76a', orange: '#2f8fff', yellow: '#7a4fe0', pink: '#4a7bff', black: '#ffcb2e' };
const DEF = 'uniform vec4 uM; uniform float uOpen,uSmile; vec3 mouthDef(vec3 p){ vec2 q=(p.xy-uM.xy)/uM.zw; float r=length(q*vec2(1.,.8)),f=(1.-smoothstep(1.05,2.3,r))*step(0.,p.z); p.y=mix(p.y,uM.y+(p.y-uM.y)*uOpen,f); p.y+=uSmile*f*(q.x*q.x-.45)*uM.w*.55; return p; }\n';
function furMat(u) {
  const m = new T.MeshStandardMaterial({ roughness: .95 }), ex = s => { Object.assign(s.uniforms, u);
    s.vertexShader = DEF + 'attribute vec4 paintc; uniform float uLen,uN,uTime; uniform vec3 uSway; uniform vec4 uE[3]; varying vec3 vPaint,vO; varying float vH,vKind;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
vH=float(gl_InstanceID)/uN; vPaint=paintc.rgb*paintc.rgb; vKind=floor(paintc.a*255.0/32.0+.5); vO=position; transformed=mouthDef(transformed);
if(vKind>6.5){ vec3 d=normalize(normal+vec3(0.,-.5*vH,0.)+uSway*vH+.10*vH*sin(uTime*2.6+position.yzx*4.)); float sh=1.; for(int i=0;i<3;i++) if(uE[i].w>0.) sh=min(sh,smoothstep(1.0,1.75,distance(position,uE[i].xyz)/uE[i].w)); vec2 mq=(position.xy-uM.xy)/uM.zw; if(position.z>0.&&uE[0].w>0.) sh=min(sh,.12+.88*smoothstep(1.05,1.75,length(mq))); transformed+=d*uLen*vH*mix(.12,1.,sh); } else if(gl_InstanceID>0) transformed=vec3(0.);`);
    s.fragmentShader = 'uniform vec3 uC,uB; uniform float uHit,uPat; varying vec3 vPaint,vO; varying float vH,vKind;\nfloat h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}\n' + s.fragmentShader
      .replace('#include <color_fragment>', `vec3 fc=vPaint; if(vKind>6.5){ float dk=0.; if(uPat>.5&&uPat<1.5){ vec3 g=vO*2.6+vec3(.3,.1,.2); vec3 cc=floor(g); float d=9.; for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++){ vec3 o=cc+vec3(i,j,k); vec3 c=o+.25+.5*vec3(h31(o),h31(o+7.),h31(o+13.)); d=min(d,length(g-c)-.16-.14*h31(o+3.)); } dk=1.-smoothstep(0.,.07,d); } else if(uPat>1.5&&uPat<2.5) dk=smoothstep(.1,.35,sin(vO.y*13.+.9*sin(vO.x*3.)))*smoothstep(.15,.5,abs(vO.x)+step(vO.z,0.)); else if(uPat>2.5) dk=smoothstep(.62,.7,h31(floor(vO*7.)))*0.+smoothstep(1.35,1.75,vO.y+.12*sin(vO.x*9.));
 vec3 c=mix(uC*.5,uC*1.08,vPaint.r/max(.001,1.-vPaint.g)); c=mix(c,uPat>2.5?uB:uC*.34,dk*.85); c=mix(c,uB*1.12,smoothstep(.10,.45,vPaint.g)); fc=c*mix(.62,1.,vPaint.b);
 vec3 q=vO*44.0; vec3 cl=floor(q); float r=h31(cl); vec3 f=fract(q)-.5; if(vH>0.0&&(r*1.15<vH||dot(f,f)>.34*(1.05-vH/max(r,.05)*.8))) discard; fc*=mix(.5,1.22,vH)*(.88+.24*r); } diffuseColor.rgb=mix(fc,vec3(1.),uHit);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=vKind>6.5?.95:.35;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=0.0;')
      .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*(vKind>6.5?.08+.10*vH:.03);');
  }; ex.key = 'monfur'; return bend(m, 1, ex);
}
function mouthMat(u) { const m = paint(), o = m.onBeforeCompile; m.onBeforeCompile = s => { o(s); Object.assign(s.uniforms, u); s.vertexShader = DEF + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed=mouthDef(transformed);'); }; m.customProgramCacheKey = () => 'monmouth'; return m; }
const hard = paint(), white = hard;
export class Monster {
  constructor({ shells = 14, scale = 1 } = {}) {
    this.g = new T.Group(); this.root = new T.Group(); this.g.add(this.root); this.root.scale.setScalar(scale); this.sc = scale; this.shells = shells; this.t = Math.random() * 9; this.st = 'idle'; this.tt = 0; this.look = new T.Vector2(); this.lk = new T.Vector2(); this.mood = 'happy'; this.talk = 0; this.op = .5; this.sm = .3; this.bl = 0; this.nb = 2; this.br = 0; this.vy = 0; this.sway = new T.Vector3();
    this.u = { uLen: { value: .15 }, uN: { value: shells }, uSway: { value: this.sway }, uHit: { value: 0 }, uC: { value: C('#fff') }, uB: { value: C('#fff') }, uPat: { value: 0 }, uM: { value: new T.Vector4(0, 1, 1, 1) }, uE: { value: [0, 1, 2].map(() => new T.Vector4(0, 0, 0, 0)) }, uOpen: { value: .5 }, uSmile: { value: .3 } };
    this.fur = furMat(this.u); this.fur2 = furMat({ ...this.u, uE: { value: [0, 1, 2].map(() => new T.Vector4(0, 0, 0, 0)) } }); this.mm = mouthMat(this.u); this.lidM = paint(); this.irM = paint();
  }
  fmesh(geo, face) { const n = 24, im = new T.InstancedMesh(geo, face ? this.fur : this.fur2, n), I = new T.Matrix4(); for (let i = 0; i < n; i++) im.setMatrixAt(i, I); im.count = this.shells; im.frustumCulled = false; im.castShadow = true; im.receiveShadow = true; this.furs.push(im); return im; }
  detail(n) { this.shells = n; this.u.uN.value = n; for (const f of this.furs || []) f.count = n; }
  set(c) {
    c = this.c = { body: 'round', color: 'green', eyes: 2, teeth: 'sharp', deco: 'horns', pat: 0, face: '', neck: '', head: '', ...c }; const r = this.root, m = M[c.body], b = c.body; r.clear(); this.furs = []; const col = COLORS.find(x => x[0] === c.color) || COLORS[0];
    this.u.uC.value.set(col[1]); this.u.uB.value.set(col[2]); this.u.uPat.value = c.pat || 0; this.u.uM.value.set(m.mouth[0], m.mouth[1], m.mouth[3], m.mouth[4]); this.lidM.color.set(col[1]).multiplyScalar(.82); this.irM.color.set(IRIS[c.color]); [0, 1, 2].forEach(i => { const e = m.eyes[c.eyes][i]; e ? this.u.uE.value[i].set(e[0], e[1], e[2], e[3] * 1.04) : this.u.uE.value[i].set(0, 0, 0, 0); }); this.top = m.top; this.wide = m.arm[0];
    const add = (g, mat, to = r) => { const o = new T.Mesh(P[g], mat); o.castShadow = true; to.add(o); return o; }, body = this.body = new T.Group(); r.add(body); body.add(this.fmesh(P[b + '_body'], 1)); add(b + '_mouth', this.mm, body); if (c.teeth !== 'none') add(b + '_' + c.teeth, this.mm, body);
    this.lipM = this.mm; this.mm.color.set(col[1]).multiplyScalar(.7);
    this.arms = [1, -1].map(s => { const a = new T.Group(); a.position.set(s * (m.arm[0] - .06), m.arm[1], .02); a.scale.set(-s, 1, 1); const f = this.fmesh(P.arm); a.add(f); body.add(a); return a; });
    this.legs = [1, -1].map(s => { const a = new T.Group(); a.position.set(s * m.leg[0], m.leg[1], 0); a.scale.x = -s; a.add(this.fmesh(P.leg)); r.add(a); return a; });
    this.eyes = m.eyes[c.eyes].map(([x, y, z, q]) => { const e = new T.Group(); e.position.set(x, y, z + q * .16); e.scale.setScalar(q); add('eyeball', white, e); const i = add('iris', this.irM, e); const lo = new T.Group(), l = new T.Group(); lo.scale.z = .84; lo.add(l); add('lid', this.lidM, l).scale.z = 1.19; e.add(lo); if (c.face === 'glasses') { const s = add('specs', hard, e); s.position.z = .52; } body.add(e); return { e, i, l, x }; });
    const top = m.top, put = (g, x, y, z, s = 1, rz = 0, ry = 0, sx = 1) => { const o = add(g, hard, body); o.position.set(x, y, z); o.rotation.set(0, ry, rz); o.scale.set(s * sx, s, s); return o; }, ear = m.ear; this.wob = [];
    const hat = !!c.head; if (c.deco === 'horns') for (const s of [1, -1]) put('horn', s * ear[0] * .78, top - .2, 0, 1.05, 0, 0, s); if (c.deco === 'antennae') for (const s of [1, -1]) this.wob.push(put('antenna', s * .26, top - .06, 0, 1.15, 0, 0, s)); if (c.deco === 'bow') put('bow', hat ? .52 : .3, top - (hat ? .2 : .06), .3, .95, -.25); if (c.deco === 'ears') for (const s of [1, -1]) { const f = this.fmesh(P.ear); f.position.set(s * ear[0] * .8, top - .12, 0); f.rotation.z = -s * .45; f.scale.setScalar(1.05); body.add(f); this.wob.push(f); }
    if (c.neck === 'scarf') add(b + '_scarf', hard, body); if (hat) { const o = put('h_' + c.head, 0, top - ({ hat: .1, crown: .1, party: .08, propel: .08, flower: -.02, uni: .04 }[c.head] || .1), 0, c.head === 'flower' ? 1.2 : 1.02); this.hat = o; } else this.hat = null; return this;
  }
  play(s, d) { this.st = s; this.tt = 0; this.dur = d || { jump: .9, cheer: 2.2, wave: 2.4, no: .8, hit: .7, dance: 1e9, sleep: 1e9, idle: 1e9, sad: 1e9 }[s] || 1.2; if (s === 'jump' || s === 'cheer') this.mood = 'happy'; return this; }
  update(dt, cam) {
    if (!this.c) return; this.t += dt; this.tt += dt; if (this.tt > this.dur) this.play('idle'); const t = this.t, q = this.tt, s = this.st, r = this.root, b = this.body, S = Math.sin, k = 1 - Math.exp(-dt * 12);
    let y = 0, ry = 0, rz = S(t * 1.3) * .025, sq = 1 + S(t * 2.1) * .018, al = .12 + S(t * 2.1) * .06, ar = al, lx = 0, alx = 0, arx = 0, legL = 0, legR = 0, open = .28, smile = .35, lid = .1, ang = 0;
    if (s === 'jump') { const p = q / this.dur, h = S(Math.PI * clamp((p - .12) / .7, 0, 1)); y = h * 1.1; sq = p < .12 ? .84 : p > .82 ? .88 : 1 + h * .1; al = ar = 2.4 * h + .2; open = .9; }
    else if (s === 'cheer') { const p = (q * 2) % 1; y = Math.abs(S(p * Math.PI)) * .55; sq = 1 + (p < .15 ? -.12 : .06); al = ar = 2.3 + S(q * 16) * .25; ry = S(q * 3) * .4; open = 1; smile = .8; }
    else if (s === 'wave') { ar = 2.35 + S(q * 10) * .35; rz = .06; open = .6; smile = .6; }
    else if (s === 'dance') { const p = q * 6.6; y = Math.abs(S(p * .5)) * .22; rz = S(p * .5) * .14; ry = S(p * .25) * .55; al = 1.2 + S(p) * .8; ar = 1.2 - S(p) * .8; legL = S(p * .5) * .4; legR = -legL; open = .6; smile = .7; }
    else if (s === 'no') { ry = S(q * 18) * .28 * (1 - q / this.dur); open = .15; smile = -.2; }
    else if (s === 'hit') { rz = S(q * 26) * .22 * (1 - q / this.dur); sq = 1 - .16 * (1 - q / this.dur); open = .9; smile = -.3; this.u.uHit.value = clamp(.5 - q * 2, 0, 1); al = ar = 1.8; }
    else if (s === 'sleep') { sq = 1 + S(t * 1.2) * .04; rz = .08; lid = 1; open = .12; smile = .1; al = ar = .05; }
    if (this.mood === 'sad') { smile = -.55; open = .2; lid = .38; ang = -.4; } if (this.mood === 'angry') { smile = -.35; open = Math.max(open, .45); lid = .36; ang = .5; } if (this.mood === 'listen') { smile = .3; open = .22; rz += .1; lid = 0; }
    if (s !== 'hit') this.u.uHit.value *= .8;
    if (this.talk > 0) open = .3 + this.talk * 1.0 * (.55 + .45 * S(t * 19) * S(t * 7.3));
    this.op = mix(this.op, open, 1 - Math.exp(-dt * 22)); this.sm = mix(this.sm, smile, k); this.u.uOpen.value = Math.max(.1, this.op); this.u.uSmile.value = this.sm;
    const py = r.position.y; r.position.y = mix(py, y * this.sc, 1 - Math.exp(-dt * 26)); this.vy = mix(this.vy, (r.position.y - py) / Math.max(dt, .001), .2); r.rotation.y = mix(r.rotation.y, ry, k); b.rotation.z = mix(b.rotation.z, rz, k); const q2 = b.scale.y = mix(b.scale.y, sq, k); b.scale.x = b.scale.z = 1 / Math.sqrt(q2);
    this.sway.set(S(t * 1.7) * .1, clamp(-this.vy * .1, -.7, .7), S(t * 1.3) * .08); const [L, R] = this.arms; const as = (a, v, sg) => { a.rotation.z = mix(a.rotation.z, v * sg, k); }; as(L, al, 1); as(R, ar, -1);
    this.legs[0].rotation.x = legL; this.legs[1].rotation.x = legR; for (const l of this.legs) l.position.y = M[this.c.body].leg[1] - 0 + (q2 - 1) * .2; this.wob.forEach((w, i) => { w.rotation.z = (w.userData.z ?? (w.userData.z = w.rotation.z)) + S(t * 3 + i) * .07 - this.vy * .02; });
    if (this.hat && this.c.head === 'propel') this.hat.rotation.y += dt * (s === 'idle' ? 2 : 14);
    if ((this.nb -= dt) < 0) { this.nb = 1.6 + Math.random() * 3.6; this.bl = 1; } this.bl = Math.max(0, this.bl - dt * 5.5); this.lk.lerp(this.look, 1 - Math.exp(-dt * 7)); this.br = mix(this.br, lid, k); const close = Math.max(this.br, S(Math.min(1, this.bl) * Math.PI));
    for (const e of this.eyes) { e.i.rotation.set(-this.lk.y * .55, this.lk.x * .6, 0); e.l.rotation.set(mix(-1.05, .95, close), 0, 0); e.e.rotation.z = -ang * Math.sign(e.x || .0001) * (this.eyes.length > 1 ? 1 : 0); }
  }
  dispose() { this.furs.forEach(f => f.dispose()); [this.fur, this.fur2, this.mm, this.lidM, this.irM].forEach(m => m.dispose()); this.g.removeFromParent(); }
}
