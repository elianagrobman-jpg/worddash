// The runner is one of the furry monsters, with moves of its own and a hat.
import { T } from '../../js/gfx.js';
import { Monster, heroMat } from '../../js/actors.js';
const S = Math.sin, C = Math.cos;
export const PALS = [
  { id: 'chompa', he: 'צ׳וֹמְפָּה', say: 'M_chompa', c: '#ff7a4a' }, { id: 'fluffy', he: 'פְלָאפִי', say: 'M_fluff', c: '#ff9ccf' },
  { id: 'gloop', he: 'גְלוּפּ', say: 'M_gloop', c: '#6fe04a', world: 0 }, { id: 'blink', he: 'בְּלִינְקִי', say: 'M_blink', c: '#ffc93a', world: 1 }, { id: 'drip', he: 'דְרִיפִּי', say: 'M_drip', c: '#35c9ac', world: 2 }, { id: 'creaky', he: 'קְרִיקִי', say: 'M_creak', c: '#a57df0', world: 3 }, { id: 'king', he: 'הַמֶּלֶךְ סְטִינְקִי', say: 'M_king', c: '#9fd63a', world: 4 },
  { id: 'shadow', he: 'שֶׁדּוֹאוּ', say: 'M_shadow', c: '#6f8fd8', price: 2500 }, { id: 'sparkle', he: 'סְפַּרְקֶל', say: 'M_sparkle', c: '#d98bff', price: 4000 } ];
export const HATS = [{ id: '', he: 'בְּלִי כּוֹבַע' }, { id: 'party', he: 'מְסִבָּה', price: 300, say: 'x_a_partyhat' }, { id: 'flower', he: 'פֶּרַח', price: 500 }, { id: 'propel', he: 'פְּרוֹפֶּלֶר', price: 700, say: 'x_a_propeller' }, { id: 'tophat', he: 'צִילִינְדֶר', price: 1000, say: 'x_a_tophat' }, { id: 'horn', he: 'חַד קֶרֶן', price: 1400 }, { id: 'crown', he: 'כֶּתֶר', price: 2000, say: 'x_a_crown' }];
export class Runner extends Monster {
  constructor(packs, shells) { super(packs, shells); this.st = 'idle'; this.spin = 0; this.yaw = 0; this.hats = {}; }
  dress(h) { this.hat = h; const c = this.cur; if (!c) return; if (c.hat) c.body.remove(c.hat); c.hat = null; if (!h) return; const m = this.hats[h] || (this.hats[h] = new T.Mesh(this.p['x_' + h], heroMat)); m.castShadow = true; m.frustumCulled = false; m.position.set(0, c.M.top - .06 + (this.id === 'king' ? .12 : 0), 0); m.rotation.set(-.08, 0, h === 'propel' || this.id === 'king' ? 0 : -.14); m.scale.setScalar(1.05); c.body.add(m); c.hat = m; }
  set(id) { super.set(id); this.dress(this.hat); }
  update(dt, v = 9, { lean = 0 } = {}) { const c = this.cur; if (!c) return; this.t += dt; const t = this.t, s = this.st; this.ph += dt * (7 + v * .55); const p = this.ph, a = S(p), q = Math.abs(C(p)); let y = 0, sq = 1, rx = 0, rz = 0, ry = 0, al = [0, 0, 0], ar = [0, 0, 0], ll = 0, lr = 0, k0 = 20;
    if (s === 'run') { y = q * .3; sq = 1 + (q - .5) * .16; rx = -.12; rz = a * .1; al = [a * 1.15 + .2, 0, -.5]; ar = [-a * 1.15 + .2, 0, .5]; ll = a * 1.1; lr = -a * 1.1; }
    else if (s === 'jump') { sq = 1.14; al = [2.9, 0, -.5]; ar = [2.9, 0, .5]; ll = .9; lr = -.5; }
    else if (s === 'fall') { sq = 1.05; const f = S(t * 24) * .3; al = [.3, 0, -1.9 + f]; ar = [.3, 0, 1.9 - f]; ll = .4; lr = -.4; }
    else if (s === 'roll') { sq = .82; al = [1.9, 0, .5]; ar = [1.9, 0, -.5]; ll = lr = 1.3; }
    else if (s === 'fly') { rz = S(t * 2.6) * .12; al = [3.0, 0, -.2]; ar = [3.0, 0, .2]; ll = S(t * 5) * .5; lr = -S(t * 5) * .5; }
    else if (s === 'trip') { const k = Math.max(0, 1 - t / .7); y = k * .2; rz = S(t * 24) * .28 * k; al = [1.4, 0, -1.4]; ar = [1.4, 0, 1.4]; ll = a; lr = -a; }
    else if (s === 'win') { const j = Math.abs(S(t * 5)); y = j * .8; sq = 1 + (j - .5) * .2; al = [2.9 + .2 * S(t * 12), 0, -.5]; ar = [2.9 - .2 * S(t * 12), 0, .5]; ll = lr = j * .5; }
    else if (s === 'dance') { const h = S(t * 5), j = Math.abs(S(t * 5)); y = j * .22; ry = h * .5; rz = h * .16; sq = 1 + (j - .5) * .1; al = [1.6 + h * 1.2, 0, -.6]; ar = [1.6 - h * 1.2, 0, .6]; ll = Math.max(0, h) * .7; lr = Math.max(0, -h) * .7; }
    else { const w = S(t * 2.4); sq = 1 + w * .025; al = [.15 + w * .08, 0, -.12]; ar = [.15 - w * .08, 0, .12]; rz = S(t * 1.2) * .03; if (s === 'wave') { ar = [2.7, 0, .5 + .35 * S(t * 9)]; y = Math.abs(S(t * 4)) * .1; } }
    const k = 1 - Math.exp(-k0 * dt), B = c.body, r = (o, z) => { o.rotation.x += (z[0] - o.rotation.x) * k; o.rotation.z += ((z[2] || 0) - o.rotation.z) * k; }; B.position.y += (y - B.position.y) * k; const n = 1 / Math.sqrt(sq); B.scale.set(n, sq, n); r(B, [rx, 0, rz - lean * .22]); B.rotation.y += (ry - B.rotation.y) * k; r(c.aL, al); r(c.aR, ar); r(c.lL, [ll]); r(c.lR, [lr]); c.lL.position.y = c.lR.position.y = c.M.leg[1] + y * .7;
    const R = c.root; if (s === 'roll') { this.spin += dt * 13; const w = -this.spin; R.rotation.x = w; R.position.set(0, .95 - C(w) * 1.1, -S(w) * 1.1); } else { this.spin = 0; R.rotation.x = 0; R.position.set(0, 0, 0); }
    if (c.hat && this.hat === 'propel') c.hat.rotation.y += dt * (s === 'fly' || s === 'jump' ? 22 : 7);
    for (const f of c.fur) { const u = f.userData.fur; u.uHit.value = 0; u.uSway.value.set(-(rz - lean * .3) * 2, -(y * 1.2 - .1), s === 'run' ? .5 : 0); } }
}
