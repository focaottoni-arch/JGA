// EP 03 Temporada 2 — Cap. 04: Infiltração na Galeria e Ala Oeste da Unidade 7
// Entrada e navegação pela galeria central, pátio e áreas oeste (refeitório, cozinha, academia)

// Configuração da galeria da prisão - Unidade 7
cena.era = 2;  // Era da CCA
cena.iluminacao = { modo: 'dia', intensidade: .7, cor: '#f0e8d0' };

// Galeria central estruturada (não mais retângulos vazios) com detalhes da Unidade 7
galeria15(0, 0, { w: 2000, h: 1200 });

// Ala Oeste: Refeitório, Cozinha e Academia
// Refeitório com detalhes de refeição prisional
refeitorio15(0, 0, { w: 2000, h: 800 });

// Cozinha com equipamentos e preparação de refeições
cozinha15(0, 800, { w: 2000, h: 400 });

// Academia com equipamentos de exercício
academia15(0, 1200, { w: 2000, h: 800 });

// Pátio central com bancos e circulação
patio15(0, 0, { w: 2000, h: 1000 });

// NPCs da galeria com rotinas da Unidade 7
const npc1 = ator('dac', 300, 300, 0, { sem: 1, an: 'se0', v: 1 });
const npc2 = ator('sil', 500, 400, 0, { sem: 1, an: 'guar', v: 1 });
const npc3 = ator('bcx', 700, 300, 0, { sem: 1, an: 'se0', v: 1 });
const acaNPC1 = npc3;  // NPC da academia

// Rotinas dos NPCs - atividades da Unidade 7
setInterval(() => {
  // NPCs realizando atividades cotidianas da prisão
  if (Math.random() < 0.01) {
    npc1.an = Math.random() < .5 ? 'p1' : 'k1';
    setTimeout(() => { npc1.an = 'se0'; }, 1000);
  }
  if (Math.random() < 0.01) {
    npc2.an = Math.random() < .5 ? 'p1' : 'k1';
    setTimeout(() => { npc2.an = 'guar'; }, 800);
  }
  // Academia: prisioneiros exercitando
  if (Math.random() < 0.02) {
    acaNPC1.an = Math.random() < .5 ? 'flexao' : 'corrida';
  }
}, 2000);

// Áreas de transição específicas por setor
function transicaoAreasComuns() {
  // Verifica se o jogador está na área oeste (refeitório/cozinha/academia)
  if (cena.areaAtual === 'oeste' || cena.areaAtual === 'refeitorio' || cena.areaAtual === 'academia') {
    setTimeout(() => {
      cena.frente = null;
      avancarCapitulo('cap-05-areas-comuns');
    }, 1000);
  }
}

// Toque para avançar (dependendo da área atual)
document.addEventListener('touchstart', () => {
  if (cena.areaAtual === 'oeste' || cena.areaAtual === 'refeitorio' || cena.areaAtual === 'academia') {
    transicaoAreasComuns();
  }
});