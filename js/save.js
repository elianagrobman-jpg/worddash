// Progress: kept in the browser, and in the artifact's private store when there is one.
import { ITEMS, STAGES } from './content.js';
const KEY = 'worddash1', fresh = () => ({ v: 1, t: 0, coins: 0, hero: 'noa', heroes: ['noa', 'leo'], boards: 3, skin: 'board', skins: ['board'], stars: {}, srs: {}, best: 0, runs: 0, right: 0, tut: 0, days: [], day: null, set: { music: .7, sfx: 1, voice: 1, q: 'auto', time: 1, lefty: 0 } });
export let S = fresh(); let cloud = null, tm = 0; const subs = [];
const okay = o => o && typeof o === 'object' && o.v === 1 && Array.isArray(o.heroes) && o.stars && o.srs;
const use = o => { const f = fresh(); S = { ...f, ...o, set: { ...f.set, ...o.set } }; subs.forEach(x => x()); };
export const onSwap = f => subs.push(f);
export function load() { try { const o = JSON.parse(localStorage.getItem(KEY)); if (okay(o)) use(o); } catch { } }
export function save(now) { S.t = Date.now(); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { } if (!cloud) return; clearTimeout(tm); tm = setTimeout(() => cloud && cloud.put(S), now ? 0 : 2500); }
/** merge two saves so that nothing earned on either device is lost */
export function merge(a, b) { const n = a.t >= b.t ? a : b, o = n === a ? b : a, r = { ...n, heroes: [...new Set([...n.heroes, ...o.heroes])], skins: [...new Set([...n.skins, ...o.skins])], coins: Math.max(a.coins, b.coins), best: Math.max(a.best, b.best), runs: Math.max(a.runs, b.runs), right: Math.max(a.right, b.right), tut: Math.max(a.tut, b.tut), days: [...new Set([...a.days, ...b.days])].sort().slice(-60), stars: { ...o.stars }, srs: { ...o.srs } }; for (const k in n.stars) r.stars[k] = Math.max(r.stars[k] || 0, n.stars[k]); for (const k in n.srs) if (!r.srs[k] || r.srs[k].t <= n.srs[k].t) r.srs[k] = n.srs[k]; return r; }
export async function attach(c) { try { const o = await c.get(); cloud = c; if (okay(o)) { use(S.t ? merge(S, o) : o); } if (S.t) save(true); } catch { cloud = null; } }
export const wipe = () => { const s = S.set; S = fresh(); S.set = s; save(true); subs.forEach(x => x()); };
// spaced repetition: box 0..5, due after 0, 1, 2, 5, 12, 30 days
const GAP = [0, 1, 2, 5, 12, 30], DAY = 864e5;
export function mark(id, ok) { const r = S.srs[id] || (S.srs[id] = { b: 0, y: 0, n: 0, t: 0 }); const now = Date.now(); if (ok) { r.y++; S.right++; if (!r.b || now - r.t > DAY * .4 || r.b < 2) r.b = Math.min(5, r.b + 1); } else { r.n++; r.b = Math.max(0, Math.min(r.b, 3) - 1); } r.t = now; goal('ans', ok ? 1 : 0); }
export const box = id => (S.srs[id] ? S.srs[id].b : -1);
export const weight = id => { const r = S.srs[id]; if (!r) return 3; const late = (Date.now() - r.t) / DAY - GAP[r.b]; return (late >= 0 ? 4 : .5) + (5 - r.b) * .5 + Math.min(3, r.n / (r.y + 1)); };
export const open = i => i === 0 || (S.stars[STAGES[i - 1].id] || 0) > 0;
export const reached = () => { let i = 0; while (i < STAGES.length - 1 && open(i + 1)) i++; return i; };
export const starSum = () => Object.values(S.stars).reduce((a, b) => a + b, 0);
/** items the player has met, for endless runs and the word book */
export const known = () => { const m = Math.max(0, reached()); return Object.values(ITEMS).filter(x => S.srs[x.id] || x.st <= m && S.stars[STAGES[x.st].id]); };
// daily goals
export const GOALS = [{ k: 'ans', n: 20, he: 'עונים נכון על 20 שאלות', c: 120 }, { k: 'coin', n: 300, he: 'אוספים 300 מטבעות', c: 80 }, { k: 'word', n: 2, he: 'משלימים שתי מילים סודיות', c: 100 }];
const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
export function daily() { const d = today(); if (!S.day || S.day.d !== d) S.day = { d, ans: 0, coin: 0, word: 0, got: [] }; return S.day; }
export function goal(k, n) { const d = daily(); d[k] += n; if (n && !S.days.includes(d.d)) S.days = [...S.days, d.d].slice(-60); for (const g of GOALS) if (!d.got.includes(g.k) && d[g.k] >= g.n) { d.got.push(g.k); S.coins += g.c; goal.hit && goal.hit(g); } }
export function streak() { let n = 0; const t = new Date(); t.setHours(12, 0, 0, 0); const has = o => S.days.includes(new Date(t - o * DAY).toLocaleDateString('sv')); let o = has(0) ? 0 : 1; while (has(o + n)) n++; return n; }
