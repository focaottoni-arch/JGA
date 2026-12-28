// EP 03 Temporada 2 — Cap. 06: Blocos de Celas A, B, C e D da Unidade 7
// Mobiliário detalhado, objetos pessoais e encontro com o Dr. Edgar

// Configuração dos blocos de celas - Unidade 7
cena.era = 2;
cena.iluminacao = { modo: 'noite', intensidade: .55, cor: '#0d0f1a' };

// Blocos de celas com arquitetura detalhada - quatro blocos (A, B, C, D)
celas15(0, 0, { w: 2000, h: 1200 });

// Dr. Edgar introduzido na biblioteca/bloco (não recebe tratamento especial,
// não possuicela exclusiva, não reconhece 17 imediatamente)
const drEdgar = ator('drm', 600, 400, 0, {
  sem: 1, an: 'id', v: 1, cor: '#ffffff'
});

// Encontro discreto com Dr. Edgar (conforme roteiro)
setTimeout(() => {
  fala15('drm', '...', { baixo: true });
}, 500);

// NPCs com objetos pessoais em suas celas - Blocos A, B, C, D
const celulaA = {
  numero: 'A',
  ocupante: drEdgar,
  objetos: ['livro9', 'foto9', 'cafe9', 'garrafa9'],
  mobiliario: { cama: true, vaso: true, mesa_pequena: true }
};

const celulaB = {
  numero: 'B',
  ocupante: null,
  objetos: ['livro8', 'foto8'],
  mobiliario: { cama: true, vaso: true }
};

const celulaC = {
  numero: 'C',
  ocupante: null,
  objetos: ['livro7', 'foto7'],
  mobiliario: { cama: true }
};

const celulaD = {
  numero: 'D',
  ocupante: null,
  objetos: ['livro6', 'foto6'],
  mobiliario: { cama: true, vaso: true, mesa_pequena: true }
};

// Outros NPCs com identidades e atividades nos blocos
const npcCela1 = ator('dac', 200, 500, 0, { sem: 1, an: 'sentar', v: 1 });
const npcCela2 = ator('bcx', 400, 550, 0, { sem: 1, an: 'ler', v: 1 });
const npcCela3 = ator('sil', 600, 600, 0, { sem: 1, an: 'id', v: 1 });
const npcCela4 = ator('drm', 800, 550, 0, { sem: 1, an: 'id', v: 1 });  // Outro médico

// Atualização das animações das celas - Blocos A, B, C, D
setInterval(() => {
  // NPCs com pequenas movimentações em cada bloco
  npcCela1.an = npcCela1.an === 'sentar' ? 'conversa' : 'sentar';
  npcCela2.an = Math.random() < .5 ? 'ler' : 'sentir';
  npcCela3.an = Math.random() < .3 ? 'levantar' : 'sentir';
  npcCela4.an = Math.random() < .3 ? 'observar' : 'id';
}, 3000);

// Encontro com Dr. Edgar nas celas - Bloco A
function encontroDrEdgar() {
  setTimeout(() => {
    if (drEdgar && drEdgar.ocupante === drEdgar) {
      fala15('drm', 'O prisioneiro 17... tenha cuidado. A CCA observa tudo.', { baixo: true });
    }
  }, 1000);
}

// Transição para a saída
function transicaoSaida() {
  setTimeout(() => {
    cena.frente = null;
    avancarCapitulo('cap-07-saida');
  }, 1000);
}

document.addEventListener('touchstart', transicaoSaida);