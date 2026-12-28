// EP 03 Temporada 2 — Cap. 05: Áreas Comuns
// Biblioteca, academia e refeitório com NPCs ativos e animações detalhadas

// Configuração da biblioteca
cena.era = 2;
cena.iluminacao = { modo: 'dia', intensidade: .8, cor: '#f0e8d0' };

// Biblioteca com estantes, mesas e prisioneiros lendo
biblioteca15(0, 0, { w: 2000, h: 1200 });

// Academia com equipamentos
academia15(0, 0, { w: 2000, h: 1200 });

// Refeitório com mesas e prisioneiros comendo
refeitorio15(0, 0, { w: 2000, h: 1200 });

// NPCs com animações específicas por ambiente

// Biblioteca: prisioneiros lendo e conversando
const bibNPC1 = ator('dac', 200, 350, 0, { sem: 1, an: 'leitura', v: 1 });
const bibNPC2 = ator('sil', 400, 450, 0, { sem: 1, an: 'conversa', v: 1 });

// Academia: prisioneiros exercitando
const acaNPC1 = ator('dab', 300, 400, 0, { sem: 1, an: 'flexao', v: 1 });
const acaNPC2 = ator('bcx', 500, 350, 0, { sem: 1, an: 'corrida', v: 1 });

// Refeitório: prisioneiros comendo
const refNPC1 = ator('l15', 250, 450, 0, { sem: 1, an: 'comer', v: 1 });
const refNPC2 = ator('sil', 550, 500, 0, { sem: 1, an: 'comer', v: 1 });

// Atualização das animações dos NPCs
setInterval(() => {
  // Biblioteca
  bibNPC1.an = bibNPC1.an === 'leitura' ? 'conversa' : 'leitura';

  // Academia
  if (Math.random() < 0.02) {
    acaNPC1.an = Math.random() < .5 ? 'flexao' : 'corrida';
  }

  // Refeitório
  refNPC1.an = refNPC1.an === 'comer' ? 'conversa' : 'comer';
}, 1500);

// Portas naturais entre áreas (sem ícones artificiais)
// Transição para blocos de celas
function transicaoCelulas() {
  setTimeout(() => {
    cena.frente = null;
    avancarCapitulo('cap-06-celulas');
  }, 1000);
}

document.addEventListener('touchstart', transicaoCelulas);
