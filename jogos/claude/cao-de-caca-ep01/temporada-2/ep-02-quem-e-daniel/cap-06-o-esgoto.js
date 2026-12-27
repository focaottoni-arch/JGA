// Temporada 2 · EP 02 · Capítulo 6: O esgoto
function* oEsgoto15() {
  HEROI = 'bcc';
  A15 = null;
  cenario('cela15', 205, 210, 1.05);
  cena.era = 2;
  comeca9({
    breu: .22, tom: '12,14,25', mus: 'bunker',
    luzes: [[127, 86, 133, .68, '131,168,228'], [399, 163, 132, .52, '225,219,173']],
  });
  const tampa = { n: 'bue15a', x: 443, y: 227, sob: -40 };
  cena.obj.push(tampa);
  const d = ator('dab', 224, 156, 0, { an: 'id' });
  const A = p15('bcc'), B = p15('dap');
  J9(82, 246, 2);
  I9.baixo = 1;
  yield abre(.65);
  yield ate9(226, 194, 30, 'Aproxime-se do Daniel', { s: 'FALAR' });
  const brayan = sai9();
  brayan.d = 1;
  corta(224, 187, 1.3);
  yield .25;
  yield fala('bcc', 'Você é o da A3?');
  d.an = 'fala';
  yield fala('dab', 'Sou. Quer sair daqui? Vem comigo.');
  d.an = 'id';
  yield passos(d, 302, 216, 100);
  d.d = 3;
  J9(brayan.x, brayan.y, brayan.d);
  cena.at = cena.at.filter(a => a !== brayan);
  I9.baixo = 1;
  yield ate9(306, 219, 25, 'Siga o Daniel até o banheiro');
  const seguido = sai9();
  yield passos(d, 393, 222, 104);
  d.d = 3;
  corta(374, 232, 1.20);
  yield fala('dab', 'A passagem é no chão do banheiro.');
  J9(seguido.x, seguido.y, 2);
  cena.at = cena.at.filter(a => a !== seguido);
  I9.baixo = 1;
  yield ate9(430, 244, 26, 'Abra a passagem do banheiro', { s: 'ABRIR' });
  const eu = sai9();
  cam(431, 237, 1.42, 2.8);
  yield passos(eu, 430, 242, 60);
  eu.d = 1;
  eu.an = 'jo';
  som('metal', .6);
  yield .4;
  tampa.n = 'bue15b';
  yield passos(d, 445, 227, 64);
  d.sem = 1;
  d.an = 'sob0';
  yield move(.46, k => { d.z = -27 * k; d.al = 1 - k; });
  yield passos(eu, 440, 228, 62);
  eu.sem = 1;
  eu.an = 'jo';
  yield move(.46, k => { eu.z = -27 * k; eu.al = 1 - k; });
  som('nado9', .72);
  yield some2(.6);
  // o primeiro aperto de mão que quase acontece
  let X = esgoto15(110, 170, 1.8); Som.musica('misterio'); const b = ator('bcc', 90, 170, 2, { an: 'jo' }), a = ator('dab', 146, 166, 3, { an: 'id' }); preto = 1; som('nado9'); yield abre(.7); yield .5; b.an = 'id'; yield fala('bcc', 'Obrigado. Quem é você?'); const F2 = 'fundoesg15'; yield nome6('dan', 'Estava no lugar errado. Ou no certo.', 1); cena.tela = duo15(F2, A, B, 10); yield naTV(A, 'Você é guarda?', { sobr: 'franze' }); yield naTV(B, 'Com esta roupa?', { sobr: 'ergue' }); yield naTV(A, 'É. Justo.'); cena.tela = ros15(F2, B, 2.3, 2.5, 7); yield naTV(B, 'Daniel. E você deve ser o motivo de a rua inteira estar cheia de viatura.', { olho: 'lado', sobr: 'ergue' }); cena.tela = ros15(F2, A, 2.4, 2.6, 6, { esp: 1 }); yield naTV(A, 'Doze. Quer dizer... pode me chamar de Brayan.', { olho: 'lado', sobr: 'calma' });
  cena.tela = duo15(F2, A, B, 10); yield naTV(A, 'Um preso fugindo que para no meio do caminho pra me ajudar? O que você está fazendo aqui?'); yield naTV(B, 'Assunto meu. Juro que é menos interessante do que parece.', { olho: 'meio' }); cena.tela = ros15(F2, A, 2.6, 2.8, 5, { esp: 1 }); yield naTV(A, 'Isso é exatamente o que alguém interessante diria.', { olho: 'lado', sobr: 'ergue' }); cena.tela = null; som('pancada', .6); treme(3, .3); a.d = 1; b.d = 1; yield fala('pg4', 'Abram essa tampa! Desçam!', 'fr'); a.an = 'apt2'; a.d = 2; yield fala('dab', 'Conversa depois. Por aqui. Pisa onde eu pisar e reza onde eu rezar.'); TJ = null; cena.at = cena.at.filter(q => q !== a && q !== b);
  // 1) o vapor
  const E = conv15(); J9(96, 170, 2); I9.mus = 'bunker'; Som.musica('bunker'); ally15(150, 160); A15.alvo = [610, 170]; A15.pose = 'apt2'; A15.olha = 3; dica('O vapor sai em turnos. Espere parar, ou passe ABAIXADO por baixo.', 5); E.fila.push(['dab', 'Os canos cospem vapor em turnos. Um por vez, sem pressa!'], ['bcc', 'Sem pressa? Tem seis homens abrindo a tampa!'], ['dab', 'Então com um pouco de pressa!']); yield ate9(590, 170, 44, 'Atravesse o corredor de vapor');
  // 2) as duas válvulas
  X.vap = 0; A15.alvo = [900, 184]; A15.pose = 'val0'; A15.olha = 1; E.fila.push(['dab', 'O portão só abre com a água baixa. São duas válvulas, uma de cada lado.'], ['bcc', 'E quem fez isso sozinho antes?'], ['dab', 'Ninguém. Por isso eu te chamei.']); yield ate9(630, 350, 44, 'Cruze a ponte até a outra válvula'); yield ate9(900, 400, 34, 'Segure a válvula', { s: 'SEGURAR' }); { const e2 = sai9(); Object.assign(e2, { e: 'bcx', x: 900, y: 398, d: 1, an: 'val0' }); e2.e = 'bcx'; const dd = A15.a; A15.preso = 1; Object.assign(dd, { x: 900, y: 184, d: 1, an: 'val0' }); X.pessoas = [e2, dd]; corta(900, 200, 1.4); cena.tela = null; yield fala('dab', 'No três! Um, dois...'); corta(900, 410, 1.4); yield fala('bcc', 'É no três ou depois do três?'); yield juntos15(X); X.seco = 1; som('splash'); som('portao'); treme(4, .6); cena.obj = cena.obj.filter(o => !(o.n === 'gr15' && o.x === 1008)); e2.an = 'riso'; dd.an = 'riso'; corta(900, 190, 1.3); yield fala('dab', 'Isso! Está vendo? Era no três!'); cena.at = cena.at.filter(q => q !== e2); J9(900, 402, 0); A15.preso = 0; A15.alvo = null; L.sol = L.sol.filter(s => !(s[0] === 670 && s[1] === 234)); cena.tela = null; }
  const E2 = conv15(); dica('A água baixou. Atravesse o canal seco.', 3); yield ate9(1060, 210, 40, 'Passe pelo portão com o Daniel');
  // 3) lado a lado
  if (A15.a.x < 1040) Object.assign(A15.a, { x: 1040, y: 236 }); { const g = { n: 'gr15', x: 1008, y: 240 }; cena.obj.push(g); const dentro = L.sol.length; repoe(); L.sol = L.sol.filter(s => !(s[0] === 670 && s[1] === 234)); som('pancada'); } I9.ponto = { x: 1200, y: 300 }; I9.onda = 1; arma15(); Som.musica('alerta9'); E2.fila.push(['pg4', 'Lá embaixo! São dois!'], ['bcc', 'Você sabe brigar?'], ['dab', 'Eu sei não apanhar. É quase igual.']); som('alarme9');
  yield combate([[['pg5', 1130, 112, [1130, 180]], ['pg1', 1470, 112, [1470, 180]], ['pg2', 1470, 112, [1500, 200]], ['pg1', 1130, 112, [1100, 200]]], [['pg4', 1130, 112, [1130, 180]], ['pg3', 1470, 112, [1470, 170]], ['pg5', 1470, 112, [1480, 210]], ['pg5', 1130, 112, [1110, 220]], ['pg2', 1470, 112, [1440, 180]]]], 'A CÂMARA'); paz15(); Som.musica('bunker'); E2.fila.push(['bcc', 'Você acabou de pedir licença antes de dar uma rasteira?'], ['dab', 'E você pediu desculpa antes do soco. Eu ouvi.']);
  A15.alvo = [1570, 226]; A15.pose = 'val1'; A15.olha = 2; yield ate9(1540, 236, 40, 'Vá com o Daniel até a passagem'); som('metal'); cena.obj = cena.obj.filter(o => !(o.n === 'gr15' && o.x === 1600)); repoe(); som('portao'); treme(3, .3); yield .5;
  // 4) a enchente
  E2.fila.length = 0; E2.fila.push(['dab', 'Está ouvindo esse barulho?'], ['bcc', 'Que barulho?']); A15.alvo = null; I9.obj = 'Siga em frente'; I9.alvo = { x: 1670, y: 224 }; { let w = 0; yield explora9(dt => { w += dt; return perto2(1670, 224, 34) && (!E2.fila.length || w > 9); }, () => { L.j.x = 1670; L.j.y = 224; }); } I9.ponto = { x: 1680, y: 224 }; E2.fila.length = 0; E2.fila.push(['dab', 'Eles abriram as comportas. CORRE!']); som('bum'); treme(7, .7); Som.musica('caca'); const VO = () => { X.onda = 1500; A15.i = 0; Object.assign(A15.a, { x: 1730, y: 240 }); A15.alvo = ROTA15[0]; }; I9.voltou = VO; VO(); A15.pose = 'apt2'; dica('CORRA! Desvie do entulho antes que a água chegue!', 4);
  { let i = 0, so = 0; yield explora9(dt => { if (!i) { i = 1; I9.obj = 'Fuja da água até a escada!'; I9.alvo = { x: 2488, y: 140 }; } const a = A15.a, al = A15.alvo; if (al && hyp(a.x - al[0], a.y - al[1]) < 12 && A15.i < ROTA15.length - 1 && L.j.x > al[0] - 190) A15.alvo = ROTA15[++A15.i]; I9.baixo = 0; X.onda += dt * [62, 71, 79][S.op.dif]; if ((so -= dt) < 0) { so = .5; som('onda', .7); treme(1.6, .3); } if (X.onda > L.j.x - 4) { X.onda = L.j.x - 4; pego9('A ÁGUA ALCANÇOU VOCÊ'); return 0; } return perto2(2488, 140, 34); }, () => { L.j.x = 2488; L.j.y = 140; }); } I9.voltou = null;
  guardaEst(); const jj = sai9(), dd = A15.a; A15 = null; Object.assign(jj, { x: 2488, y: 124, d: 1 }); jj.e = 'bcx'; dd.d = 2; corta(2440, 120, 1.6); cena.tela = null; som('metal'); X.onda = Math.max(X.onda, 2180); yield junto(fala('dab', 'Sobe, sobe, SOBE!'), { p(dt) { jj.z += 46 * dt; jj.an = Math.floor(tempo * 7) % 2 ? 'sob0' : 'sob1'; jj.al = cl(2 - jj.z / 40, 0, 1); X.onda = Math.min(2400, X.onda + 90 * dt); return jj.z > 80; }, fim() { jj.al = 0; } }); Object.assign(dd, { x: 2488, y: 124, d: 1 }); yield { p(dt) { dd.z = (dd.z || 0) + 60 * dt; dd.an = Math.floor(tempo * 8) % 2 ? 'sob0' : 'sob1'; dd.al = cl(2 - dd.z / 40, 0, 1); X.onda += 120 * dt; return dd.z > 80; }, fim() { dd.al = 0; } }; som('splash'); treme(5, .4); Som.musica(null); yield some2(.6);
}
