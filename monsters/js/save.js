// Progress, kept in this browser only.
import { ITEMS, STAGES, WORLDS } from './content.js';
const KEY = 'monsterrun1', fresh = () => ({ v: 1, coins: 0, hero: 'chompa', heroes: ['chompa', 'fluffy'], hat: '', hats: [''], stars: {}, srs: {}, best: 0, runs: 0, tut: 0, set: { music: .6, sfx: 1, voice: 1, q: 'auto', time: 1, read: 0 } });
export let S = fresh();
export function load() { try { const o = JSON.parse(localStorage.getItem(KEY)); if (o && o.v === 1 && Array.isArray(o.heroes) && o.stars && o.srs) { const f = fresh(); S = { ...f, ...o, set: { ...f.set, ...o.set } }; } } catch { } }
export function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { } }
export const wipe = () => { const s = S.set; S = fresh(); S.set = s; save(); };
export function mark(id, ok) { const r = S.srs[id] || (S.srs[id] = { b: 0, y: 0, n: 0, t: 0 }); if (ok) { r.y++; r.b = Math.min(5, r.b + 1); } else { r.n++; r.b = Math.max(0, Math.min(r.b, 3) - 1); } r.t = Date.now(); }
export const box = id => S.srs[id] ? S.srs[id].b : -1;
export const weight = id => { const r = S.srs[id]; if (!r) return 3; return Math.min(4, (Date.now() - r.t) / 864e5) + (5 - r.b) * .6 + Math.min(3, r.n / (r.y + 1) * 2); };
export const open = i => i === 0 || (S.stars[STAGES[i - 1].id] || 0) > 0;
export const reached = () => { let i = 0; while (i < STAGES.length - 1 && open(i + 1)) i++; return i; };
export const starSum = () => Object.values(S.stars).reduce((a, b) => a + b, 0);
export const known = () => Object.values(ITEMS).filter(x => S.srs[x.id]);
export const beaten = w => (S.stars[WORLDS[w].stages.at(-1).id] || 0) > 0;
