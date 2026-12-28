// EP 03 Temporada 2 — Cap. 06: Blocos de Celas
// Mobiliário detalhado, objetos pessoais e encontro com o Dr. Edgar

// Configuração dos blocos de celas
cena.era = 2;
cena.iluminacao = { modo: 'noite', intensidade: .55, cor: '#0d0f1a' };

// Blocos de celas com arquitetura detalhada
celas15(0, 0, { w: 2000, h: 1200 });

// Dr. Edgar introduzido na cela A3 (não recebe tratamento especial,
// não possui cela exclusiva, não reconhece 17 imediatamente)
const drEdgar = ator('drm', 600, 400, 0, {
  sem: 1, an: 'id', v: 1, cor: '#ffffff'
});

// Características do Dr. Edgar (conforme diretrizes oficiais):
// - Cabelo branco extremamente curto, semelhante à máquina número 1
// - Bigode branco discreto
// - Barba por fazer
// - Óculos retangulares
// - Expressão inteligente e reservada
// - Uniforme comum de prisioneiro

// Diálogo inicial com Dr. Edgar (discreto)
setTimeout(() => {
  fala15('drm', '...', { baixo: true });
}, 500);

// NPCs com objetos pessoais em suas celas
const celula1 = {
  numero: 'A3',
  ocupante: drEdgar,
  objetos: ['livro9', 'foto9', 'cafe9', 'garrafa9'],
  mobiliario: { cama: true, vaso: true, mesa_pequena: true }
};

// Outros NPCs com identidades e atividades
const npcCela1 = ator('dac', 200, 500, 0, { sem: 1, an: 'sentar', v: 1 });
const npcCela2 = ator('bcx', 400, 550, 0, { sem: 1, an: 'ler', v: 1 });
const npcCela3 = ator('sil', 600, 600, 0, { sem: 1, an: 'id', v: 1 });

// Atualização das animações das celas
setInterval(() => {
  // NPCs com pequenas movimentações
  npcCela1.an = npcCela1.an === 'sentar' ? 'conversa' : 'sentar';
  npcCela2.an = Math.random() < .5 ? 'ler' : 'sentir';
  npcCela3.an = Math.random() < .3 ? 'levantar' : 'sentar';
}, 3000);

// Transição para a saída
function transicaoSaida() {
  setTimeout(() => {
    cena.frente = null;
    avancarCapitulo('cap-07-saida');
  }, 1000);
}

document.addEventListener('touchstart', transicaoSaida);
