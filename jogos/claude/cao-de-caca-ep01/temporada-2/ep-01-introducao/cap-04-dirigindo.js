// Temporada 2 · EP 01 · Capítulo 4: Dirigindo
function* dirigindo14() {
  cenario(null); ROT.semPular = 1; Som.clima(.6); Som.musica(null); som('carro'); const p = novaDirecao14(); cena.tela = cabine14(novaDirecao14()); yield abre(.8); yield 3.4; yield some2(.35);
  let antes = 0, sai = 0; Som.musica('caca'); MODO = 'direcao14'; cena.tela = dt => rua14(p, PAUSA ? 0 : dt); cena.frente = () => hud14(p, () => { sai = 1; }); preto = 1; pretoV = -2;
  yield jogando(dt => { const l = Math.sign(C.dx); if (l && l !== antes) faixa14(p, l); antes = l; const r = passoDirecao14(p, dt); if (r === 'bate') som('pancada', .9); else if (r) som('corte', .4); if (p.sai > 2.6 && pretoV <= 0) pretoV = .7; return sai || p.acabou; });
  S.rec14 = Math.max(S.rec14 || 0, Math.floor(p.pontos)); salva(); cena.frente = null; if (sai) { paraMenu(); return; } MODO = 'cut'; preto = 1; pretoV = 0; cena.tela = null; ROT.semPular = 0; yield .6;
}
