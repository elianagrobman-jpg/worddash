// Lays out what is ahead: gentle obstacles, coins, letters, new words and picture gates.
import { question, endlessNext } from './quiz.js';
const R = Math.random, pick = a => a[R() * a.length | 0], near = s => s === 0 ? pick([-1, 1]) : R() < .8 ? 0 : s;
export class Track {
  constructor(run) { this.run = run; this.o = []; this.it = []; this.q = []; this.m = []; this.d = 34; this.safe = 0; this.segs = 0; this.lastPow = 0; this.end = 0; this.recent = []; this.letters = 0; this.path = []; }
  ob(m, k, lane, d, x) { const o = { m, k, lane, d, len: k === 'T' ? 12 : k === 'R' ? 6 : 0, ...x }; this.o.push(o); return o; }
  item(k, lane, d, y = .95, x) { const o = { k, lane, d, y, ...x }; this.it.push(o); return o; }
  coins(lane, d, n, y = .95, step = 1.6) { for (let i = 0; i < n; i++) this.item('coin', lane, d + i * step, y); }
  arc(lane, d, v) { const w = v * .62; for (let i = 0; i < 5; i++) { const t = i / 4 * 2 - 1; this.item('coin', lane, d + t * w / 2, .95 + 1.6 * (1 - t * t)); } }
  fill(to) { while (this.d < to && !this.end) this.next(); }
  next() { const r = this.run; this.action(this.segs++ ? r.secs : r.secs * .8);
    if (r.mode === 'stage' && !r.queue.length) { if (r.open > 0) return; this.end = this.d + 22; this.item('ring', 0, this.end, 2.6); return; }
    let s; if (r.mode === 'stage') s = r.queue.shift(); else { s = endlessNext(this.recent); this.recent.push(s.q.id); if (this.recent.length > 3) this.recent.shift(); }
    r.open++; if (s.m) { const d = this.d + 2.5 * r.askAt(this.d) * r.time; this.m.push({ it: s.m, a: this.d + 2, d }); this.coins(-1, d + 4, 3); this.coins(0, d + 4, 3); this.coins(1, d + 4, 3); this.d = d + 13; }
    const q = question(s.q, { fun: s.fun, help: s.help, pool: r.pool }); q.again = s.again; q.d0 = this.d + 2; q.v = r.askAt(q.d0); q.d = q.d0 + q.time * r.time * q.v; this.q.push(q); this.d = q.d + q.v * 1.6; this.safe = q.ok - 1; }
  /** a stretch of running. One lane is always free, and lane changes always have room */
  action(secs) { const r = this.run, v = r.speedAt(this.d), D = r.hard, start = this.d, end = start + v * secs, tr = Math.max(9, v * .95), can = r.can;
    let powAt = r.dist(start) - this.lastPow > 200 && this.segs > 1 ? start + (end - start) * (.15 + R() * .4) : 1e9;
    while (this.d < end) { const s = this.safe, d = this.d; let len = 11 + tr, n = R() < .3 ? s : near(s); const mid = d + 6;
      if (powAt < d) { powAt = 1e9; this.lastPow = r.dist(d); this.item(pick(['magnet', 'x2', 'boots', 'gift', 'magnet', 'gift']), s, d + 5, 1.15); }
      if (can.teach.length) { const t = can.teach.shift(); if (t === 'side') { this.ob('block', 'B', s, mid + 3, { hint: 'side' }); for (const l of [-1, 0, 1]) if (l !== s) this.coins(l, mid, 5); len += 5; } else { for (const l of [-1, 0, 1]) { this.ob(t === 'up' ? 'low' : 'high', t === 'up' ? 'L' : 'H', l, mid + 3, { hint: t }); t === 'up' ? this.arc(l, mid + 3, v) : this.coins(l, mid, 5, .55); } len += 6; } this.path.push([d + len - tr, s, s]); this.d += len; continue; }
      if (can.train && !r.boss && R() < .2 + .1 * D && this.segs > 1) { const cars = R() < .5 ? 1 : 2; len = 6 + 12 * cars + tr + 2; this.ob('ramp', 'R', s, d); for (let i = 0; i < cars; i++) this.ob(pick(r.trains), 'T', s, d + 6 + i * 12); [0, 1, 2].forEach(i => this.item('coin', s, d + 1.5 + i * 1.6, .95 + 3.1 * (1.5 + i * 1.6) / 6)); for (let i = 0; i < cars; i++) this.coins(s, d + 8 + i * 12, 5, 4.05, 1.9); for (const l of [-1, 0, 1]) if (l !== s && R() < .4 + .2 * D) this.ob(pick(r.trains), 'T', l, d + 6); }
      else { let used = 0; if (can.up && this.segs && R() < .3 + .2 * D) { const L = !can.down || R() < .6; this.ob(L ? 'low' : 'high', L ? 'L' : 'H', s, mid); used = 1; if (L) this.arc(s, mid, v); else this.coins(s, mid - 2.6, 4, .55); }
        for (const l of [-1, 0, 1]) { if (l === s) continue; const q = R(); if (q < .42 - .2 * D) { if (R() < .6) this.coins(l, d + 2, 5); } else if (can.train && !r.boss && q > .74) this.ob(pick(r.trains), 'T', l, d); else if (q > .58 || !can.up) this.ob('block', 'B', l, mid + (R() - .5) * 3); else this.ob('low', 'L', l, mid + (R() - .5) * 3); }
        if (!used) this.coins(s, d + 1.5, 6); if (n !== s) this.coins(n, d + 11 + tr * .5, 3); }
      const w = r.word; if (this.letters < 2 && d > start + v) { const i = w.got.findIndex((g, j) => !g && !w.out[j]); if (i >= 0 && R() < .6) { w.out[i] = 1; this.letters++; this.item('cube', n, d + len - 2.5, 1.2, { ch: w.t[i], li: i }); } }
      this.path.push([d + len - tr, s, n]); this.safe = n; this.d += len; }
    this.letters = 0; }
  prune(pd) { const k = pd - 20; this.o = this.o.filter(o => o.d + o.len > k); this.it = this.it.filter(o => !o.gone && o.d > k); this.q = this.q.filter(q => q.d > k); this.m = this.m.filter(m => m.d > k); while (this.path.length > 1 && this.path[0][0] < k) this.path.shift(); }
}
