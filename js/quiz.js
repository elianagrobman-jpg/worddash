// Turns content items into questions with three answers per gate.
import { ITEMS, STAGES, WORLDS } from './content.js';
import { box, weight, known } from './save.js';
const R = Math.random, pick = a => a[R() * a.length | 0]; export const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = R() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const cap = s => s[0].toUpperCase() + s.slice(1), low = s => /^(I|I'm|I'll|I've|I'd)\b/.test(s) ? s : s;
function others(it, key, n = 2) { const W = STAGES[it.st], near = W.w.filter(x => x !== it), far = WORLDS[W.world].stages.flatMap(s => s.w).filter(x => x.st !== it.st), out = []; const parts = s => s.split(/[,/]\s*/); for (const x of [...shuffle(near), ...shuffle(far)]) { if (out.length === n) break; if (x.en === it.en || x[key] === it[key] || parts(x.he).some(p => parts(it.he).includes(p)) || out.includes(x[key])) continue; out.push(x[key]); } return out; }
const lanes = (ok, no) => { const o = shuffle([{ t: ok, ok: 1 }, ...no.map(t => ({ t, ok: 0 }))]); return { t: o.map(x => x.t), ok: o.findIndex(x => x.ok) }; };
/** gap in a sentence, as [before, after] */
const gap = s => { const m = s.match(/^(.*?)\*(.+?)\*(.*)$/); return [m[1], m[3], m[2]]; };
// words whose recording is easy to mistake for another word when heard alone: never a listening question
const NOEAR = new Set('c3w6 c5w1 j3w1 j3w2 j3w4 s3w7 h1w2 h3w6 h3w7 h4w0 j4w0'.split(' '));
export function question(it, force) {
  const q = { it, id: it.id, sets: [] };
  if (it.k === 'w') { const b = box(it.id), types = b < 1 ? ['en', 'he', 'he'] : b < 3 ? ['he', 'ear', 'gap'] : ['gap', 'gap', 'ear', 'he']; let t = force || pick(types); if (t === 'ear' && NOEAR.has(it.id)) t = 'he'; q.type = t;
    if (t === 'en') { q.ask = 'מה המשמעות?'; q.big = cap(it.en); q.ltr = 1; q.say = 'w_' + it.id; q.sets.push(lanes(it.he, others(it, 'he'))); }
    else if (t === 'he') { q.ask = 'איך אומרים באנגלית?'; q.big = it.he; q.sets.push(lanes(it.en, others(it, 'en'))); }
    else if (t === 'ear') { q.ask = 'מה שמעתם?'; q.ear = 1; q.big = ''; q.say = 'w_' + it.id; q.sets.push(R() < .5 ? lanes(it.he, others(it, 'he')) : lanes(it.en, others(it, 'en'))); }
    else { const g = gap(it.s); q.ask = 'השלימו את המשפט'; q.gap = [g[0], g[1]]; q.fill = g[2]; q.sub = it.sh; q.ltr = 1; q.sets.push(lanes(g[2].toLowerCase() === it.en.toLowerCase() ? it.en : g[2], others(it, 'en'))); }
    q.right = it.en + ' = ' + it.he; q.after = t === 'gap' ? 's_' + it.id : 'w_' + it.id; q.word = 1; }
  else if (it.k === 'g') { const g = gap(it.s); q.type = 'g'; q.ask = 'מה נכון?'; q.gap = [g[0], g[1]]; q.fill = g[2]; q.ltr = 1; q.sets.push(lanes(it.ok, it.no)); q.tip = it.tip; q.right = it.full; q.after = 's_' + it.id; }
  else { q.type = 'b'; q.ask = 'בונים משפט'; q.big = it.he; const pool = shuffle(STAGES[it.st].b.filter(x => x !== it).flatMap(x => x.c).concat(WORLDS[STAGES[it.st].world].stages.flatMap(s => s.b).filter(x => x !== it).flatMap(x => x.c)));
    it.c.forEach((c, i) => { const later = it.c.slice(i + 1).filter(x => x !== c), no = []; if (later.length) no.push(later[later.length > 1 && i ? 1 : 0]); if (later.length > 1) no.push(later.find(x => !no.includes(x))); for (const p of pool) { if (no.length >= 2) break; if (p !== c && !no.includes(p) && !it.c.includes(p) && p[0] === p[0].toLowerCase()) no.push(p); } q.sets.push(lanes(c, no.slice(0, 2))); }); q.right = it.full; q.after = 's_' + it.id; }
  const words = (q.gap ? q.gap.join(' ') : q.big).split(' ').length + q.sets[0].t.join(' ').length / 9; q.time = 3.9 + Math.min(4.5, words * .33) + (q.ear ? .8 : 0); return q;
}
/** the order of items in a stage: words first, then grammar, sentences near the end */
export function plan(st) {
  if (st.boss) { const all = WORLDS[st.world].stages.flatMap(s => [...s.w, ...s.g, ...s.b]), w = k => shuffle(all.filter(x => x.k === k)).sort((a, b) => weight(b.id) + R() - weight(a.id) - R()); const a = [...w('w').slice(0, 5), ...w('g').slice(0, 3)], b = w('b').slice(0, 2); return [...shuffle(a), ...b]; }
  const by = l => shuffle(l).sort((a, b) => weight(b.id) - weight(a.id)), w = by(st.w).slice(0, 5), g = by(st.g).slice(0, 3), b = by(st.b).slice(0, 2); return [w[0], w[1], g[0], w[2], w[3], b[0], g[1], w[4], g[2], b[1]].filter(Boolean);
}
export function endlessNext(recent) { let l = known(); if (l.length < 12) l = [...STAGES[0].w, ...STAGES[0].g, ...STAGES[0].b]; l = l.filter(x => !recent.includes(x.id)); let sum = 0; const w = l.map(x => sum += weight(x.id) * (x.k === 'b' ? .6 : 1)); const r = R() * sum; return l[w.findIndex(x => x >= r)] || l[0]; }
export function secret(st) { const l = (st ? st.w : known().filter(x => x.k === 'w')).concat(st && st.boss ? WORLDS[st.world].stages.flatMap(s => s.w) : []).filter(x => /^[a-z]{4,8}$/.test(x.en)); return l.length ? pick(l) : STAGES[0].w[0]; }
/** a single multiple choice question for the second chance */
export function chance(it) { if (it.k === 'b') { const q = question(it); q.sets = [q.sets[0]]; q.ask = 'איך מתחיל המשפט?'; return q; } return question(it, it.k === 'w' ? pick(['he', 'gap']) : null); }
