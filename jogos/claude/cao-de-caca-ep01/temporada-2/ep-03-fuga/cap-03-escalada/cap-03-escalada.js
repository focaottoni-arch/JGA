// EP 03 Temporada 2 — Cap. 03: A Escalada da Muralha
// Minigame de ritmo alternando A/B com animação detalhada de escalada

// Configuração da muralha ao entardecer/cem
cena.era = 3;
cena.iluminacao = { modo: 'entardecer', intensidade: .6, cor: '#1a120e' };

// Muralha estruturada com textura (não mais retângulos vazios)
paredemuralha15(0, 0, { w: 2000, h: 1200 });

// Âncoras e pegadores visuais (tiles originais)
for (let i = 0; i < 20; i++) {
  ancoramuralha15(100 + Math.random() * 1800, 200 + Math.random() * 800);
}

// Personagem 17 na base da muralha
const ator17 = ator('l15', 200, VH - 100, 0, {
  sem: 1, an: 'se0', v: 1
});

// Minigame de ritmo: alternar A e B no tempo certo
let ritmoAtivo = false;
let contador = 0;
const BOTAO_A = { x: 100, y: VH - 50, raio: 40, acao: 'pular' };
const BOTAO_B = { x: VW - 100, y: VH - 50, raio: 40, acao: 'agachar' };

// Toques nos botões
function toqueBotaoA() {
  if (ritmoAtivo) {
    // Perfeito no tempo certo
    criacaoEfeito('chamas15', BOTAO_A.x, BOTAO_A.y, '#ffd860');
    contador++;
  }
}

function toqueBotaoB() {
  if (ritmoAtivo) {
    // Perfeito no tempo certo
    criacaoEfeito('poeira15', BOTAO_B.x, BOTAO_B.y, '#c8a470');
    contador++;
  }
}

// Event listeners para mobile
document.addEventListener('touchstart', (e) => {
  const x = e.changedTouches[0].x;
  const y = e.changedTouches[0].y;

  const distA = hip(x, y, BOTAO_A.x, BOTAO_A.y);
  const distB = hip(x, y, BOTAO_B.x, BOTAO_B.y);

  if (distA < BOTAO_A.raio) toqueBotaoA();
  if (distB < BOTAO_B.raio) toqueBotaoB();
});

// Loop de animação de escalada
let tempoEscalada = 0;
const INTERVALO_ESCALADA = setInterval(() => {
  tempoEscalada += 0.016;

  // Animação real de braços e pernas durante escalada
  if (tempoEscalada % 1.5 < 0.75) {
    ator17.an = 'p2';  // braço direito elevado
    ator17.d = 2;
  } else {
    ator17.an = 'k1';  // perna direita elevada
    ator17.d = 3;
  }

  // Progresso vertical
  ator17.y -= 2 * 0.016;

  // Verificar se chegou no topo
  if (ator17.y < 150) {
    clearInterval(INTERVALO_ESCALADA);
    setTimeout(() => {
      cena.frente = null;
      avancarCapitulo('cap-04-infiltracao');
    }, 500);
  }
}, 16);
