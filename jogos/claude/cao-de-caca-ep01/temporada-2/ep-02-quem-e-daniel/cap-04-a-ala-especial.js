// Temporada 2 · EP 02 · Capítulo 4: A ala especial
// ==== 3 · a ala especial ====
function* alaEspecial15() {
  HEROI = 'bcc'; prisao15(530, 540, 1.3, ['pA']); Som.musica('ilha9'); preto = 1; J9(530, 540, 2); I9.baixo = 1; gu15({ k: 'pg1', x: 770, y: 476, d: 1, poses: ['id', 'olh'], r: 80, papo: ['Câmera três travou outra vez.', 0, 0, 0] }); gu15({ k: 'pg3', x: 860, y: 600, lan: 1, v: 42, rota: [[860, 604, 1.2, 'lp', 1], [600, 600, 1.4, 'lp', 1], [600, 470, .8, 'lp', 2]] });
  gu15({ k: 'pg2', x: 100, y: 240, lan: 1, v: 44, rota: [[100, 240, 1.2, 'lp', 2], [560, 250, 1.4, 'lp', 1], [330, 200, .4, 'lp', 3]] }); gu15({ k: 'pg1', x: 276, y: 170, d: 1, poses: ['fa', 'cr'], r: 80, papo: ['Quietinho hoje, hein, A3?', 0, 0] }); const K = gu15({ k: 'pg4', x: 706, y: 236, d: 3, poses: ['cr', 'olh'], r: 112, papo: ['Só passa quem o seu Vance deixar.', 0, 0, 0] });
  [[790, 'pg3', 'Ele recebe visita até de madrugada...'], [1100, 'pg2', 0]].forEach(([x, k, s], i) => gu15({ k, x: x + 60, y: 210 + i * 50, lan: 1, v: 40, rota: [[x + 60, 210 + i * 50, 1.2, 'lp', i ? 3 : 2], [x + 220, 240 - i * 30, 1.4, 'lp', i ? 2 : 3]], papo: s ? [s, 0, 0] : null }));
  pagina9(880, 610, '"Barulho de água debaixo da ala A, toda noite. Alguém anda mexendo no esgoto. Ninguém desceu para olhar."'); pagina9(60, 300, 'Bilhete debaixo da cela A1: "O loiro de preto não é guarda. Guarda não pede licença."'); yield abre(.5); I9.obj = '';
  yield ate9(664, 474, 40, 'Use o painel da sala de controle', { s: 'USAR' }); let e = sai9(); Object.assign(e, { x: 664, y: 470, d: 1 }); rot(e, ['pc0', 'pc1'], 6); corta(664, 440, 1.8); som('tecla9'); yield .7; yield sequencia9('PAINEL DAS GRADES', 'Repita a sequência para destravar a porta das alas', [3, 4, 5]); e.rot = null;
  e.an = 'id';
  e.d = 2;
  corta(700, 458, 1.15);
  yield .25;
  yield fala('bcc', 'Quatro luzes coloridas protegendo uma prisão inteira. O meu micro-ondas é mais seguro.'); abre15('pC'); cam(620, 400, 1.5, 2); yield .9; cena.at = cena.at.filter(a => a !== e); corta(664, 470, 1.2); J9(664, 474, 0); I9.baixo = 1;
  yield ate9(620, 300, 40, 'Suba para a Ala A'); { let i = 0; yield explora9(() => { if (!i) { i = 1; I9.obj = 'O chaveiro está com o guarda do portão'; I9.alvo = K.a; dica('Ele guarda a chave da ala especial. Espere ele virar, ou jogue uma PEDRA.', 5); } return K.st === 'fora'; }, () => { K.st = 'fora'; }); } som('algema13'); fx('num', { x: L.j.x, y: L.j.y, z: 56, d: 1.4, s: '+ CHAVE', t2: 20, c: '#ffe08c' }); abre15('gA'); yield ate9(810, 236, 40, 'Entre na ala especial'); dica('A última cela é a E5. É a única com tapete.', 4); yield ate9(1290, 216, 44, 'Chegue até a cela E5'); e = sai9();
  // o alvo
  Som.musica(null);
  I9.g.forEach(q => { q.a.al = q.st === 'fora' ? 1 : 0; });
  const v = ator('sil', 1410, 150, 1, { an: 'cr' });
  e.an = 'id';
  cam(1364, 181, 1.3, 2.5);
  yield passos(e, 1320, 196, 44);
  e.d = 2;
  yield .25;
  yield passos(v, 1404, 173, 45);
  v.d = 3;
  v.an = 'id';
  corta(1364, 186, 1.3);
  yield .35;
  yield fala('sil', 'Mandaram só um. Eu esperava pelo menos três.');
  Som.musica('tensao');
  TJ = { leg: 344 };
  const A = p15('bcc'), B = p15('sil'), F = 'fundopris15';
  yield nome6('sil', 'Preso há nove anos. Nunca saiu do comando.');
  cena.tela = duo15(F, A, B, 10); yield naTV(A, 'Cortaram a verba.', { sobr: 'ergue' }); yield naTV(B, 'Eu conheço esse uniforme. CCA. Vocês me vendiam proteção quando você ainda usava mochila.', { sobr: 'franze' }); cena.tela = ros15(F, A, 2.5, 2.7, 5, { esp: 1 }); A.olho = 'frente'; yield .9; yield naTV(A, 'Isso não estava no relatório.', { olho: 'lado' }); cena.tela = ros15(F, B, 2.4, 2.6, 7); yield naTV(B, 'Nunca está. Quanto pagam para você não perguntar, rapaz?', { olho: 'lado', sobr: 'ergue' }); cena.tela = ros15(F, A, 2.7, 3, 6, { esp: 1 }); yield naTV(A, 'Pagam mal.', { olho: 'meio' }); TJ = null; cena.tela = null; e.an = 'rg'; som('recarga'); v.an = 'wi'; yield .5;
  cena.at = cena.at.filter(a => a !== e && a !== v); J9(1320, 200, 2); arma15(); I9.onda = 1; Som.musica('chefe12'); yield combate([[['sil', 1400, 180], ['pg2', 1200, 240]], [['pg5', 1100, 200, [1200, 200]], ['pg3', 1060, 270, [1160, 260]]]], 'ALVO: VANCE'); Som.musica(null);
  paz15();
  e = sai9();
  MODO = 'cut';
  cena.at = cena.at.filter(a => a.e !== 'sil');
  for (const a of cena.at) {
    if (a.an === 'ca' && a.e.startsWith('pg') && Math.abs(a.x - e.x) < 220) {
      a.d = a.x < e.x ? 3 : 2;
      a.z = 0;
    }
  }
  Object.assign(e, { x: 1330, y: 206, d: 2, an: 'rg' });
  const w = ator('sil', 1396, 196, 3, { an: 'hu' });
  corta(1365, 201, 1.28);
  yield .18;
  w.an = 'jo';
  rot(w, ['jo', 'jo2'], 1.6);
  e.an = 'id';
  yield .5;
  yield fala('sil', 'Você luta como quem quer que isso acabe logo.'); TJ = { leg: 344 }; const C1 = p15('bcc', { olho: 'meio' }); cena.tela = ros15(F, C1, 2.8, 3.2, 6, { esp: 1 }); yield 1; yield naTV(C1, 'É porque eu quero.', { olho: 'meio' }); C1.olho = 'fecha'; yield .9; TJ = null; preto = 1; cena.tela = dt => { cx.fillStyle = '#050406'; cx.fillRect(0, 0, VW, VH); }; preto = 0; som('pancada'); yield 1.4; som('radio'); yield fala('central', 'Alvo confirmado. Saia do local, Número 12.'); yield fala('bcc', 'Já estou saindo.'); preto = 1; yield .3;
}
