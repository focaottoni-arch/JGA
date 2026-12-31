function* exames17() {
  palcoFuga17('enfermaria-fuga', 450, 215, 1.25);
  const medico = ator('cientistaNovo17', 486, 230, 3);
  const alunos = ['aluno17','brayan17','crianca17'].map((nome,i) => ator(nome, 320 + 38*i, 240, 2));
  for (let i = 0; i < 17; i++) {
    const x = 47 + i * 50;
    const y = 199 + i % 2 * 5;
    ator('aluno17', x, y, 1, { cor: '#28323b', k:.77 });
  }
  yield abre(.45);
  for (const [i,a] of alunos.entries()) {
    const destino = 439;
    const x0 = a.x, y0 = a.y;
    yield move(.65, (k,t) => {
      a.x = entre(x0,destino,k);
      a.y = entre(y0,232,k);
      a.an = 'passo' + Math.floor(t*12)%8;
    });
    yield ritmoFuga17(2, ['EXAME · #01-7','EXAME · #12-7','EXAME · #17-7'][i], (dt, progresso) => {
      a.an = progresso ? 'reagir' : 'id';
      medico.an = progresso ? 'examinar' : 'id';
    });
    yield move(.65, (k,t) => {
      a.d = 3;
      a.x = entre(destino,x0,k);
      a.y = entre(232,y0,k);
      a.an = 'passo' + Math.floor(t*12)%8;
    });
    a.d = 2;
    a.an = 'id';
    medico.an = 'id';
    yield .22;
  }
  yield some2(.5);
}
