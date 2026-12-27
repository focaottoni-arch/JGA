// Temporada 2 · EP 01 · Capítulo 2: O detetive
function* detetive14() {
  Som.musica(null); Som.clima(.5); sala14det(); ator('det', 322, 172, 1, { an: 'id', sem: 1 }); corta(280, 140, .8); yield junto(abre(.9), move(3.4, k => corta(entre(280, 290, k), entre(140, 146, k), entre(.8, 1, k)))); yield .2;
  const q = pessoa('det', { olho: 'meio', sobr: 'calma', vira: .5, v: .5 }); q.semBraco = 1; let t = 0, gole = 0; q.por = () => { olheira14(q); cafe14(q, t, gole); }; const tela = p => { cena.tela = dt => { t += dt; p(dt); }; };
  tela(plano('fundoesc14', [[q, .47, 2.15, 2.3, 122]], { dur: 7, luz: .2 })); yield 1.3; yield move(1.1, k => { gole = suave(k); }); q.olho = 'fecha'; som('tique', .3); yield .8; yield move(1.2, k => { gole = 1 - suave(k); }); q.olho = 'meio'; yield 1.2;
  tela(plano('fundoesc14', [[q, .5, 2.35, 2.6, 104]], { dur: 5, luz: .24 })); q.olho = 'meio'; q.sobr = 'franze'; yield 1.2; yield naTV(q, '17...', { olho: 'meio', sobr: 'franze', vol: .55 }); yield 1.2; yield some2(.6); cena.tela = null; TJ = null;
}
