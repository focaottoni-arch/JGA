// Temporada 2 · EP 01 · Capítulo 1: A parede
function* parede14() {
  Som.musica(null); Som.clima(.35); quarto14(); const a = ator('l14casa', 346, 196, 1, { an: 'olha', sem: 1 });
  corta(350, 170, .7); yield junto(abre(1.2), move(4.4, k => corta(entre(350, 346, k), entre(170, 112, k), entre(.7, 1.3, k)))); Som.musica('segredo10'); yield .5;
  cena.tela = detalhe14([70, 60, 210], [190, 66, 190], 2.6); yield 2.5; cena.tela = detalhe14([60, 134, 190], [180, 128, 170], 2.3); som('metal', .3); yield 2.2;
  cena.tela = detalhe14([330, 60, 250], [440, 62, 200], 3); yield 2.9; cena.tela = detalhe14([392, 50, 130], [392, 47, 96], 1.8); yield 1.7;
  const r = pessoa('l14casa', { v: .5, vira: .5, olho: 'frente', sobr: 'calma' }); cena.tela = plano('fundosala14', [[r, .52, 2.5, 2.9, 116]], { quente: true, dur: 4.6, fq: .8, luz: .2 }); yield 1.7; r.olho = 'lado'; yield 1; r.olho = 'firme'; r.sobr = 'franze'; yield 1.8;
  cena.tela = null; TJ = null; a.an = 'pensa'; corta(346, 128, 1.1); yield move(2.4, k => corta(346, entre(128, 138, k), entre(1.1, .85, k))); yield some2(.6); TJ = null;
}
