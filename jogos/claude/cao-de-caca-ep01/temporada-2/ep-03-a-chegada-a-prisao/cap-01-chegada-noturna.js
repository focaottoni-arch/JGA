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
    fortaleza16(VW * .47, 172, VW * .44, 0);
    barco16(VW * .1, 226, .92, 0, 'no_barco:0');
  };
  yield abre(1.05);
  yield trecho16(5.2, (k, t) => {
    ceu16(164, t);
    mar16(164, t, VH, 58 * k);
    fortaleza16(VW * (.47 - k * .07), 172 + 2 * k, VW * (.44 + k * .13), t);
    barco16(VW * (.10 + suave16(k) * .09), 226 - k * 3, .92, t, 'no_barco:' + (k > .76 ? 2 : 0), v);
  }, (t, dt) => {
    v = Math.max(.02, 1 - Math.max(0, (t - 2) / 3.15));
    if ((motor -= dt) < 0 && v > .06) {
      som('motor16', v);
      motor = .26;
    }
  });

  // O barco fica perto da câmera e a prisão ocupa quase todo o fundo.
  const Z = 1.6, X = () => VW * .27 - 102, Y = 224;
  yield trecho16(4.4, (k, t) => {
    ceu16(151, t + 5);
    mar16(151, t + 5);
    fortaleza16(VW * .27, 178, VW * .72, t + 5);
    const x = X();
    barco16(x, Y, Z, t + 1, null, 0);
    const passo = suave16(cl((k - .38) / .62, 0, 1));
    const po = passo === 1 ? 'pulando:0' : k > .38 ?
      quadroAcao16('l16', 'andando', t - 1.67, 9) : 'no_barco:' + Math.min(4, 2 + Math.floor(k * 6));
    sprite16(cx, 'l16', 2, po, x + 109 + passo * 95, Y + 56 - passo * 3 +
      Math.round(Math.sin((t + 1) * 2.3) * 2 * Z), { zoom: Z });
  });

  let caiuNoMar = false;
  yield trecho16(1.26, (k, t) => {
    const x = X();
    ceu16(151, t + 9.4);
    mar16(151, t + 9.4);
    fortaleza16(VW * .27, 178, VW * .72, t + 9.4);
    barco16(x, Y, Z, t + 5.4, null, 0);
    const salto = cl(k / .78, 0, 1);
    const px = x + 204 + 74 * salto;
    const py = Y + 53 - 45 * Math.sin(Math.PI * salto) + 38 * salto;
    if (salto < 1) sprite16(cx, 'l16', 2, 'pulando:' + Math.min(6, Math.floor(salto * 7)),
      px, py, { zoom: Z });
    if (k > .66) {
      const molha = cl((k - .66) / .34, 0, 1);
      for (let i = 0; i < 18; i++) {
        const f = i / 17 - .5;
        ret16(px + f * (16 + molha * 63),
          Y + 84 - Math.sin(Math.PI * molha) * (8 + Math.abs(Math.sin(i * 18)) * 31), 2, 2, '#a4b9bd');
      }
      espuma16(px - 29, Y + 83, t, 60, .92);
    }
  }, t => {
    if (t >= .88 && !caiuNoMar) {
      caiuNoMar = true;
      som('mergulho16');
    }
  });

  // Plano aberto: o 17 é pequeno no mar e a muralha cresce até passar da tela.
  let passada = -1;
  yield trecho16(7.6, (k, t) => {
    const perto = suave16(k);
    const nivel = 262 + Math.sin(t * 3.8) * 2;
    const px = VW * (.3 + perto * .2), z = 1.15 - perto * .2;
    const w = VW * (.86 + perto * .62);
    ceu16(139, t + 11);
    mar16(139, t + 11, VH, t * 34);
    fortaleza16(VW / 2 - w * (.5 - .06 * (1 - perto)), 176 + perto * 30, w, t + 11);
    ret16(0, 176 + perto * 30, VW, 5, 'rgba(18,30,44,.5)');   // sombra da muralha na água
    espuma16(px - 62 * z, nivel + 3, t, 52 * z, .5);
    cx.save();
    cx.beginPath();
    cx.rect(0, 0, VW, nivel + 4 * z);
    cx.clip();
    sprite16(cx, 'l16', 2, quadroAcao16('l16', 'nadando', t, 10),
      px, nivel + 7 * z, { zoom: z });
    cx.restore();
    espuma16(px - 18 * z, nivel + 1, t, 38 * z, .8);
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
    paredao16(0, t);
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
