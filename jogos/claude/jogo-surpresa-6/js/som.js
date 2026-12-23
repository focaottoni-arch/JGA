// Som sintetizado. Mestre <- música (com eco) / efeitos, com limitador no fim.
const Som = (() => {
  let ac, mestre, bm, bs, eco, ruido, mudo = false, modo = null, n = 0, prox = 0;
  const hz = m => 440 * 2 ** ((m - 69) / 12);
  function monta() {
      const l = ac.createDynamicsCompressor(); l.threshold.value = -10; l.ratio.value = 12; l.connect(ac.destination);
      mestre = ac.createGain(); mestre.connect(l); bm = ac.createGain(); bm.connect(mestre); bs = ac.createGain(); bs.connect(mestre);
      eco = ac.createDelay(1); eco.delayTime.value = .42; const fb = ac.createGain(), f = ac.createBiquadFilter(); fb.gain.value = .46; f.type = 'lowpass'; f.frequency.value = 1700; eco.connect(f).connect(fb).connect(eco); f.connect(mestre);
      ruido = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = ruido.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; volumes();
  }
  function acordar() {
    if (!ac) {
      const A = window.AudioContext || window.webkitAudioContext; if (!A) return; try { ac = new A(); } catch (e) { return; }
      monta(); setInterval(agenda, 50);
    }
    if (ac.state === 'suspended') ac.resume().catch(() => {});
  }
  function volumes() { if (!ac) return; const q = x => (x / 10) ** 2; mestre.gain.value = mudo || document.hidden ? 0 : 1.95; bm.gain.value = q(S.op.mus) * .8; bs.gain.value = q(S.op.sfx); }
  function nota(bus, tipo, f, t, dur, vol, { f2, at = .005, e = 0, lp } = {}) {
    const o = ac.createOscillator(), a = ac.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(Math.max(20, f2), t + dur); a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(vol, t + at); a.gain.exponentialRampToValueAtTime(.0006, t + dur);
    if (lp) { const q = ac.createBiquadFilter(); q.type = 'lowpass'; q.frequency.value = lp; o.connect(q).connect(a); } else o.connect(a); a.connect(bus); if (e) { const s = ac.createGain(); s.gain.value = e * (bus === bm ? bm.gain.value : bs.gain.value); a.connect(s).connect(eco); } o.start(t); o.stop(t + dur + .03);
  }
  function chi(bus, t, dur, vol, f = 900, tipo = 'lowpass', f2) { const o = ac.createBufferSource(), a = ac.createGain(), q = ac.createBiquadFilter(); o.buffer = ruido; q.type = tipo; q.frequency.setValueAtTime(f, t); if (f2) q.frequency.exponentialRampToValueAtTime(f2, t + dur); a.gain.setValueAtTime(vol, t); a.gain.exponentialRampToValueAtTime(.0006, t + dur); o.connect(q).connect(a).connect(bus); o.start(t, Math.random() * .4); o.stop(t + dur + .03); }
  const arp = (t, l, p, tipo = 'triangle', v = .25, d = .4) => l.forEach((m, i) => nota(bs, tipo, hz(m), t + i * p, d, v, { e: .3 }));
  const FX = {
    corte: (t, k) => { chi(bs, t, .1, .34, 2600 * k, 'bandpass', 900); nota(bs, 'triangle', 900 * k, t, .07, .1, { f2: 300 }); }, acerta: (t, k) => { chi(bs, t, .09, .4, 1800); nota(bs, 'square', 220 * k, t, .1, .24, { f2: 60 }); }, critico: t => { chi(bs, t, .2, .5, 3000, 'lowpass', 300); nota(bs, 'sawtooth', 300, t, .2, .26, { f2: 50 }); nota(bs, 'triangle', 1760, t, .2, .16, { e: .4 }); },
    esquiva: (t, k) => chi(bs, t, .2, .3, 800 * k, 'bandpass', 3000), instante: t => { nota(bs, 'sine', 1760, t, .9, .22, { f2: 440, e: .7 }); nota(bs, 'sine', 80, t, .5, .5, { f2: 30 }); }, dano: t => { nota(bs, 'sawtooth', 190, t, .3, .3, { f2: 50, lp: 1300 }); chi(bs, t, .2, .4, 1000); }, morre: (t, k) => { nota(bs, 'square', 420 * k, t, .22, .14, { f2: 70 }); chi(bs, t, .28, .24, 4000, 'highpass'); },
    aviso: (t, k) => nota(bs, 'square', 740 * k, t, .07, .08), tiro: (t, k) => nota(bs, 'square', 620 * k, t, .14, .1, { f2: 200 }), fogo: t => { chi(bs, t, .35, .3, 600, 'bandpass', 2400); nota(bs, 'triangle', 660, t, .3, .16, { f2: 990, e: .4 }); }, bum: t => { nota(bs, 'sine', 110, t, .6, .8, { f2: 26 }); chi(bs, t, .5, .5, 1500, 'lowpass', 140); }, escudo: t => { nota(bs, 'triangle', 2100, t, .16, .22, { e: .3 }); nota(bs, 'square', 1400, t, .06, .1); },
    especial: t => { nota(bs, 'sawtooth', 90, t, .9, .3, { f2: 700, at: .3, lp: 2600 }); arp(t + .1, [64, 68, 71, 76, 80, 83, 88], .07, 'square', .1, .5); }, cheio: t => arp(t, [76, 83], .08, 'triangle', .22), cura: t => arp(t, [72, 76, 79], .07, 'sine', .28), carta: t => arp(t, [69, 73, 76, 81], .06, 'triangle', .24), menu: t => nota(bs, 'triangle', 620, t, .05, .2), ok: t => { nota(bs, 'triangle', 660, t, .07, .22); nota(bs, 'triangle', 990, t + .06, .15, .22); }, nao: t => nota(bs, 'square', 140, t, .15, .12), voz: (t, k) => nota(bs, 'triangle', 330 * k, t, .04, .12),
    cartela: t => { chi(bs, t, .5, .5, 500, 'lowpass', 5000); arp(t + .1, [57, 64, 69, 73, 76, 81], .05, 'sawtooth', .09, 1.2); }, sino: t => { for (const [i, m] of [76, 72, 74, 67].entries()) nota(bs, 'sine', hz(m), t + i * .32, 1, .24, { e: .4 }); }, estatica: t => chi(bs, t, .5, .22, 3000, 'highpass'), golpao: t => { nota(bs, 'sine', 140, t, 1, .8, { f2: 20 }); chi(bs, t, .9, .6, 5000, 'lowpass', 100); }, pulo: (t, k) => nota(bs, 'triangle', 330 * k, t, .16, .22, { f2: 760 }), moeda: (t, k) => { nota(bs, 'square', 990 * k, t, .05, .07); nota(bs, 'square', 1480 * k, t + .04, .1, .07); }, apito: t => { for (const [d, l] of [[0, .12], [.17, .34]]) { nota(bs, 'square', 2350, t + d, l, .07); nota(bs, 'sine', 2480, t + d, l, .16); } }, lanca: (t, k) => { chi(bs, t, .18, .4, 700 * k, 'bandpass', 2800); nota(bs, 'triangle', 200 * k, t, .14, .3, { f2: 90 }); }, pega: (t, k) => { chi(bs, t, .07, .5, 1400 * k, 'lowpass'); nota(bs, 'sine', 180 * k, t, .12, .6, { f2: 90 }); }, quica: (t, k) => nota(bs, 'sine', 210 * k, t, .1, .4, { f2: 90 }), boom: (t, k) => { nota(bs, 'sine', 150, t, .32, .9, { f2: 36 }); chi(bs, t, .16, .6, 2600 * k); nota(bs, 'square', 160, t, .12, .22, { f2: 50 }); }, torcida: (t, k) => { for (let i = 0; i < 3; i++) chi(bs, t + i * .05, .9, .3, 900 * k + i * 350, 'bandpass', 1300 + i * 300); }, vaia: t => { for (const f of [150, 178, 201]) nota(bs, 'sawtooth', f, t, .7, .06, { f2: f * .7, lp: 700, at: .1 }); }, au: t => { nota(bs, 'sawtooth', 480, t, .09, .3, { f2: 260, lp: 1500 }); nota(bs, 'sawtooth', 520, t + .15, .1, .3, { f2: 240, lp: 1500 }); }, passo: t => chi(bs, t, .03, .05, 1200),
  };
  const ult = {};
  function toca(q, k = 1) { if (!ac || !S.op.sfx || mudo) return; const t = ac.currentTime; if (ult[q] && t - ult[q] < .035) return; ult[q] = t; FX[q](t, k * rnd(.96, 1.04)); }
  // Música: a "estrada real" (IV V iii vi), bateria, baixo, guitarra e melodia.
  const MUS = {
    titulo: { bpm: 132, r: 60, ac: [0, 0, 5, 5, 9, 9, 7, 7], m: '4..5..7.|7..5..4.|9..7..5.|4.5.7...|9..b..9.|7..5..4.|5..7..8.|9.......', bat: 5 }, jogo1: { bpm: 138, r: 62, ac: [0, 0, 9, 9, 5, 5, 7, 7], m: '4.45..7.|5.4..2..|4.45..9.|7.5..4..|5.57..9.|b.9..7..|8.87..5.|7.......', bat: 5 },
    jogo2: { bpm: 144, r: 57, ac: [0, 0, 8, 10, 0, 0, 5, 7], m: '7.7..5.4|..5.7...|9.9..7.5|..7.9...|7.7..5.4|..5.7.9.|b.9..8..|6.......', bat: 5, menor: 1 }, decisao: { bpm: 152, r: 55, ac: [8, 10, 0, 0, 8, 10, 3, 7], m: '9..9.b..|9.8.7...|7..7.9..|7.5.4...|9..9.b..|b.9.8.9.|7.8.9.b.|9...8...', bat: 5, menor: 1 },
    calma: { bpm: 90, r: 65, ac: [5, 7, 4, 9, 2, 7, 0, 0], m: '4..5.7..|9..7.5..|4..5.4..|2.......|5..7.9..|b..9.7..|5..4.2..|4.......', bat: 1 }, triste: { bpm: 72, r: 60, ac: [9, 5, 0, 7, 9, 5, 7, 7], m: '4...5...|7.......|5...4...|2.......|7...8...|9...7...|8.......|........', bat: 0 }, fim: { bpm: 140, r: 62, ac: [5, 7, 9, 9, 5, 7, 12, 12], m: '7..8..9.|b..9..8.|7..8..9.|7..5....|5..7..9.|b..9..8.|7.8.9.b.|b.......', bat: 5 } };
  const MEN = [0, 2, 3, 5, 7, 8, 10], MAI = [0, 2, 4, 5, 7, 9, 11];
  function agenda() { if (!ac || !modo || ac.state !== 'running' || document.hidden) return; if (prox < ac.currentTime - .4) prox = ac.currentTime + .05; while (prox < ac.currentTime + .2) prox += passo(n++, prox); }
  function passo(i, t) {
    const m = MUS[modo], p = 30 / m.bpm; if (!S.op.mus || mudo) return p; const e = m.menor ? MEN : MAI, k = i % 8, c = Math.floor(i / 8), b = m.ac[c % 8], vez = Math.floor(c / 8) % 4, ms = m.m.split('|')[c % 8][k], gr = d => m.r + e[d % 7] + 12 * Math.floor(d / 7), menorAc = [4, 9, 2].includes(b) !== !!m.menor && !(m.menor && [3, 8, 10, 1].includes(b)), ter = m.menor ? ([3, 8, 10, 1].includes(b) ? 4 : 3) : menorAc ? 3 : 4;
    if (ms !== '.' && (vez !== 0 || m.bat < 2 || m.bat === 5)) { const f = hz(gr(parseInt(ms, 16) - (ms === 'b' ? 1 : 0)) + (m.bat ? 0 : 0)); nota(bm, m.bat > 1 ? 'square' : 'triangle', f, t, p * 1.9, m.bat > 1 ? .085 : .2, { e: .3, lp: 3200 }); if (vez === 3) nota(bm, 'triangle', f * 2, t, p * 1.5, .06, { e: .3 }); }
    const bx = m.r - 24 + (b > 7 ? b - 12 : b); if (m.bat > 1 || k % 4 === 0) nota(bm, m.bat > 1 ? 'sawtooth' : 'triangle', hz(bx + (m.bat > 1 && k === 7 ? 12 : 0)), t, p * (m.bat > 1 ? .9 : 3), m.bat > 1 ? .2 : .26, { lp: 600 });
    if (m.bat > 1) { if (m.bat === 5 ? k === 2 || k === 5 || k === 7 : k === 0 || k === 3 || k === 6) for (const q of [0, 7, 12]) nota(bm, 'sawtooth', hz(m.r - 12 + b + q), t, p * 1.6, .045, { lp: 1900 }); } else if (k % 2 === 0) nota(bm, 'triangle', hz(m.r + b + [0, ter, 7, 12][k >> 1]), t, p * 2.4, .08, { e: .3 });
    if (m.bat === 5) { if (k === 4) nota(bm, 'sine', 96, t, .3, .62, { f2: 52 }); if (k === 0) nota(bm, 'sine', 130, t, .16, .34, { f2: 70 }); if (k === 7 && c % 2) nota(bm, 'sine', 110, t, .14, .4, { f2: 60 }); chi(bm, t, .05, [.13, .05, .06, .13, .06, .05, .13, .06][k], 2600, 'bandpass'); chi(bm, t + p / 2, .03, .035, 5200, 'highpass'); if ('x..x.x.x'[k] === 'x') nota(bm, 'triangle', c % 2 ? 1180 : 1320, t, .05, .07); if (c % 8 === 7 && k > 3) chi(bm, t, .09, .1 + k * .02, 1700, 'bandpass'); return p; }
    if (m.bat) { if (k % (m.bat > 1 ? 4 : 8) === 0 || (m.bat === 3 && k === 3)) nota(bm, 'sine', 130, t, .16, .6, { f2: 40 }); if (k % 8 === 4 || (m.bat > 1 && k % 4 === 2)) { chi(bm, t, .13, m.bat > 1 ? .22 : .1, 2400, 'bandpass'); } chi(bm, t, .03, m.bat > 1 ? .07 : .035, 7000, 'highpass'); if (c % 8 === 7 && k > 4 && m.bat > 1) nota(bm, 'sine', 260 - k * 24, t, .14, .4, { f2: 80 }); } return p;
  }
  // grava uma música ou efeito fora do tempo real, só para medir
  async function gravar(m, seg, fx) { const g0 = ac; ac = new OfflineAudioContext(1, 44100 * seg, 44100); monta(); if (fx) FX[fx](.05, 1); else { modo = m; let t = .05, i = 0; while (t < seg - .5) t += passo(i++, t); } const b = await ac.startRendering(); ac = g0; return b.getChannelData(0); }
  document.addEventListener('visibilitychange', volumes);
  return { gravar, FX: Object.keys(FX), MUS: Object.keys(MUS), acordar, volumes, toca, musica(m) { if (modo === m) return; modo = m; n = 0; if (ac) prox = ac.currentTime + .1; }, mudo() { mudo = !mudo; volumes(); }, get estaMudo() { return mudo; } };
})();
const som = (n, k) => Som.toca(n, k);
