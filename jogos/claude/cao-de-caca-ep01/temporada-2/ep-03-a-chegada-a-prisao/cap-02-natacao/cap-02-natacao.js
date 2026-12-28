// EP 03 Temporada 2 — Cap. 02: A Natação Noturna e Navigação da Unidade 7
// Travessia aquática evitando holofotes e correntes marítimas

// Configuração da água noturna
cena.era = 3;
cena.iluminacao = { modo: 'noite', intensidade: .5, cor: '#0a0c1a' };

// Água animada com reflexo de luzes
agua15(0, VW, { px: 600, sol: VW * .5, v: 3.0 });

// Personagens na água (17 nadando)
const nadador17 = ally15(300, VH - 200);

// Holofotes de busca ativa - sistema de patrulha da Unidade 7
let holofotes = [];
for (let i = 0; i < 4; i++) {
  holofotes.push({
    x: Math.random() * VW,
    y: -100 - Math.random() * 200,
    velocidade: 60 + Math.random() * 80,
    largura: 250 + Math.random() * 200,
    intensidade: .8 + Math.random() * .2
  });
}

// Sistema de atualização dos holofotes
function atualizarHolofotes(dt) {
  holofotes.forEach(f => {
    f.y += f.velocidade * dt;
    if (f.y > VH + 100) {
      f.y = -50;
      f.x = Math.random() * VW;
    }
  });
}

// Verificar se o jogador foi alcançado por holofote
function checarHolofote(ator) {
  holofotes.forEach(f => {
    const distancia = hip(ator.x - f.x, ator.y - f.y);
    if (distancia < f.largura / 2 + 120) {
      // Falha: holofote encontrou o jogador
      setTimeout(() => {
        alerta15('SERCHS: Holofote avistou o nadador!', 2);
        reiniciarCapitulo('cap-02-natacao');
      }, 500);
    }
  });
}

// Animação de natação contínua com evasão de holofotes
setInterval(() => {
  atualizarHolofotes(0.016);
  checarHolofote(nadador17);
}, 16);

// Efeitos de espuma e bolhas na natação
setInterval(() => {
  if (Math.random() < 0.1) {
    criacaoEfeito('bolhas15', nadador17.x, nadador17.y - 30, '#88c0d0');
  }
}, 800);

// Transição após atravessar a distância segura
setTimeout(() => {
  cena.frente = null;
  avancarCapitulo('cap-03-escalada');
}, 20000);  // 20 segundos de natação