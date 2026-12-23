// Renderer building blocks: model loader, the shared world material (curved world, painted surfaces), sky, fur, post effects.
import * as T from '../lib/three.module.min.js';
export { T };

export const U = { // shared uniforms
  uBend: { value: new T.Vector2(0, 0.0011) }, uTime: { value: 0 }, uGlow: { value: 1.6 }, uWin: { value: 0 }, uWinCol: { value: new T.Color('#ffd98a') },
  uWinDay: { value: new T.Color('#9fd4ff') }, uFogA: { value: new T.Color('#bfe4ff') }, uFogB: { value: new T.Color('#ffd9b8') }, uFog: { value: new T.Vector2(60, 190) },
  uRim: { value: new T.Color('#fff2dd') }, uRimK: { value: .35 }, uZ: { value: 0 }
};
const BEND = `vec4 mvPosition=vec4(transformed,1.0);
#ifdef USE_BATCHING
 mvPosition=batchingMatrix*mvPosition;
#endif
#ifdef USE_INSTANCING
 mvPosition=instanceMatrix*mvPosition;
#endif
mvPosition=modelViewMatrix*mvPosition;
if(!isOrthographic&&uBendOn>.5){ float dz=max(0.0,-mvPosition.z-6.0); mvPosition.xy+=vec2(uBend.x,-uBend.y)*dz*dz; }
vFogZ=-mvPosition.z;
gl_Position=projectionMatrix*mvPosition;`;
const FOG = `{ float f=smoothstep(uFog.x,uFog.y,vFogZ); vec3 fc=mix(uFogB,uFogA,clamp(gl_FragCoord.y/uRes*1.0,0.0,1.0)); gl_FragColor.rgb=mix(gl_FragColor.rgb,fc,f*uFogOn); }`;
U.uRes = { value: 800 };

/** patch any built-in material so that it follows the world curve and the scene fog */
export function bend(m, fog = 1, extra, curve = 1) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, { uFogOn: { value: +fog }, uBendOn: { value: curve } });
    s.vertexShader = 'uniform vec2 uBend; uniform float uBendOn; varying float vFogZ;\n' + s.vertexShader.replace('#include <project_vertex>', BEND);
    s.fragmentShader = 'uniform vec3 uFogA,uFogB; uniform vec2 uFog; uniform float uRes,uFogOn; varying float vFogZ;\n' + s.fragmentShader.replace('#include <opaque_fragment>', '#include <opaque_fragment>\n' + FOG);
    extra && extra(s);
  };
  m.customProgramCacheKey = () => 'b' + fog + curve + (extra ? extra.key || extra.toString().length : '');
  return m;
}
/** One material for all painted models. Vertex alpha carries the surface kind. */
export function paint(opts = {}) {
  const { fogK = 1, curve = 1, ...o } = opts, m = new T.MeshStandardMaterial({ roughness: .8, metalness: 0, ...o });
  const ex = s => {
    s.vertexShader = 'attribute vec4 paintc; varying vec3 vPaint; varying float vKind; varying vec3 vWp;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
vPaint=paintc.rgb*paintc.rgb; vKind=floor(paintc.a*255.0/32.0+.5); vWp=(modelMatrix*vec4(transformed,1.0)).xyz;
#ifdef USE_INSTANCING
 vWp=(modelMatrix*instanceMatrix*vec4(transformed,1.0)).xyz;
#endif`);
    s.fragmentShader = 'uniform float uGlow,uWin,uRimK,uTime; uniform vec3 uWinCol,uWinDay,uRim; varying vec3 vPaint; varying float vKind; varying vec3 vWp;\n' + s.fragmentShader
      .replace('#include <color_fragment>', `vec3 tint=vec3(1.0);
#ifdef USE_COLOR
 tint=vColor.rgb;
#endif
float kind=floor(vKind+.5); bool isTint=kind>4.5&&kind<6.5; vec3 base=diffuseColor.rgb; diffuseColor.rgb=vPaint*(isTint?base*tint:vec3(1.0));`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=.86; if(kind==1.0||kind==6.0) roughnessFactor=.32; else if(kind==2.0) roughnessFactor=.3; else if(kind==4.0) roughnessFactor=.12;`)
      .replace('#include <metalnessmap_fragment>', `float metalnessFactor=kind==2.0?.85:0.0;`)
      .replace('#include <emissivemap_fragment>', `if(kind==3.0){ totalEmissiveRadiance+=vPaint*uGlow; diffuseColor.rgb*=.3; }
if(kind==6.0) totalEmissiveRadiance+=vPaint*base*tint*.12; if(kind==2.0) totalEmissiveRadiance+=vPaint*.2;
if(kind==4.0){ vec3 c=floor(vWp*vec3(.55,.42,.55)+.01); float h=fract(sin(dot(c,vec3(12.9,78.2,37.7)))*43758.5); float up=clamp(normalize(vNormal).y,0.0,1.0); totalEmissiveRadiance+=mix(uWinDay*(.10+.16*h),uWinCol*(h>.42?1.5:.05),uWin); }`)
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
{ float rim=pow(1.0-saturate(dot(normal,normalize(vViewPosition))),3.0); totalEmissiveRadiance+=uRim*rim*uRimK*(.3+.7*saturate(normal.y*.5+.5))*diffuseColor.rgb*2.0; }`)
      .replace('vec3 outgoingLight = totalDiffuse', 'vec3 outgoingLight = totalDiffuse');
  };
  ex.key = 'paint'; return bend(m, fogK, ex, curve);
}
/** loads the packed models made by tools/kit.py */
export async function loadPack(url, onBytes) {
  const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status);
  // base64 lines, decoded as they arrive
  const out0 = [], rd = r.body.getReader(), td = new TextDecoder(); let n = 0, rest = '';
  const dec = t => { const q = atob(t), u = new Uint8Array(q.length); for (let i = 0; i < q.length; i++) u[i] = q.charCodeAt(i); out0.push(u); n += u.length; };
  for (;;) { const { done, value } = await rd.read(); if (done) break; rest += td.decode(value, { stream: true }); onBytes && onBytes(value.length * .75); let i; while ((i = rest.indexOf('\n')) >= 0) { dec(rest.slice(0, i)); rest = rest.slice(i + 1); } }
  if (rest) dec(rest); const all = new Uint8Array(n); let o = 0; for (const p of out0) { all.set(p, o); o += p.length; }
  const b = all.buffer, hl = new DataView(b).getUint32(4, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, hl))), base = 8 + hl, out = {};
  for (const [k, g] of Object.entries(H.items)) {
    const G = new T.BufferGeometry(), q = new Uint16Array(b, base + g.p, g.n * 4), P = new Float32Array(g.n * 3), e = [0, 1, 2].map(i => (g.hi[i] - g.lo[i]) / 65535);
    for (let i = 0; i < g.n; i++) for (let j = 0; j < 3; j++) P[i * 3 + j] = g.lo[j] + q[i * 4 + j] * e[j];
    G.setAttribute('position', new T.BufferAttribute(P, 3)); G.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(new Int8Array(b, base + g.nr, g.n * 4), 4), 3, 0, true));
    G.setAttribute('paintc', new T.BufferAttribute(new Uint8Array(b, base + g.c, g.n * 4), 4, true));
    if (g.j != null) { G.setAttribute('skinIndex', new T.BufferAttribute(new Uint8Array(b, base + g.j, g.n * 4), 4)); G.setAttribute('skinWeight', new T.BufferAttribute(new Uint8Array(b, base + g.w, g.n * 4), 4, true)); }
    G.setIndex(new T.BufferAttribute(g.i32 ? new Uint32Array(b, base + g.i, g.t * 3) : new Uint16Array(b, base + g.i, g.t * 3), 1));
    G.computeBoundingBox(); G.computeBoundingSphere(); G.userData = g; out[k] = G;
  }
  out._meta = H.meta; return out;
}

/** fur: the same mesh drawn in shells pushed out along the normal */
export function furMesh(geo, shells = 14, len = .13) {
  const m = new T.MeshStandardMaterial({ roughness: .95 }), sh = { uLen: { value: len }, uN: { value: shells }, uSway: { value: new T.Vector3() }, uHit: { value: 0 } };
  const ex = s => {
    Object.assign(s.uniforms, sh);
    s.vertexShader = 'attribute vec4 paintc; uniform float uLen,uN,uTime; uniform vec3 uSway; varying vec3 vPaint,vO; varying float vH,vKind;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
vH=float(gl_InstanceID)/uN; vPaint=paintc.rgb*paintc.rgb; vKind=floor(paintc.a*255.0/32.0+.5); vO=position;
if(vKind>6.5){ vec3 d=normalize(normal+vec3(0.,-.55*vH,0.)+uSway*vH+.12*vH*sin(uTime*3.+position.yzx*4.)); transformed+=d*uLen*vH; } else if(gl_InstanceID>0) transformed=vec3(0.);`);
    s.fragmentShader = 'uniform float uHit; varying vec3 vPaint,vO; varying float vH,vKind;\nfloat h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}\n' + s.fragmentShader
      .replace('#include <color_fragment>', `vec3 fc=vPaint; if(vKind>6.5){ vec3 q=vO*46.0; vec3 c=floor(q); float r=h31(c); vec3 f=fract(q)-.5; if(vH>0.0&&(r*1.15<vH||dot(f,f)>.34*(1.05-vH/max(r,.05)*.8))) discard; fc*=mix(.42,1.28,vH)*(.86+.28*r); } diffuseColor.rgb=mix(fc,vec3(1.),uHit);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=vKind>6.5?.95:.35;')
      .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*(vKind>6.5?.10+.10*vH:.03);');
  }; ex.key = 'fur'; bend(m, 1, ex);
  const im = new T.InstancedMesh(geo, m, shells), I = new T.Matrix4(); for (let i = 0; i < shells; i++) im.setMatrixAt(i, I);
  im.frustumCulled = false; im.userData.fur = sh; im.setShells = n => { im.count = Math.min(shells, n); sh.uN.value = im.count; }; return im;
}
/** sky dome: gradient, sun or moon, drifting clouds, stars and northern lights */
export function makeSky() {
  const u = { top: { value: new T.Color() }, mid: { value: new T.Color() }, low: { value: new T.Color() }, sunc: { value: new T.Color() }, sun: { value: new T.Vector3(0, .3, -1) }, sunr: { value: .05 }, cloud: { value: .5 }, cloudc: { value: new T.Color('#fff') }, stars: { value: 0 }, aur: { value: 0 }, t: U.uTime };
  const m = new T.Mesh(new T.SphereGeometry(420, 40, 24), new T.ShaderMaterial({ uniforms: u, side: T.BackSide, depthWrite: false, depthTest: false, fog: false,
    vertexShader: 'varying vec3 d; void main(){ d=normalize(position); vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.); gl_Position=p.xyww; }',
    fragmentShader: `precision highp float; varying vec3 d; uniform vec3 top,mid,low,sunc,sun,cloudc; uniform float sunr,cloud,stars,aur,t;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);} float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);} float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}
void main(){ vec3 v=normalize(d); float y=v.y; vec3 c=mix(low,mid,smoothstep(-.06,.2,y)); c=mix(c,top,smoothstep(.14,.62,y)); float s=dot(v,normalize(sun));
 c+=sunc*(pow(max(s,0.),10.)*.22+pow(max(s,0.),90.)*.35); c=mix(c,sunc*1.7,smoothstep(1.-sunr*sunr*.5,1.-sunr*sunr*.42,s));
 if(stars>0.&&y>0.){ vec2 q=v.xz/(y+.35)*34.; vec2 g=floor(q); float r=h(g); vec2 o=vec2(h(g+3.1),h(g+9.7))*.7+.15; float st=smoothstep(.09*r+.02,0.,length(fract(q)-o))*step(.62,r)*(.55+.45*sin(t*2.+r*60.)); c+=st*stars*vec3(1.,.95,.9)*1.6*smoothstep(.0,.25,y); }
 if(aur>0.){ float a=0.; for(int i=0;i<3;i++){ float k=float(i); float w=.33+.12*k+.07*sin(v.x*4.+t*.25+k*2.)+.04*sin(v.x*11.-t*.4); a=max(a,smoothstep(.0,.03,y-w)*smoothstep(.34,.0,y-w)*(.6+.4*sin(v.x*46.+t*1.3+k))); } c+=a*aur*mix(vec3(.1,1.,.6),vec3(.55,.3,1.),smoothstep(.35,.75,y)); }
 if(cloud>0.&&y>.0){ vec2 q=v.xz/(y+.16)*1.15+vec2(t*.006,t*.01); float f=fb(q*1.6); float k=smoothstep(1.-cloud,1.-cloud+.24,f)*smoothstep(.02,.16,y); float sh=fb(q*1.6+vec2(.12,-.1)); c=mix(c,cloudc*mix(.82,1.12,smoothstep(.0,.35,f-sh+.17)),k*.92); }
 gl_FragColor=vec4(c,1.); #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`.replace('; #include', ';\n #include') }));
  m.frustumCulled = false; m.renderOrder = -100; m.userData.u = u; return m;
}
/** glow, colour grade, vignette and speed blur */
export class Post {
  constructor(r) { this.r = r; this.on = true; const o = { type: T.HalfFloatType, depthBuffer: false }; this.a = new T.WebGLRenderTarget(4, 4, { type: T.HalfFloatType, samples: 4 }); this.b = [0, 1, 2, 3].map(() => new T.WebGLRenderTarget(4, 4, o)); this.c = [0, 1, 2, 3].map(() => new T.WebGLRenderTarget(4, 4, o));
    const vs = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }', M = (u, f) => new T.ShaderMaterial({ uniforms: u, vertexShader: vs, fragmentShader: 'varying vec2 v; ' + f, depthTest: false, depthWrite: false });
    this.down = M({ t: { value: null }, k: { value: 0 }, px: { value: new T.Vector2() } }, 'uniform sampler2D t; uniform float k; uniform vec2 px; void main(){ vec3 c=(texture2D(t,v+px*vec2(-1,-1)).rgb+texture2D(t,v+px*vec2(1,-1)).rgb+texture2D(t,v+px*vec2(-1,1)).rgb+texture2D(t,v+px).rgb)*.25; if(k>0.){ c=min(c,vec3(6.)); float l=max(c.r,max(c.g,c.b)); c*=smoothstep(k,k+.7,l); } gl_FragColor=vec4(c,1.); }');
    this.blur = M({ t: { value: null }, d: { value: new T.Vector2() } }, 'uniform sampler2D t; uniform vec2 d; void main(){ vec3 c=texture2D(t,v).rgb*.227; c+=(texture2D(t,v+d*1.385).rgb+texture2D(t,v-d*1.385).rgb)*.316; c+=(texture2D(t,v+d*3.23).rgb+texture2D(t,v-d*3.23).rgb)*.07; gl_FragColor=vec4(c,1.); }');
    this.u = { t: { value: null }, b0: { value: null }, b1: { value: null }, b2: { value: null }, b3: { value: null }, glow: { value: .5 }, sp: { value: 0 }, vig: { value: .26 }, sat: { value: 1.1 }, flash: { value: new T.Vector4(0, 0, 0, 0) }, tm: U.uTime, asp: { value: 1 }, expo: { value: 1 } };
    this.fin = M(this.u, `uniform sampler2D t,b0,b1,b2,b3; uniform float glow,sp,vig,sat,tm,asp,expo; uniform vec4 flash;
vec3 tone(vec3 c){ c*=expo; float x=min(c.r,min(c.g,c.b)); float o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); const float s=.76; if(p>=s){ float d=1.-s; float np=1.-d*d/(p+d-s); c*=np/p; float g=1.-1./(.15*(p-np)+1.); c=mix(c,vec3(np),g);} return c; }
void main(){ vec2 q=v-.5; vec3 c; if(sp>.01){ c=vec3(0.); float r=dot(q,q); for(int i=0;i<6;i++) c+=texture2D(t,.5+q*(1.-sp*.05*r*4.*float(i))).rgb; c/=6.; } else c=texture2D(t,v).rgb;
 vec3 g=texture2D(b0,v).rgb*.8+texture2D(b1,v).rgb*.7+texture2D(b2,v).rgb*.6+texture2D(b3,v).rgb*.5; c+=g*glow; c=tone(c); float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,sat); c=mix(c,c*c*(3.-2.*c),.22);
 c*=1.-vig*smoothstep(.25,.95,length(q*vec2(min(1.,asp+.35),1.))*1.25); c=mix(c,flash.rgb,flash.a); gl_FragColor=vec4(c,1.); #include <colorspace_fragment>
 }`.replace('; #include', ';\n #include'));
    this.q = new T.Mesh(new T.PlaneGeometry(2, 2), this.fin); this.q.frustumCulled = false; this.sc = new T.Scene(); this.sc.add(this.q); this.cam = new T.Camera(); }
  size(w, h) { this.a.setSize(w, h); for (let i = 0; i < 4; i++) { const k = 2 << i + 1, a = Math.max(2, w / k | 0), b = Math.max(2, h / k | 0); this.b[i].setSize(a, b); this.c[i].setSize(a, b); } this.u.asp.value = w / h; }
  pass(m, to) { this.q.material = m; this.r.setRenderTarget(to); this.r.render(this.sc, this.cam); }
  render(s, c) { const r = this.r; if (!this.on) { r.setRenderTarget(null); r.render(s, c); return; }
    r.setRenderTarget(this.a); r.render(s, c); const auto = r.shadowMap.autoUpdate; r.shadowMap.autoUpdate = false; let src = this.a;
    for (let i = 0; i < 4; i++) { const d = this.down.uniforms; d.t.value = src.texture; d.k.value = i ? 0 : 1.05; d.px.value.set(.5 / src.width, .5 / src.height).multiplyScalar(i ? 1 : 2); this.pass(this.down, this.b[i]); src = this.b[i]; }
    for (let i = 0; i < 4; i++) { const b = this.blur.uniforms, w = this.b[i].width, h = this.b[i].height; b.t.value = this.b[i].texture; b.d.value.set(1.2 / w, 0); this.pass(this.blur, this.c[i]); b.t.value = this.c[i].texture; b.d.value.set(0, 1.2 / h); this.pass(this.blur, this.b[i]); this.u['b' + i].value = this.b[i].texture; }
    this.u.t.value = this.a.texture; this.pass(this.fin, null); r.shadowMap.autoUpdate = auto; }
}
/** soft round, star and confetti particles in one draw call */
export class Sparks {
  constructor(n = 420) { this.n = n; this.i = 0; this.p = new Float32Array(n * 3); this.v = new Float32Array(n * 3); this.c = new Float32Array(n * 4); this.s = new Float32Array(n * 2); this.l = new Float32Array(n * 3); const g = new T.BufferGeometry(); g.setAttribute('position', this.ap = new T.BufferAttribute(this.p, 3)); g.setAttribute('col', this.ac = new T.BufferAttribute(this.c, 4)); g.setAttribute('sz', this.as = new T.BufferAttribute(this.s, 2)); for (const a of [this.ap, this.ac, this.as]) a.setUsage(T.DynamicDrawUsage);
    this.m = new T.Points(g, new T.ShaderMaterial({ uniforms: { ...U, sc: { value: 800 } }, transparent: true, depthWrite: false, blending: T.NormalBlending, premultipliedAlpha: true,
      vertexShader: 'attribute vec4 col; attribute vec2 sz; uniform vec2 uBend; uniform float sc; varying vec4 c; varying float k; void main(){ c=col; k=sz.y; vec4 p=modelViewMatrix*vec4(position,1.); float d=max(0.,-p.z-6.); p.xy+=vec2(uBend.x,-uBend.y)*d*d; gl_Position=projectionMatrix*p; gl_PointSize=sz.x*sc/max(.5,-p.z); }',
      fragmentShader: 'varying vec4 c; varying float k; void main(){ vec2 q=gl_PointCoord*2.-1.; float a; float add=0.; if(k<.5){ a=pow(max(0.,1.-length(q)),1.6); add=1.; } else if(k<1.5){ float r=length(q); float s=max(0.,1.-abs(q.x)*6.-r*.4)+max(0.,1.-abs(q.y)*6.-r*.4); a=clamp(s*max(0.,1.-r),0.,1.); add=1.; } else if(k<2.5){ float an=c.a*14.+k*9.; float cs=cos(an),sn=sin(an); q=mat2(cs,-sn,sn,cs)*q; a=step(abs(q.x),.62)*step(abs(q.y),.4); } else a=smoothstep(1.,.5,length(q))*.5; a*=min(1.,c.a*2.); if(a<.01) discard; gl_FragColor=vec4(c.rgb*a*(add>0.?1.5:1.),a*(1.-add)); \n#include <colorspace_fragment>\n }' }));
    this.m.frustumCulled = false; this.m.renderOrder = 50; this.col = new T.Color(); }
  add(x, y, z, vx, vy, vz, life, size, color, kind = 0, grav = 0, drag = 0) { const i = this.i = (this.i + 1) % this.n; this.p.set([x, y, z], i * 3); this.v.set([vx, vy, vz], i * 3); this.col.set(color); this.c.set([this.col.r, this.col.g, this.col.b, 1], i * 4); this.s.set([size, kind], i * 2); this.l.set([life, grav, drag], i * 3); }
  burst(x, y, z, n, colors, { sp = 4, up = 2, life = .7, size = .22, kind = 1, grav = -9, drag = 1, vz = 0 } = {}) { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, b = Math.random() * 2 - 1, r = sp * (.4 + .6 * Math.random()); this.add(x, y, z, Math.cos(a) * r, b * r * .7 + up, Math.sin(a) * r + vz, life * (.6 + .6 * Math.random()), size * (.6 + .8 * Math.random()), colors[i % colors.length], kind, grav, drag); } }
  update(dt) { for (let i = 0; i < this.n; i++) { const a = this.c[i * 4 + 3]; if (a <= 0) { this.s[i * 2] = 0; continue; } const j = i * 3, L = this.l; this.c[i * 4 + 3] = Math.max(0, a - dt / L[j]); this.v[j + 1] += L[j + 1] * dt; const d = Math.exp(-L[j + 2] * dt); for (let k = 0; k < 3; k++) { this.v[j + k] *= d; this.p[j + k] += this.v[j + k] * dt; } } this.ap.needsUpdate = this.ac.needsUpdate = this.as.needsUpdate = true; }
}
