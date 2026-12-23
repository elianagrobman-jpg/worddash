// Which word is asked, how, and with which three pictures.
import { ITEMS, TOPICS } from './content.js';
import { S, box, weight, known } from './save.js';
const R = Math.random; export const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = R() * (i + 1) | 0;[a[i], a[j]] = [a[j], a[i]]; } return a; };
/** type: q = simple request, b = funny sentence, r = read the word. */
export function question(it, { fun = 0, help = 0, pool } = {}) {
  const T = TOPICS[it.topic].w, near = (pool || T).filter(x => x !== it && x.topic === it.topic), no = shuffle(near).slice(0, 2); for (const x of shuffle(T)) { if (no.length >= 2) break; if (x !== it && !no.includes(x)) no.push(x); }
  const o = shuffle([it, ...no]), b = box(it.id), type = S.set.read && b >= 2 && R() < .5 ? 'r' : R() < fun ? 'b' : 'q';
  return { it, id: it.id, type, o, ok: o.indexOf(it), help: help || b < 1 ? 1 : 0, time: type === 'b' ? 6.4 : 5.2 };
}
/** steps of a stage: {m: item} shows a new word, {q: item} asks it */
export function plan(st) {
  if (st.kind === 'new') { const w = st.w, l = [], n = w.length; w.forEach((x, i) => { l.push({ m: x, q: x }); if (i > 0) l.push({ q: w[R() < .5 ? i - 1 : R() * i | 0] }); }); shuffle(w).slice(0, Math.max(0, 8 - (n * 2 - 1))).forEach(x => l.push({ q: x, fun: .5 })); return l.filter((x, i) => !i || x.q !== l[i - 1].q); }
  const by = l => shuffle(l).sort((a, b) => weight(b.id) - weight(a.id)); if (st.boss) { const [a, b] = [0, 1].map(k => by(st.w.filter(x => x.topic % 2 === k)).slice(0, 4)); return shuffle([...a, ...b]).map(x => ({ q: x, fun: .7 })); }
  return shuffle(by(st.w).slice(0, 8)).map(x => ({ q: x, fun: .45 }));
}
export function endlessNext(recent) { const l = known().filter(x => !recent.includes(x.id)); let s = 0; const w = l.map(x => s += weight(x.id)), r = R() * s; return { q: l[w.findIndex(x => x >= r)] || l[0] || ITEMS.red, fun: .4 }; }
/** a short word to collect letter by letter */
export function secret(st) { const l = (st ? st.w : known()).filter(x => /^[a-z]{3,6}$/.test(x.en)); return l.length ? l[R() * l.length | 0] : ITEMS.red; }
