// Sound: clips from packed mp3 files, looping music, and quieter music under speech.
import { CLIPS as C0, MUSIC as M0 } from '../../js/clips.js';
import { CLIPS as C1, MUSIC as M1 } from './clips.js';
const here = n => new URL(`../audio/${n}.mp3`, import.meta.url).href, there = n => new URL(`../../audio/${n}.mp3`, import.meta.url).href;
const CLIPS = { ...C1, sys: C0.sys }, MUSIC = { ...M0, ...M1 }, url = p => p === 'sys' ? there(p) : here(p), murl = n => M1[n] ? here('mus_' + n) : there('mus_' + n);
let ac, out, musG, sfxG, vocG, cur, want, voice, turn = 0, inited = false; const raw = {}, buf = new Map(), set = { music: .6, sfx: 1, voice: 1 };
const where = {}; for (const p of ['sys', ...Object.keys(C1)]) for (const id in CLIPS[p].c) where[id] = p;
export const hasClip = id => !!where[id];
export function init() { if (inited) { if (ac.state !== 'running') ac.resume().catch(() => { }); return; } const X = window.AudioContext || window.webkitAudioContext; if (!X) return; inited = true; try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { } ac = new X({ latencyHint: 'interactive' });
  out = ac.createDynamicsCompressor(); out.threshold.value = -10; out.ratio.value = 5; out.connect(ac.destination); const g = () => { const n = ac.createGain(); n.connect(out); return n; }; musG = g(); sfxG = g(); vocG = g(); levels(set); ac.resume().catch(() => { }); if (want) music(want); }
export function levels(s) { Object.assign(set, s); if (!ac) return; musG.gain.value = set.music * .42; sfxG.gain.value = set.sfx * .7; vocG.gain.value = set.voice * 1.5; }
export const loadVoices = p => raw[p] || (raw[p] = fetch(url(p)).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).catch(() => { delete raw[p]; return null; }));
async function get(id) { const p = where[id]; if (!p || !ac) return null; let b = buf.get(id); if (!b) { b = loadVoices(p).then(a => { if (!a) return null; const [o, n] = CLIPS[p].c[id]; return ac.decodeAudioData(a.slice(o, o + n)); }).catch(() => null); buf.set(id, b); b.then(x => { x || buf.delete(id); }); } return b; }
export const warm = ids => ac && ids.forEach(get);
export async function sfx(id, vol = 1, rate = 1) { if (!ac || !set.sfx) return; const b = await get(id); if (!b) return; const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.playbackRate.value = rate; g.gain.value = vol; s.connect(g).connect(sfxG); s.start(); }
/** speaks clips one after another; a later call replaces an earlier one. wait: let the current one finish first */
export async function say(ids, wait) { if (!ac || !set.voice) return; ids = [].concat(ids).filter(i => where[i]); if (!ids.length) return; const me = ++turn; if (wait && voice) await voice.done; else if (voice) try { voice.s.stop(); } catch { } if (me !== turn) return;
  for (const id of ids) { const b = await get(id); if (!b || me !== turn) break; const s = ac.createBufferSource(); s.buffer = b; s.connect(vocG); const t = ac.currentTime; musG.gain.cancelScheduledValues(t); musG.gain.setTargetAtTime(set.music * .12, t, .06); const v = voice = { s }; v.done = new Promise(r => { s.onended = r; setTimeout(r, b.duration * 1000 + 300); }); s.start(); await v.done; if (me !== turn) break; }
  if (me === turn) { voice = null; musG.gain.setTargetAtTime(set.music * .42, ac.currentTime, .35); } }
export const hush = () => { turn++; if (voice) try { voice.s.stop(); } catch { } voice = null; if (ac) musG.gain.setTargetAtTime(set.music * .42, ac.currentTime, .3); };
export async function music(n) { want = n; if (!ac) return; if (cur && cur.n === n) return; let b = null; if (n) try { b = await ac.decodeAudioData(await (await fetch(murl(n))).arrayBuffer()); } catch { } if (want !== n) return; if (cur) { const c = cur; cur = null; c.g.gain.setTargetAtTime(0, ac.currentTime, .15); setTimeout(() => { try { c.s.stop(); } catch { } }, 900); } if (!b) return;
  const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopStart = .2; s.loopEnd = .2 + MUSIC[n]; g.gain.setValueAtTime(0, ac.currentTime); g.gain.linearRampToValueAtTime(1, ac.currentTime + .5); s.connect(g).connect(musG); s.start(0, .2); cur = { n, s, g }; }
export const pauseAll = p => { if (ac) (p ? ac.suspend() : ac.resume()).catch(() => { }); };
