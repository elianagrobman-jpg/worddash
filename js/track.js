// Lays out what is ahead: obstacles that always leave a way through, coins, letters, power ups and quiz gates.
import { question, endlessNext } from './quiz.js';
const R = Math.random, pick = a => a[R() * a.length | 0], near = s => (s === 0 ? pick([-1, 1]) : R() < .8 ? 0 : s);
export const VQ = 12.5;
export class Track {
  constructor(run) { this.run = run; this.o = []; this.it = []; this.q = []; this.d = 34; this.safe = 0; this.segs = 0; this.pend = null; this.lastPow = 0; this.end = 0; this.recent = []; this.letters = 0; this.path = []; }
  ob(m, k, lane, d, x) { const o = { m, k, lane, d, len: k === 'T' ? 12 : k === 'R' ? 6 : 0, ...x }; this.o.push(o); return o; }
  item(k, lane, d, y = .95, x) { const o = { k, lane, d, y, ...x }; this.it.push(o); return o; }
  coins(lane, d, n, y = .95, step = 1.7) { for (let i = 0; i < n; i++) this.item('coin', lane, d + i * step, y); }
  arc(lane, d, v) { const n = 5, w = v * .62; for (let i = 0; i < n; i++) { const t = i / (n - 1) * 2 - 1; this.item('coin', lane, d + t * w / 2, .95 + 1.75 * (1 - t * t)); } }
  fill(to) { while (this.d < to && !this.end) this.next(); }
  next() { const r = this.run;
    if (this.tut) { this.tut = 0; this.tutor(); return; }
    this.action(this.segs++ ? r.secs : r.secs * .8);
    if (r.mode === 'stage' && !r.queue.length) { if (r.open > 0) return; this.end = this.d + 22; this.item('ring', 0, this.end, 2.6, { big: 1 }); return; }
    let it; if (r.mode === 'stage') it = r.queue.shift(); else { it = endlessNext(this.recent); this.recent.push(it.id); if (this.recent.length > 7) this.recent.shift(); }
    this.quiz(it); if (r.mode === 'endless' && this.segs % 5 === 0) { this.d += 14; this.item('ring', 0, this.d, 2.6, { big: 1, warp: 1 }); this.d += 26; } }
  quiz(it) { const r = this.run, q = question(it); r.open++; q.d0 = this.d + 3; const k = r.time; let d = q.d0 + q.time * k * VQ; q.sets.forEach((s, i) => { s.d = d; d += VQ * (3.0 * k + .1 * (q.sets[i + 1] ? q.sets[i + 1].t.join('').length / 6 : 0)); }); q.end = q.sets.at(-1).d; q.i = 0; this.q.push(q); this.d = q.end + VQ * 1.3; this.safe = q.sets.at(-1).ok - 1; }
  tutor() { const d = this.d; this.ob('block', 'B', 0, d + 16, { hint: 'side' }); this.coins(1, d + 12, 4); this.coins(-1, d + 12, 4); for (const l of [-1, 0, 1]) { this.ob('low', 'L', l, d + 46, { hint: 'up' }); this.ob('high', 'H', l, d + 74, { hint: 'down' }); this.arc(l, d + 46, 13); this.coins(l, d + 58, 4); } this.d += 94; this.segs = 1; this.quiz(this.run.queue.shift()); }
  /** a stretch of running. One lane is always passable, and lane changes always have room */
  action(secs) { const r = this.run, v = r.speedAt(this.d), D = r.hard, start = this.d, end = start + v * secs, tr = Math.max(8, v * .62); let sinceRamp = 0, jet = 0;
    const pow = r.dist(start) - this.lastPow > 260 && this.segs > 1; let powAt = pow ? start + (end - start) * (.15 + R() * .5) : 1e9;
    while (this.d < end) { const s = this.safe, d = this.d; let len = 12 + tr, n = near(s); if (R() < .28) n = s; const T = () => pick(r.trains), boss = r.boss;
      if (powAt < d) { powAt = 1e9; this.lastPow = r.dist(d); let k = pick(['magnet', 'x2', 'boots', 'jet', 'gift', 'magnet', 'x2']); if (boss && k === 'jet') k = 'x2'; if (k === 'jet' && end - d < 60) k = 'boots'; this.item(k, s, d + 5, 1.15); if (k === 'jet') { jet = 1; for (let c = d + 22, l = s; c < end - 12; c += 9) { this.coins(l, c, 5, 11.85, 1.8); if (R() < .6) l = near(l); } } }
      if (!boss && R() < .24 + .1 * D && this.segs > 1) { // over the roofs
        const cars = R() < .4 ? 1 : 2; len = 6 + 12 * cars + tr + 2; this.ob('ramp', 'R', s, d); for (let i = 0; i < cars; i++) this.ob(T(), 'T', s, d + 6 + i * 12); this.coins(s, d + 1.5, 3, 0, 1.6); this.it.slice(-3).forEach((c, i) => { c.y = .95 + 3.1 * (1.5 + i * 1.6) / 6; }); for (let i = 0; i < cars; i++) this.coins(s, d + 8 + i * 12, 5, 4.05, 1.9);
        for (const l of [-1, 0, 1]) if (l !== s) { if (R() < .55 + .3 * D) { const c = 1 + (R() < .5 && cars > 1); for (let i = 0; i < c; i++) this.ob(T(), 'T', l, d + 6 + i * 12); if (R() < .4) this.coins(l, d + 8, 5, 4.05, 1.9); } else this.ob(pick(['low', 'high', 'block']), 'x', l, d + 9 + R() * 4); }
      } else {
        const f = R(), mid = d + 6; let used = 0; if (f < .30 + .25 * D && this.segs) { const L = R() < .5; this.ob(L ? 'low' : 'high', L ? 'L' : 'H', s, mid); used = 1; if (L) this.arc(s, mid, v); else this.coins(s, mid - 2.6, 4, .55); }
        for (const l of [-1, 0, 1]) { if (l === s) continue; const q = R(), e = .82 - .5 * D - (this.segs === 0 ? .25 : 0) * -1; if (q < e * .35) { if (R() < .3) this.coins(l, d + 2, 4); continue; } if (!boss && q > .52) this.ob(T(), 'T', l, d + R() * 1.5); else if (q > .36) this.ob('block', 'B', l, mid + (R() - .5) * 5); else { const L = R() < .5; this.ob(L ? 'low' : 'high', L ? 'L' : 'H', l, mid + (R() - .5) * 3); } }
        if (!used && R() < .75) this.coins(s, d + 1.5, 6); if (n !== s && R() < .6) this.coins(n, d + 12 + tr * .55, 2);
      }
      const w = r.word; if (w && this.letters < 2 && d > start + v * 2 && !jet) { const i = w.got.findIndex((g, j) => !g && !w.out[j]); if (i >= 0 && R() < .5) { w.out[i] = 1; this.letters++; this.item('cube', n, d + len - 2.5, 1.25, { ch: w.t[i], li: i }); } }
      if (R() < .05) this.item('gem', n, d + len - 1, 1.1);
      this.path.push([d + len - tr, s, n]); this.safe = n; this.d += len; }
    this.letters = 0; for (const o of this.o) if (o.k === 'x') o.k = { low: 'L', high: 'H', block: 'B' }[o.m];
    if (!r.boss && this.segs > 1 && R() < .5 + .4 * D) { const s = this.safe, L = [-1, 0, 1].filter(l => l !== s), n = R() < .35 + .3 * D ? 2 : 1; for (const l of n === 2 ? L : [pick(L)]) { const de = this.d + 6 + R() * 6; this.ob(pick(r.trains), 'T', l, de, { dy: 1, de, k2: .4 }); } this.coins(s, this.d + 4, 5); this.path.push([this.d + 34, s, s]); this.d += 20; }
    this.seg = { a: start, b: this.d }; if (jet) this.it.filter(i => i.k === 'jet' && i.d >= start).forEach(i => { i.end = this.d; }); }
  prune(pd) { const k = pd - 20; this.o = this.o.filter(o => o.d + o.len > k); this.it = this.it.filter(o => !o.gone && o.d > k); this.q = this.q.filter(q => q.end > k - 20); while (this.path.length > 1 && this.path[0][0] < k) this.path.shift(); }
}
