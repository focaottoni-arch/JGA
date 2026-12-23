// Som: tudo sintetizado na hora. Mestre <- música / efeitos, com limitador.
const Som = (() => {
  let ac, mestre, bm, bs, ruido, mudo = false, faixa = null, passoN = 0, prox = 0, tensao = 0;
  const hz = n => 440 * 2 ** ((n - 69) / 12);
  function acordar() {
    if (!ac) {
      const A = window.AudioContext || window.webkitAudioContext; if (!A) return;
      try { ac = new A(); } catch (e) { return; }
      const l = ac.createDynamicsCompressor(); l.threshold.value = -10; l.ratio.value = 12; l.connect(ac.destination);
      mestre = ac.createGain(); mestre.connect(l); bm = ac.createGain(); bm.connect(mestre); bs = ac.createGain(); bs.connect(mestre);
      ruido = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = ruido.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      volumes(); setInterval(agenda, 40);
    }
    if (ac.state === 'suspended') ac.resume().catch(() => {});
  }
  function volumes() {
    if (!ac) return; const q = x => (x / 10) ** 2;
    mestre.gain.value = mudo || document.hidden ? 0 : .8; bm.gain.value = q(S.op.mus) * .55; bs.gain.value = q(S.op.sfx) * .9;
  }
  function nota(bus, tipo, f, t, dur, vol, f2, at = .004) {
    const o = ac.createOscillator(), a = ac.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (f2) o.frequency.exponentialRampToValueAtTime(Math.max(20, f2), t + dur);
    a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(vol, t + at); a.gain.exponentialRampToValueAtTime(.0008, t + dur);
    o.connect(a).connect(bus); o.start(t); o.stop(t + dur + .02);
  }
  function chi(bus, t, dur, vol, f = 6000, tipo = 'highpass', f2) {
    const o = ac.createBufferSource(), a = ac.createGain(), q = ac.createBiquadFilter(); o.buffer = ruido; q.type = tipo; q.frequency.setValueAtTime(f, t);
    if (f2) q.frequency.exponentialRampToValueAtTime(f2, t + dur);
    a.gain.setValueAtTime(vol, t); a.gain.exponentialRampToValueAtTime(.0008, t + dur); o.connect(q).connect(a).connect(bus); o.start(t, Math.random() * .5); o.stop(t + dur + .02);
  }
  // Efeitos: cada um recebe (t, variação de tom)
  const FX = {
    pulo: (t, k) => nota(bs, 'square', 260 * k, t, .14, .16, 560 * k),
    pulo2: (t, k) => { nota(bs, 'square', 380 * k, t, .1, .14, 700 * k); nota(bs, 'triangle', 700 * k, t + .05, .14, .2, 1200 * k); },
    pouso: (t, k) => chi(bs, t, .05, .12, 700 * k, 'lowpass'), pousoForte: (t, k) => { chi(bs, t, .09, .25, 600, 'lowpass'); nota(bs, 'sine', 120 * k, t, .1, .3, 60); },
    gancho: (t, k) => { nota(bs, 'triangle', 500 * k, t, .09, .35, 1300 * k); chi(bs, t, .05, .12, 3000); }, solta: (t, k) => nota(bs, 'triangle', 900 * k, t, .1, .22, 420 * k),
    fio: (t, k) => nota(bs, 'sawtooth', 300 * k, t, .1, .1, 800 * k), dash: (t, k) => { chi(bs, t, .18, .3, 900, 'bandpass', 3200); nota(bs, 'triangle', 200 * k, t, .16, .25, 480 * k); },
    mola: (t, k) => { nota(bs, 'sine', 180 * k, t, .3, .5, 720 * k); nota(bs, 'square', 220 * k, t + .02, .2, .08, 900); },
    farelo: (t, k) => { nota(bs, 'square', 988 * k, t, .06, .1); nota(bs, 'square', 1319 * k, t + .05, .12, .1); },
    queijinho: t => [76, 80, 83, 88, 92].forEach((n, i) => nota(bs, 'square', hz(n), t + i * .06, .22, .13)),
    pisa: (t, k) => { nota(bs, 'square', 420 * k, t, .12, .2, 110); chi(bs, t, .07, .22, 1500, 'lowpass'); }, tink: (t, k) => { nota(bs, 'triangle', 1800 * k, t, .16, .3); nota(bs, 'square', 2700 * k, t, .06, .07); },
    dano: t => { nota(bs, 'sawtooth', 420, t, .3, .25, 90); chi(bs, t, .12, .25, 1200, 'lowpass'); }, morte: t => [64, 60, 57, 52, 45].forEach((n, i) => nota(bs, 'square', hz(n), t + i * .1, .18, .16)),
    sineta: t => { nota(bs, 'sine', 1568, t, .7, .35); nota(bs, 'sine', 3140, t, .4, .12); nota(bs, 'sine', 2093, t + .12, .8, .3); },
    amigo: t => [67, 71, 74, 79, 83, 86].forEach((n, i) => { nota(bs, 'square', hz(n), t + i * .09, .3, .12); nota(bs, 'triangle', hz(n - 12), t + i * .09, .3, .2); }),
    quebra: (t, k) => { chi(bs, t, .16, .3, 2200 * k, 'bandpass', 500); }, fogo: (t, k) => chi(bs, t, .35, .13, 500 * k, 'lowpass', 1800), tiro: (t, k) => nota(bs, 'square', 600 * k, t, .12, .1, 200),
    gelo: (t, k) => { nota(bs, 'triangle', 2200 * k, t, .1, .2, 900); chi(bs, t, .1, .15, 5000); }, baque: t => { nota(bs, 'sine', 110, t, .32, .7, 34); chi(bs, t, .22, .35, 400, 'lowpass'); },
    chefe: (t, k) => { nota(bs, 'sawtooth', 300 * k, t, .3, .28, 80); nota(bs, 'square', 700, t, .12, .15, 200); chi(bs, t, .2, .35, 1500, 'lowpass'); }, apito: t => nota(bs, 'sine', 900, t, 1.1, .16, 2600, .3),
    menu: t => nota(bs, 'square', 660, t, .05, .08), ok: t => { nota(bs, 'square', 660, t, .07, .1); nota(bs, 'square', 990, t + .06, .12, .1); }, nao: t => nota(bs, 'square', 180, t, .16, .14, 120),
    voz: (t, k) => nota(bs, 'square', 420 * k, t, .035, .05), compra: t => [79, 84, 88, 91].forEach((n, i) => nota(bs, 'triangle', hz(n), t + i * .05, .25, .25)),
    vitoria: t => [[67, 0], [67, .12], [67, .24], [72, .36], [76, .6], [74, .78], [76, .9], [79, 1.05]].forEach(([n, d]) => { nota(bs, 'square', hz(n), t + d, .26, .14); nota(bs, 'triangle', hz(n - 12), t + d, .3, .28); nota(bs, 'square', hz(n - 5), t + d, .22, .06); }),
  };
  const ult = {};
  function toca(n, k) {
    if (!ac || !S.op.sfx || mudo) return; const t = ac.currentTime; if (ult[n] && t - ult[n] < .03) return; ult[n] = t;
    FX[n](t, (k || 1) * (n === 'farelo' ? 1 : rnd(.94, 1.06)));
  }
  // Música: escala + graus. Cada barra tem 8 colcheias; '-' segura, '.' cala.
  const MAIOR = [0, 2, 4, 5, 7, 9, 11], MIXO = [0, 2, 4, 6, 7, 9, 10], MENOR = [0, 2, 3, 5, 7, 8, 11], DOR = [0, 2, 3, 5, 7, 9, 10];
  const M = {
    mesa: { bpm: 104, tom: 65, esc: MAIOR, ac: '0 5 3 4 0 5 1 4', bx: 'r..5r.5.', bt: 'k..hs..h', on: 'triangle',
      mel: '4-.24-7-|6-.45---|5-.35-8-|7---6-4-|4-.24-9-|8-764-5-|3-.35-4-|2-1-0---' },
    mapa: { bpm: 112, tom: 62, esc: MIXO, ac: '0 0 6 0 0 3 6 0', bx: 'r..r..5.', bt: 'k.hks.h.', on: 'square',
      mel: '0.24.4.6|4-..2.4.|6.54.2.1|0---....|0.24.4.7|6-..5.4.|6.64.2.1|0-------' },
    m0: { bpm: 138, tom: 67, esc: MIXO, ac: '0 0 6 0 0 0 6 0 3 3 0 0 6 6 0 0', bx: 'r..r..r5', bt: 'k.hks.hk', on: 'square',
      mel: '4.45.4.2|0-2.4-..|6.65.4.5|4-----..|4.45.4.2|0-2.4-7.|6.54.2.1|0-----..|7.78.7.5|3-5.7-..|4.57.6.5|4---2---|6.66.5.4|1.2.3.5.|4.24.2.1|0-----..' },
    m1: { bpm: 122, tom: 72, esc: MAIOR, ac: '0 4 5 2 3 0 1 4', bx: 'r...5...', bt: 'k.h.h.h.', on: 'sine', sino: 1,
      mel: '4..7..9.|8..6..4.|5..7..9.|7-----..|5..3..5.|4..2..0.|3..5..8.|7.6.4-..' },
    m2: { bpm: 152, tom: 64, esc: DOR, ac: '0 0 6 6 5 5 4 4', bx: 'rrr5rr5r', bt: 'k.hhs.hk', on: 'sawtooth',
      mel: '0.0.2.4.|7-6.4-2.|1.1.3.6.|8-7.6-4.|7.7.6.5.|4-5.4-2.|1.2.3.4.|6-5-4-..' },
    m3: { bpm: 108, tom: 57, esc: MENOR, ac: '0 0 5 5 3 3 4 4', bx: 'r..r5...', bt: 'k..h..s.', on: 'triangle',
      mel: '4...7.8.|7-..4...|5...7.9.|7-----..|3...5.7.|8-7.5...|4...6.8.|7-6---..' },
    chefe: { bpm: 160, tom: 57, esc: MENOR, ac: '0 0 5 4 0 0 3 4', bx: 'rrr8rr5r', bt: 'kkh.s.hk', on: 'square',
      mel: '0.0.4.0.|5-4.2-0.|5.5.9.7.|8-6-4-..|7.7.9.7.|b-9.7-4.|3.5.7.9.|8.6.4.6.' },
  };
  M.m4 = { ...M.m0, bpm: 158, tom: 69 };
  const grau = (m, d) => m.tom + m.esc[(d % 7 + 7) % 7] + 12 * Math.floor(d / 7);
  for (const k in M) { const m = M[k]; m.acs = m.ac.split(' ').map(Number); m.ms = m.mel.split('|').join(''); }
  function musica(n) { if (faixa === n) return; faixa = n; passoN = 0; tensao = 0; if (ac) prox = ac.currentTime + .08; }
  function agenda() {
    if (!ac || !faixa || ac.state !== 'running' || document.hidden) return;
    if (prox < ac.currentTime - .3) prox = ac.currentTime + .05;
    while (prox < ac.currentTime + .16) { if (S.op.mus && !mudo) tocaPasso(M[faixa], passoN, prox); prox += 30 / M[faixa].bpm; passoN++; }
  }
  function tocaPasso(m, n, t) {
    const p = 30 / m.bpm, i = n % m.ms.length, col = n % 8, ac0 = m.acs[(n >> 3) % m.acs.length], c = m.ms[i], volta = Math.floor(n / m.ms.length);
    if (c !== '.' && c !== '-') {
      let d = 1; while (m.ms[i + d] === '-') d++;
      const f = hz(grau(m, parseInt(c, 16))); nota(bm, m.on, f, t, p * d * .95 + .05, m.on === 'square' || m.on === 'sawtooth' ? .13 : .3);
      if (m.sino) nota(bm, 'sine', f * 2, t, .5, .09); if (volta % 2) nota(bm, 'triangle', hz(grau(m, parseInt(c, 16) - 2)), t, p * d * .9, .13);
    }
    const b = m.bx[col]; if (b !== '.') nota(bm, 'triangle', hz(grau(m, ac0 + (b === '5' ? 4 : b === '8' ? 7 : 0)) - 24), t, p * .95, .5);
    if (col % 2 || tensao) nota(bm, 'square', hz(grau(m, ac0 + [0, 2, 4, 7][n % 4])), t, p * .5, tensao ? .06 : .04);
    const q = m.bt[col]; if (q === 'k') nota(bm, 'sine', 130, t, .13, .6, 42); if (q === 's') { chi(bm, t, .1, .2, 1800); nota(bm, 'triangle', 200, t, .07, .2, 120); } if (q === 'h' || tensao && col % 2) chi(bm, t, .035, .08, 8000);
  }
  document.addEventListener('visibilitychange', volumes);
  return { acordar, volumes, toca, musica, tensao: x => tensao = x, mudo() { mudo = !mudo; volumes(); }, get estaMudo() { return mudo; }, get ctx() { return ac; }, get saida() { return mestre; } };
})();
const som = (n, k) => Som.toca(n, k);
