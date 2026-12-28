// EP 03 Temporada 2 — Cap. 04: Infiltração na Galeria
// Entrada e navegação pela galeria central e pátio da prisão

// Configuração da galeria da prisão
cena.era = 2;  // Era da CCA
cena.iluminacao = { modo: 'dia', intensidade: .7, cor: '#f0e8d0' };

// Galeria central estruturada (não mais retângulos vazios)
galeria15(0, 0, { w: 2000, h: 1200 });

// Pátio exterior
patio15(0, 0, { w: 2000, h: 1000 });

// NPCs da galeria com rotinas
const npc1 = ator('dac', 300, 300, 0, { sem: 1, an: 'se0', v: 1 });
const npc2 = ator('sil', 500, 400, 0, { sem: 1, an: 'guar', v: 1 });
const npc3 = ator('bcx', 700, 300, 0, { sem: 1, an: 'se0', v: 1 });

// Rotinas dos NPCs
setInterval(() => {
  // NPCs realizando atividades cotidianas
  if (Math.random() < 0.01) {
    npc1.an = Math.random() < .5 ? 'p1' : 'k1';
    setTimeout(() => { npc1.an = 'se0'; }, 1000);
  }
  if (Math.random() < 0.01) {
    npc2.an = Math.random() < .5 ? 'p1' : 'k1';
    setTimeout(() => { npc2.an = 'guar'; }, 800);
  }
}, 2000);

// Portas naturais integradas à arquitetura (sem ícones artificiais)
// As portas são batentes, maçanetas e parte da estrutura

// Área de transição para as áreas comuns
function transicaoAreasComuns() {
  setTimeout(() => {
    cena.frente = null;
    avancarCapitulo('cap-05-areas-comuns');
  }, 1000);
}

// Toque para avançar
document.addEventListener('touchstart', transicaoAreasComuns);
