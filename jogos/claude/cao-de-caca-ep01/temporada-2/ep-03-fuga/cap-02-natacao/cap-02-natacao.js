// EP 03 Temporada 2 — Cap. 02: A Natação Noturna
// Travessia aquática evitando holofotes e correntes marítimas

// Configuração da água noturna
cena.era = 3;
cena.iluminacao = { modo: 'noite', intensidade: .5, cor: '#0a0c1a' };

// Água animada com reflexo de luzes
agua15(0, VW, { px: 600, sol: VW * .5, v: 3.0 });

// Personagens na água (17 nadando)
const nadador17 = ally15(200, VH - 200);

// Hotéis/hospitais de busca (luzes piscando ao longe)
for (let i = 0; i < 4; i++) {
  setTimeout(() => {
    brilha2('255,255,200', 2000 + Math.random() * 800, 100 + Math.random() * 400, 150, 30, .6);
  }, 2000 + i * 3000);
}

// Sistema de holofotes - busca ativa
let holofotes = [];
for (let i = 0; i < 3; i++) {
  holofotes.push({
    x: Math.random() * VW,
    y: -100 - Math.random() * 200,
    velocidade: 80 + Math.random() * 100,
    largura: 300 + Math.random() * 200
  });
}

// Loop de atualização dos holofotes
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
    if (distancia < f.largura / 2 + 100) {
      // Falha: holofote encontrou o jogador
      setTimeout(() => {
        alerta15('SERCHS: Holofote avistou o nadador!', 2);
        reiniciarCapitulo('cap-02-natacao');
      }, 500);
    }
  });
}

// Animação de natação contínua
setInterval(() => {
  atualizarHolofotes(0.016);
  checarHolofote(nadador17);
}, 16);

// Transição após atravessar uma distância
setTimeout(() => {
  cena.frente = null;
  avancarCapitulo('cap-03-escalada');
}, 15000);  // 15 segundos de natação
