// Temporada 2 · EP 02 · Capítulo 5: Reforços
function* reforcos15() {
  HEROI = 'bcc'; prisao15(1330, 210, 1.3, ['pA', 'pC', 'gA'], { mus: 'alerta9', breu: .3, tom: '26,6,12' }); alerta15(); Som.musica('alerta9'); const e = ator('bcc', 1330, 206, 3, { an: 'id' }); ator('sil', 1424, 200, 3, { an: 'ca' }); ator('pg2', 1236, 262, 2, { an: 'ca' }); ator('pg5', 1120, 176, 3, { an: 'ca' }); preto = 1; yield abre(.4); som('alarme9'); yield .8; e.d = 0; yield fala('bcc', 'Eu falei "já estou saindo" há dez segundos. Dez.'); som('radio'); yield fala('central', 'Número 12, quatro viaturas a caminho da prisão.'); yield fala('bcc', 'Quatro? Eu não pedi nenhuma.'); fecha15('gA'); cam(860, 220, 1.2, 3); const g1 = [['pg2', 830, 210], ['pg1', 830, 260], ['pg3', 800, 236]].map(([k, x, y]) => ator(k, x, y, 2, { an: 'id' })); yield 1; yield fala('pg2', 'Ninguém sai da ala! Ninguém!', 'fr'); corta(1200, 220, 1.2); cena.at = cena.at.filter(a => a !== e && !g1.includes(a));
  const E = conv15(); J9(1300, 220, 3); arma15(); I9.onda = 1; yield combate([[['pg2', 900, 210], ['pg1', 900, 260], ['pg3', 840, 236]], [['pg5', 780, 220, [860, 220]], ['pg1', 780, 260, [880, 270]], ['pg3', 780, 200, [840, 190]], ['pg5', 780, 240, [900, 240]]]], 'ALA ESPECIAL'); paz15();
  E.fila.push(['bcc', 'Central, um apoiozinho cairia bem.'], ['central', 'Negativo. Oficialmente, você nunca esteve aí.'], ['bcc', 'Sempre tão carinhosos.']); abre15('pE'); I9.g = []; // A grade só fecha depois que os pés do Brayan saíram da colisão da porta.
  yield ate9(1200, 454, 36, 'Entre no refeitório');
  fecha15('pE'); I9.ponto = { x: 1230, y: 470 }; I9.onda = 1; dica('A porta da lavanderia está travada. Aguente até ela abrir!', 4); yield resiste15(30, [[940, 540, 980, 540], [1494, 540, 1440, 550], [1494, 460, 1440, 450]], 3, [[6, () => E.fila.push(['pg2', 'Cerquem as mesas! Ele não tem para onde ir!'])], [15, () => E.fila.push(['bcc', 'Vocês não têm família, não? Vão pra casa!'])], [24, () => { som('portao'); E.fila.push(['bcc', 'Vamos lá, porta. Colabora.']); }]]); L.ini.forEach(e => { if (e.hp > 0) { e.hp = 0; muda(e, 'voa'); e.vz = 90; e.z = 1; } }); som('bum', .7); treme(5, .3); yield .8; paz15();
  abre15('pL'); E.fila.push(['bcc', 'Abriu. Eu te amo, porta.']); yield ate9(1180, 760, 36, 'Pegue a porta sul até a lavanderia'); fecha15('pL'); I9.ponto = { x: 1180, y: 800 }; I9.onda = 1; E.fila.push(['central', 'Número 12, as saídas foram fechadas. Todas.'], ['bcc', 'Obrigado pela informação maravilhosa.']); I9.breu = .36;
  yield combate([[['pg4', 960, 846, [1010, 846]], ['pg5', 930, 820, [990, 800]], ['pg3', 930, 860, [970, 920]]], [['pg4', 930, 840, [1000, 850]], ['pg4', 1396, 740, [1396, 800]], ['pg5', 1420, 740, [1420, 820]], ['pg3', 930, 850, [980, 900]]], [['pg5', 930, 830, [1000, 830]], ['pg5', 1390, 740, [1380, 810]], ['pg2', 930, 860, [990, 900]], ['pg1', 1420, 740, [1430, 840]], ['pg3', 930, 840, [960, 870]]]], 'LAVANDERIA'); guardaEst();
  paz15();
  MODO = 'cut';
  Som.musica(null);
  abre15('pL');
  abre15('gR');
  E.fila.length = 0;
  E.fila.push(['bcc', 'Vou pela ala A. Deve ter outra saída.']);
  const caminho = [
    [1180, 738, 32], [1180, 682, 28], [1235, 631, 30], [1235, 540, 26],
    [970, 539, 26], [900, 534, 24], [620, 462, 31], [620, 314, 32],
  ];
  for (const [x, y, raio] of caminho) yield ate9(x, y, raio, 'Siga até a cela A3');
  yield ate9(278, 153, 28, 'Entre na cela A3', { s: 'ENTRAR' });
  const entrada = sai9();
  entrada.d = 1;
  som('porta', .65);
  cena.tela = null;
  yield junto(passos(entrada, 278, 111, 58), some2(.7));
}
