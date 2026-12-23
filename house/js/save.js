// Progress is kept only in this browser.
import { WORLDS, ALBUM, WORD } from './content.js';
const K = 'monster-house-v1', DEF = () => ({ v: 1, mon: null, coins: 0, own: [], wear: {}, st: {}, w: {}, g: {}, met: ['ziggy'], set: { open: false, rate: 1, text: 1, adv: false, en: true, music: .55, sfx: 1, voice: 1, q: 'auto' } });
export const S = DEF(); try { const o = JSON.parse(localStorage.getItem(K)); if (o && o.v === 1) { Object.assign(S, o); S.set = { ...DEF().set, ...o.set }; } } catch { }
export const save = () => { try { localStorage.setItem(K, JSON.stringify(S)); } catch { } };
export const reset = () => { const set = S.set; for (const k in S) delete S[k]; Object.assign(S, DEF(), { set }); save(); };
export const starsOf = (w, i) => S.st[WORLDS[w].id + ':' + i] || 0, stars = () => Object.values(S.st).reduce((a, b) => a + b, 0), worldStars = w => WORLDS[w].stages.reduce((a, _, i) => a + starsOf(w, i), 0);
export const finished = w => WORLDS[w].stages.every((_, i) => starsOf(w, i) > 0), idx = id => WORLDS.findIndex(w => w.id === id);
export const worldOpen = w => S.set.open || !WORLDS[w].after || finished(idx(WORLDS[w].after)), stageOpen = (w, i) => S.set.open || (worldOpen(w) && (!i || starsOf(w, i - 1) > 0));
export const nextStage = w => { const i = WORLDS[w].stages.findIndex((_, i) => !starsOf(w, i)); return i < 0 ? 0 : i; };
export const awake = a => stars() >= a.need, mark = (id, ok) => { const w = S.w[id] || (S.w[id] = { ok: 0, miss: 0 }); w[ok ? 'ok' : 'miss']++; };
export const review = () => Object.entries(S.w).filter(([id, w]) => WORD[id] && w.miss >= 1 && w.ok < w.miss * 3).sort((a, b) => (b[1].miss / (b[1].ok + 1)) - (a[1].miss / (a[1].ok + 1))).slice(0, 12).map(x => WORD[x[0]]);
export const newFriends = () => ALBUM.filter(a => awake(a) && !S.met.includes(a.id));
