// Sound: narrated clips and effects from packed mp3 files, looping music, and ducking of the music under speech.
import { CLIPS, MUSIC } from './clips.js';
let ac, out, musG, sfxG, vocG, cur, want, voice, inited = false; const raw = {}, buf = new Map(), set = { music: .7, sfx: 1, voice: 1 };
const where = {}; for (const p in CLIPS) for (const id in CLIPS[p].c) where[id] = p;
export const hasClip = id => !!where[id];
export function init() { // call from a tap
  if (inited) { if (ac.state !== 'running') ac.resume().catch(() => {}); return; } const A = window.AudioContext || window.webkitAudioContext; if (!A) return; inited = true; ac = new A({ latencyHint: 'interactive' });
  out = ac.createDynamicsCompressor(); out.threshold.value = -10; out.ratio.value = 5; out.connect(ac.destination); const g = () => { const n = ac.createGain(); n.connect(out); return n; }; musG = g(); sfxG = g(); vocG = g(); levels(set);
  ac.resume().catch(() => {}); const b = ac.createBufferSource(); b.buffer = ac.createBuffer(1, 1, 24000); b.connect(out); b.start(); if (want) music(want);
}
export function levels(s) { Object.assign(set, s); if (!ac) return; musG.gain.value = set.music * .5; sfxG.gain.value = set.sfx * .8; vocG.gain.value = set.voice * 1.25; }
export const loadVoices = p => raw[p] || (raw[p] = fetch(`audio/${p}.mp3`).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).catch(() => { delete raw[p]; return null; }));
async function get(id) { const p = where[id]; if (!p || !ac) return null; let b = buf.get(id); if (!b) { b = loadVoices(p).then(a => { if (!a) return null; const [o, n] = CLIPS[p].c[id]; return ac.decodeAudioData(a.slice(o, o + n)); }).catch(() => null); buf.set(id, b); b.then(x => { x || buf.delete(id); }); if (buf.size > 240) { const k = buf.keys().next().value; k !== id && buf.delete(k); } } return b; }
export const warm = ids => ac && ids.forEach(get);
export async function sfx(id, vol = 1, rate = 1) { if (!ac || !set.sfx) return; const b = await get(id); if (!b) return; const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.playbackRate.value = rate; g.gain.value = vol; s.connect(g).connect(sfxG); s.start(); return s; }
/** speak a clip; a later call replaces the one now speaking. Resolves when it ends. */
export async function say(id, { rate = 1, wait = false } = {}) {
  if (!ac || !set.voice || !where[id]) return; const me = {}; if (wait && voice && voice.done) await voice.done; if (voice && voice.s) try { voice.s.stop(); } catch { } voice = me; const b = await get(id); if (!b || voice !== me) return;
  const s = me.s = ac.createBufferSource(); s.buffer = b; s.playbackRate.value = rate; s.connect(vocG); const t = ac.currentTime; musG.gain.cancelScheduledValues(t); musG.gain.setTargetAtTime(set.music * .16, t, .06);
  me.done = new Promise(r => { s.onended = r; setTimeout(r, b.duration / rate * 1000 + 300); }); s.start(); await me.done; if (voice === me) { voice = null; musG.gain.setTargetAtTime(set.music * .5, ac.currentTime, .35); }
}
export async function music(n, rate = 1) { want = n; if (!ac) return; if (cur && cur.n === n) { cur.s.playbackRate.setTargetAtTime(rate, ac.currentTime, .5); return; } let b = null; if (n) try { b = await ac.decodeAudioData(await (await fetch(`audio/mus_${n}.mp3`)).arrayBuffer()); } catch { } if (want !== n) return; stopMusic(); want = n; if (!b) return;
  const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopStart = .2; s.loopEnd = .2 + MUSIC[n]; s.playbackRate.value = rate; g.gain.setValueAtTime(0, ac.currentTime); g.gain.linearRampToValueAtTime(1, ac.currentTime + .5); s.connect(g).connect(musG); s.start(0, .2); cur = { n, s, g }; }
export function stopMusic() { want = null; if (cur) { const c = cur; cur = null; c.g.gain.setTargetAtTime(0, ac.currentTime, .15); setTimeout(() => { try { c.s.stop(); } catch { } }, 900); } }
export const pauseAll = p => { if (ac) (p ? ac.suspend() : ac.resume()).catch(() => {}); };
