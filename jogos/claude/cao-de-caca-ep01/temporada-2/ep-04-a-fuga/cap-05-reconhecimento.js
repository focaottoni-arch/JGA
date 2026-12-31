function* reconhecimento17() {
  palcoFuga17('galeria-fuga', 180, 231);
  HEROI = 'l16';
  J(146, 240, 2);
  ator('guardaFuga17', 372, 223, 2, { an:'reagir' });
  ator('guardaFuga17', 665, 217, 3, { an:'reagir' });
  const presos = ['jovem17', 'aluno17'].map((nome,i) => ator(nome, 650 - i*87, 316 + i*23, 3));
  const luz = cena.extra;
  cena.extra = (g, ox, dt) => {
    luz(g, ox);
    for (const [i,a] of presos.entries()) {
      a.x -= dt * (98 + i*14);
      a.an = 'passo' + Math.floor(a.t * 11) % 8;
    }
  };
  yield abre(.4);
  yield chega(806, 238, 'SEGUIR', { x:806, y:205 }, 40);
  yield some2(.4);
}
