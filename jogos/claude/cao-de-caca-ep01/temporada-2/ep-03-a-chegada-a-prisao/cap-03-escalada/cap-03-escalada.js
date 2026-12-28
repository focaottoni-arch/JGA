// EP 03 Temporada 2 — Cap. 03: A Escalada da Muralha e Torres da Unidade 7
// Minigame de ritmo alternando A/B com animação detalhada de escalada

// Configuração da muralha ao entardecer/cem
cena.era = 3;
cena.iluminacao = { modo: 'entardecer', intensidade: .6, cor: '#1a120e' };

// Muralha estruturada com textura (não mais retângulos vazios)
paredemuralha15(0, 0, { w: 2000, h: 1200 });

// Âncoras e pegadores visuais (tiles originais) - torres da Unidade 7
for (let i = 0; i < 25; i++) {
  ancoramuralha15(100 + Math.random() * 1800, 200 + Math.random() * 800);
}

// Personagem 17 na base da muralha
const ator17 = ator('l15', 200, VH - 100, 0, {
  sem: 1, an: 'se0', v: 1
});

// Minigame de ritmo: alternar A e B no tempo certo
let ritmoAtivo = false;
let contador = 0;
let faseEscalada = 0;  // 0 = subindo, 1 = no topo, 2 = descendo

const BOTAO_A = { x: 100, y: VH - 50, raio: 40, acao: 'pular' };
const BOTAO_B = { x: VW - 100, y: VH - 50, raio: 40, acao: 'agachar' };
const BOTAO_X = { x: VW / 2, y: VH - 200, raio: 50, acao: 'segurar' };  // Segurar para segurar a borda

// Toques nos botões
function toqueBotaoA() {
  if (ritmoAtivo) {
    // Perfeito no tempo certo
    criacaoEfeito('chamas15', BOTAO_A.x, BOTAO_A.y, '#ffd860');
    contador++;
    if (contador >= 8) {
      faseEscalada = 1;  // Subiu para o topo
    }
  }
}

function toqueBotaoB() {
  if (ritmoAtivo) {
    // Perfeito no tempo certo
    criacaoEfeito('poeira15', BOTAO_B.x, BOTAO_B.y, '#c8a470');
    contador--;
    if (contador <= 0) {
      faseEscalada = 2;  // Caiu de volta
    }
  }
}

// Toque no botão X (segurar borda)
function toqueBotaoX() {
  if (ritmoAtivo) {
    criacaoEfeito('brilho15', BOTAO_X.x, BOTAO_X.y, '#fff8dc');
    // Sucesso ao segurar a borda
    faseEscalada = Math.max(0, faseEscalada - 1);
  }
}

// Event listeners para mobile
document.addEventListener('touchstart', (e) => {
  const x = e.changedTouches[0].x;
  const y = e.changedTouches[0].y;

  const distA = hip(x, y, BOTAO_A.x, BOTAO_A.y);
  const distB = hip(x, y, BOTAO_B.x, BOTAO_B.y);
  const distX = hip(x, y, BOTAO_X.x, BOTAO_X.y);

  if (distA < BOTAO_A.raio) toqueBotaoA();
  if (distB < BOTAO_B.raio) toqueBotaoB();
  if (distX < BOTAO_X.raio) toqueBotaoX();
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

  // Progresso vertical baseado no ritmo
  if (faseEscalada === 0) {
    // Subindo
    ator17.y -= 3 * 0.016;
  } else if (faseEscalada === 1) {
    // No topo - animação de pausa
    ator17.y -= 0.5 * 0.016;
  } else {
    // Descendo
    ator17.y += 2 * 0.016;
  }

  // Verificar se chegou no topo ou caiu
  if (ator17.y < 80) {
    clearInterval(INTERVALO_ESCALADA);
    setTimeout(() => {
      cena.frente = null;
      avancarCapitulo('cap-04-infiltracao');
    }, 500);
  } else if (ator17.y > VH - 50) {
    // Caiu de volta - jogo reinicia
    clearInterval(INTERVALO_ESCALADA);
    setTimeout(() => {
      reiniciarCapitulo('cap-03-escalada');
    }, 500);
  }
}, 16);