// EP 03 Temporada 2 — Cap. 01: A Chegada de Barco
// Chegada do 17 à costa da prisão sob luz noturna

// Configuração do cenário noturno da costa
cenario('costa15', 0, 0, 0);
cena.era = 3;  // Era da chegada marítima (noite costeira)
cena.iluminacao = { modo: 'noite', intensidade: .45, cor: '#0a0c1a' };

// Oceanos e ondas (referência visual Eastward)
mar15(0, VW, { px: 800, sol: VW * .7, v: 3.2 });

// Farol iluminando a costa
lum15(400, 200, '#ffe066', 1.2);
lum15(800, 300, '#ffe066', 1.0);
lum15(1200, 250, '#ffe066', .8);

// Estrutura da prisão ao fundo (silhueta)
pr15(2000, 0, 0, []);  // Prisão sem portas abertas inicialmente

// Ponto de desembarque para o 17
const PONTO_DESEMBARCO = { x: 100, y: VH - 100 };

// Personagem 17 surge na praia
const ator17 = ator('l15', PONTO_DESEMBARCO.x, PONTO_DESEMBARCO.y, 0, {
  sem: 1, an: 'se0', v: 1
});

// Transição de chegada
setTimeout(() => {
  fala15('l15', 'Chegamos à costa. Sigamos em silêncio.');
}, 1000);

// Aguarde o jogador tocar para continuar
esperarToque(() => {
  cena.frente = null;
  avancarCapitulo('cap-02-natacao');
});
