// Sequência contínua. A natação pertence ao roteiro, sem controles.
function* chegada16() {
  cenario(null);
  Som.musica(null);
  Som.mar(.64);
  Som.brisa(.3);
  let motor = 0;
  let v = 1;
  cena.tela = () => {
    ceu16(164, 0);
    mar16(164, 0);
    fortaleza16(VW * .53, 165, VW * .36, 0);
    barco16(VW * .12, 222, 1.2, 0, 'no_barco:0');
  };
  yield abre(1.05);
  yield trecho16(5.2, (k, t) => {
    ceu16(164, t);
    mar16(164, t, VH, 58 * k);
    fortaleza16(VW * (.56 - k * .06), 165, VW * (.31 + k * .084), t);
    barco16(VW * (.10 + suave16(k) * .09), 221 - k * 7, 1.22, t, 'no_barco:' + (k > .76 ? 2 : 0), v);
  }, (t, dt) => {
    v = Math.max(.02, 1 - Math.max(0, (t - 2) / 3.15));
    if ((motor -= dt) < 0 && v > .06) {
      som('motor16', v);
      motor = .26;
    }
  });

  yield trecho16(4.4, (k, t) => {
    const y = 176;
    ceu16(151, t + 5);
    mar16(151, t + 5);
    fortaleza16(VW * .46, 153, VW * .48, t + 5);
    const x = VW * .27 - 156;
    barco16(x, y, 2.45, t + 1, null, 0);
    const passo = suave16(cl((k - .38) / .62, 0, 1));
    const po = passo === 1 ? 'pulando:0' : k > .38 ?
      quadroAcao16('l16', 'andando', t - 1.67, 9) : 'no_barco:' + Math.min(4, 2 + Math.floor(k * 6));
    sprite16(cx, 'l16', 2, po, x + 167 + passo * 145, y + 86 - passo * 5 +
      Math.round(Math.sin((t + 1) * 2.3) * 4.9), { zoom: 2.45 });
  });

  let caiuNoMar = false;
  yield trecho16(1.26, (k, t) => {
    const x = VW * .27 - 156;
    ceu16(151, t + 9.4);
    mar16(151, t + 9.4);
    fortaleza16(VW * .46, 153, VW * .48, t + 9.4);
    barco16(x, 176, 2.45, t + 5.4, null, 0);
    const salto = cl(k / .78, 0, 1);
    const px = x + 312 + 112 * salto;
    const py = 258 - 69 * Math.sin(Math.PI * salto) + 58 * salto;
    if (salto < 1) sprite16(cx, 'l16', 2, 'pulando:' + Math.min(6, Math.floor(salto * 7)),
      px, py, { zoom: 2.45 });
    if (k > .66) {
      const molha = cl((k - .66) / .34, 0, 1);
      for (let i = 0; i < 18; i++) {
        const f = i / 17 - .5;
        ret16(px + f * (24 + molha * 96),
          305 - Math.sin(Math.PI * molha) * (12 + Math.abs(Math.sin(i * 18)) * 47), 3, 2, '#a4b9bd');
      }
      espuma16(px - 44, 303, t, 92, .92);
    }
  }, t => {
    if (t >= .88 && !caiuNoMar) {
      caiuNoMar = true;
      som('mergulho16');
    }
  });

  let passada = -1;
  yield trecho16(7.6, (k, t) => {
    const perto = suave16(k);
    const nivel = 244 + Math.sin(t * 3.8) * 3;
    const px = VW * (.34 + perto * .19);
    ceu16(139, t + 11);
    mar16(139, t + 11, VH, t * 58);
    fortaleza16(VW * (.40 - perto * .29), 153 + perto * 44, VW * (.46 + perto * .65), t + 11);
    holofote16(VW * .73, 112, 270, t + 5, .35);
    espuma16(px - 116, nivel + 5, t, 100, .62);
    cx.save();
    cx.beginPath();
    cx.rect(0, 0, VW, nivel + 7);
    cx.clip();
    sprite16(cx, 'l16', 2, quadroAcao16('l16', 'nadando', t, 10),
      px, nivel + 17, { zoom: 2.4 });
    cx.restore();
    espuma16(px - 41, nivel + 1, t, 88, .81);
  }, t => {
    const i = Math.floor(t * 2.5);
    if (i !== passada) {
      passada = i;
      som('bracada16', i % 2 ? .79 : 1);
    }
  });

  let contato = false;
  const costa = (k, t) => {
    const a = cl(k * 2.8, 0, 1);
    const b = suave16(cl((k - .28) / .42, 0, 1));
    const px = VW / 2 - (1 - a) * 102;
    const y = 344 - b * 33;
    paredao16(0, t, 1.8);
    holofote16(VW * .88, 30, 306, t + 2, .61);
    cx.save();
    if (b < .96) {
      cx.beginPath();
      cx.rect(0, 0, VW, 334 + Math.sin(t * 3.7) * 2);
      cx.clip();
    }
    const pose = k < .28 ? quadroAcao16('l16', 'nadando', t, 10) :
      'saindo_da_agua:' + Math.min(8, Math.floor(b * 9));
    sprite16(cx, 'l16', a < .98 ? 2 : 1, pose, px, y, { zoom: 2.68 });
    cx.restore();
    if (b < .97) espuma16(px - 48, 324, t, 97, 1 - b * .4);
  };
  yield trecho16(5.7, costa, t => {
    if (t > 1.65 && !contato) {
      contato = true;
      som('pedraMolhada16');
    }
  });
  Som.mar(.44);
  Som.brisa(.58);
}
