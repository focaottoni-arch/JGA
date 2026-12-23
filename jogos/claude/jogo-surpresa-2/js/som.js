// Som sintetizado. Mestre <- música (com eco) / efeitos, com limitador no fim.
const Som = (() => {
  let ac, mestre, bm, bs, eco, ruido, mudo = false, modo = null, n = 0, prox = 0;
  const hz = m => 440 * 2 ** ((m - 69) / 12);
  function acordar() {
    if (!ac) {
      const A = window.AudioContext || window.webkitAudioContext; if (!A) return; try { ac = new A(); } catch (e) { return; }
      const l = ac.createDynamicsCompressor(); l.threshold.value = -10; l.ratio.value = 12; l.connect(ac.destination);
      mestre = ac.createGain(); mestre.connect(l); bm = ac.createGain(); bm.connect(mestre); bs = ac.createGain(); bs.connect(mestre);
      eco = ac.createDelay(1); eco.delayTime.value = .42; const fb = ac.createGain(), f = ac.createBiquadFilter(); fb.gain.value = .46; f.type = 'lowpass'; f.frequency.value = 1700; eco.connect(f).connect(fb).connect(eco); f.connect(mestre);
      ruido = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = ruido.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; volumes(); setInterval(agenda, 50);
    }
    if (ac.state === 'suspended') ac.resume().catch(() => {});
  }
  function volumes() { if (!ac) return; const q = x => (x / 10) ** 2; mestre.gain.value = mudo || document.hidden ? 0 : .85; bm.gain.value = q(S.op.mus) * .8; bs.gain.value = q(S.op.sfx); }
  function nota(bus, tipo, f, t, dur, vol, { f2, at = .005, e = 0, lp } = {}) {
    const o = ac.createOscillator(), a = ac.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(Math.max(20, f2), t + dur); a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(vol, t + at); a.gain.exponentialRampToValueAtTime(.0006, t + dur);
    if (lp) { const q = ac.createBiquadFilter(); q.type = 'lowpass'; q.frequency.value = lp; o.connect(q).connect(a); } else o.connect(a); a.connect(bus); if (e) { const s = ac.createGain(); s.gain.value = e * (bus === bm ? bm.gain.value : bs.gain.value); a.connect(s).connect(eco); } o.start(t); o.stop(t + dur + .03);
  }
  function chi(bus, t, dur, vol, f = 900, tipo = 'lowpass', f2) { const o = ac.createBufferSource(), a = ac.createGain(), q = ac.createBiquadFilter(); o.buffer = ruido; q.type = tipo; q.frequency.setValueAtTime(f, t); if (f2) q.frequency.exponentialRampToValueAtTime(f2, t + dur); a.gain.setValueAtTime(vol, t); a.gain.exponentialRampToValueAtTime(.0006, t + dur); o.connect(q).connect(a).connect(bus); o.start(t, Math.random() * .4); o.stop(t + dur + .03); }
  const arp = (t, l, p, tipo = 'triangle', v = .25, d = .4) => l.forEach((m, i) => nota(bs, tipo, hz(m), t + i * p, d, v, { e: .3 }));
  const FX = {
    sonar: t => { nota(bs, 'sine', 1180, t, 1.1, .32, { f2: 1120, e: .8 }); nota(bs, 'sine', 590, t, .7, .12, { e: .4 }); }, arpao: (t, k) => { chi(bs, t, .12, .3, 2400 * k, 'bandpass', 700); nota(bs, 'square', 300 * k, t, .09, .1, { f2: 120 }); }, acerta: (t, k) => { nota(bs, 'square', 260 * k, t, .12, .2, { f2: 80 }); chi(bs, t, .08, .25, 1500); },
    tink: (t, k) => nota(bs, 'triangle', 1900 * k, t, .18, .24, { e: .3 }), morre: (t, k) => { nota(bs, 'sawtooth', 340 * k, t, .3, .16, { f2: 60, lp: 1400 }); chi(bs, t, .3, .2, 700); }, dano: t => { nota(bs, 'sawtooth', 200, t, .35, .3, { f2: 50, lp: 1200 }); chi(bs, t, .3, .4, 900); },
    pega: (t, k) => { nota(bs, 'triangle', 880 * k, t, .14, .26); nota(bs, 'triangle', 1318 * k, t + .06, .26, .22, { e: .3 }); }, cheio: t => nota(bs, 'square', 160, t, .16, .12), bolha: (t, k) => [0, .06, .12].forEach((d, i) => nota(bs, 'sine', (420 + i * 160) * k, t + d, .1, .2, { f2: (700 + i * 200) * k })), nova: t => arp(t, [72, 76, 79, 84], .07), garrafa: t => arp(t, [69, 72, 76, 81, 84], .12, 'sine', .3, .8),
    impulso: (t, k) => chi(bs, t, .4, .4, 500 * k, 'bandpass', 2200), bomba: t => { nota(bs, 'sine', 100, t, .7, .8, { f2: 24 }); chi(bs, t, .7, .6, 1600, 'lowpass', 120); }, bipe: (t, k) => nota(bs, 'square', 1200 * k, t, .05, .1), alerta: t => { nota(bs, 'square', 520, t, .12, .09); nota(bs, 'square', 390, t + .14, .16, .09); }, choque: t => { for (let i = 0; i < 5; i++) chi(bs, t + i * .05, .04, .22, 4000, 'highpass'); },
    ruge: t => { nota(bs, 'sawtooth', 70, t, 1, .35, { f2: 38, at: .15, lp: 500, e: .5 }); chi(bs, t, .9, .2, 300); }, frag: t => arp(t, [60, 64, 67, 72, 76, 79, 84, 88], .11, 'sine', .28, 1.3), menu: t => nota(bs, 'triangle', 520, t, .06, .2), ok: t => { nota(bs, 'triangle', 520, t, .08, .22); nota(bs, 'triangle', 780, t + .07, .16, .22); }, nao: t => nota(bs, 'square', 140, t, .16, .12), compra: t => { arp(t, [67, 74, 79], .06); chi(bs, t, .08, .12, 5000, 'highpass'); }, moeda: (t, k) => nota(bs, 'triangle', 1400 * k, t, .1, .2), voz: (t, k) => nota(bs, 'triangle', 330 * k, t, .045, .13), implode: t => { chi(bs, t, 1.1, .6, 2400, 'lowpass', 60); nota(bs, 'sine', 180, t, 1.1, .6, { f2: 22 }); }, farol: t => { arp(t, [48, 55, 60, 64, 67, 72, 76, 79, 84], .22, 'sine', .24, 3); },
  };
  const ult = {};
  function toca(q, k = 1) { if (!ac || !S.op.sfx || mudo) return; const t = ac.currentTime; if (ult[q] && t - ult[q] < .035) return; ult[q] = t; FX[q](t, k * rnd(.96, 1.04)); }
  // Ambiente por zona: acorde longo + notas soltas com eco. Guardião: pulso.
  const AMB = { z0: { r: 53, ac: [[0, 7, 16], [5, 12, 21], [-3, 9, 16], [2, 9, 17]], es: [0, 2, 4, 7, 9], p: .4, o: 24 }, z1: { r: 50, ac: [[0, 7, 14], [-2, 5, 14], [3, 10, 17], [-4, 8, 15]], es: [0, 2, 3, 7, 10], p: .34, o: 24 }, z2: { r: 47, ac: [[0, 7, 15], [-4, 8, 15], [1, 8, 13], [0, 7, 12]], es: [0, 1, 3, 7, 8], p: .28, o: 24 }, z3: { r: 45, ac: [[0, 7, 14], [-2, 7, 13], [-5, 4, 14], [0, 8, 14]], es: [0, 2, 6, 7, 11], p: .24, o: 36 }, z4: { r: 41, ac: [[0, 6, 13], [-1, 6, 12], [1, 7, 13], [0, 7, 11]], es: [0, 1, 6, 7, 11], p: .16, o: 24 } };
  const MEL = { base: { bpm: 88, r: 57, ac: [0, 0, 5, 5, 3, 3, 7, 7], m: '4.6.8.|7..4..|5.7.9.|8..5..|2.4.7.|6..4..|3.5.6.|4.....' }, tit: { bpm: 66, r: 53, ac: [0, 0, 8, 8, 5, 5, 7, 7], m: '4..5..|7.....|4..2..|0.....|3..5..|7..9..|8..6..|4.....' }, fim: { bpm: 84, r: 60, ac: [0, 0, 9, 9, 5, 5, 7, 7], m: '4.5.7.|9..7..|5.4.2.|0..2..|3.4.5.|7..9..|8.7.6.|7.....', maior: 1 } };
  const MEN = [0, 2, 3, 5, 7, 8, 10], MAI = [0, 2, 4, 5, 7, 9, 11];
  function agenda() { if (!ac || !modo || ac.state !== 'running' || document.hidden) return; if (prox < ac.currentTime - .4) prox = ac.currentTime + .05; while (prox < ac.currentTime + .2) { prox += passo(n++, prox); } }
  function passo(i, t) {
    const soa = S.op.mus && !mudo;
    if (MEL[modo]) { const m = MEL[modo], p = 60 / m.bpm, e = m.maior ? MAI : MEN, ms = m.m.split('|').join(''), c = ms[i % ms.length], b = m.ac[Math.floor(i / 6) % 8], gr = d => m.r + e[d % 7] + 12 * Math.floor(d / 7); if (soa) { if (c !== '.') nota(bm, 'triangle', hz(gr(+c) + 12), t, p * 2.4, .2, { e: .5 }); if (i % 3 === 0) nota(bm, 'sine', hz(m.r + b - (i % 6 ? 0 : 12)), t, p * 2.6, .3, { at: .02 }); else nota(bm, 'triangle', hz(m.r + b + (i % 3 === 1 ? 7 : 12)), t, p * 1.2, .07, { e: .2 }); } return p * .5; }
    if (modo === 'chefe') { const p = .19, k = i % 16, r = [33, 33, 36, 32][(i >> 4) & 3]; if (soa) { if ([0, 3, 6, 8, 11, 14].includes(k)) nota(bm, 'sawtooth', hz(r), t, .2, .34, { lp: 420 }); if (k % 8 === 0) nota(bm, 'sine', 90, t, .2, .7, { f2: 34 }); if (k === 4 || k === 12) chi(bm, t, .12, .2, 1200); if (i % 2) chi(bm, t, .03, .07, 6000, 'highpass'); const s = [0, 3, 7, 10, 12, 10, 7, 3][k >> 1]; if ((i >> 5) & 1 && k % 2 === 0) nota(bm, 'square', hz(r + 24 + s), t, .16, .05, { e: .3 }); if (k === 0) nota(bm, 'triangle', hz(r + 27), t, 2.6, .12, { at: .3 }); } return p; }
    const a = AMB[modo], p = .5; if (soa) { if (i % 16 === 0) { const c = a.ac[(i >> 4) % 4]; c.forEach((x, k) => { for (const d of [-.06, .06]) nota(bm, 'triangle', hz(a.r + x + d), t, 9.5, k ? .055 : .11, { at: 3, lp: 900 }); }); } if (Math.random() < a.p) nota(bm, 'sine', hz(a.r + a.o + a.es[Math.random() * 5 | 0]), t + rnd(.1), 1.6, .13, { e: .8 }); if (Math.random() < .03) nota(bm, 'sine', hz(a.r + 12), t, 2.8, .1, { f2: hz(a.r + rnd(8, 17)), at: .8, e: .8 }); } return p;
  }
  document.addEventListener('visibilitychange', volumes);
  return { acordar, volumes, toca, musica(m) { if (modo === m) return; modo = m; n = 0; if (ac) prox = ac.currentTime + .1; }, mudo() { mudo = !mudo; volumes(); }, get estaMudo() { return mudo; } };
})();
const som = (n, k) => Som.toca(n, k);
