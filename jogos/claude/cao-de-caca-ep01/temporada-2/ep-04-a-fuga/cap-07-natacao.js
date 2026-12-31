function* natacao17() {
  palcoFuga17('cais-fuga', 460, 220);
  cena.tela = () => {
    cx.fillStyle = '#192d40';
    cx.fillRect(0, 155, VW, 205);
    for (let i = 0; i < 38; i++) {
      const x = ((i * 79 + tempo * (10 + i % 17)) % (VW + 40)) - 20;
      cx.fillStyle = i % 3 ? '#354e60' : '#597784';
      cx.fillRect(x, 159 + (i * 39) % 188, 12 + i % 17, 1);
    }
    cx.drawImage(IMG.barco16, VW - 146, 139 + Math.sin(tempo * 2), 130, 52);
  };
  yield abre(.45);
  yield ritmoFuga17(16, 'NADA ATÉ O BARCO', (dt, progresso) => {
    const f = 1 + Math.floor(tempo * 10) % 8;
    cx.drawImage(IMG['elenco-fuga-8'], f * 84, 160, 84, 80,
      entre(40,VW - 145,progresso), 127, 84, 80);
  });
  yield some2(.4);
}
