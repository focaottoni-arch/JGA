// EP 03 Temporada 2 — Cap. 05: Áreas Comuns e Ala Leste da Unidade 7
// Biblioteca, enfermaria, laboratório e sala de vigilância

// Configuração da biblioteca
cena.era = 2;
cena.iluminacao = { modo: 'dia', intensidade: .8, cor: '#f0e8d0' };

// Biblioteca com estantes, mesas e prisioneiros lendo - Ala Leste
biblioteca15(0, 0, { w: 2000, h: 1200 });

// Ala Leste: Enfermaria, Laboratório e Sala de Vigilância
// Enfermaria com camas e prisioneiros doentes
enfermaria15(0, 0, { w: 2000, h: 400 });

// Laboratório de ciências com equipamentos e bancadas
laboratorio15(0, 400, { w: 2000, h: 400 });

// Sala de vigilância central com painéis e monitores
vigilancia15(0, 800, { w: 2000, h: 400 });

// NPCs com animações específicas por ambiente - Ala Leste

// Biblioteca: prisioneiros lendo e conversando
const bibNPC1 = ator('dac', 200, 350, 0, { sem: 1, an: 'leitura', v: 1 });
const bibNPC2 = ator('sil', 400, 450, 0, { sem: 1, an: 'conversa', v: 1 });

// Enfermaria: prisioneiros descansando
const enferNPC1 = ator('sil', 300, 300, 0, { sem: 1, an: 'descansar', v: 1 });
const enferNPC2 = ator('dac', 500, 350, 0, { sem: 1, an: 'ler', v: 1 });

// Laboratório: pesquisadores trabalhando
const labNPC1 = ator('bcx', 400, 500, 0, { sem: 1, an: 'trabalhar', v: 1 });
const labNPC2 = ator('sil', 600, 450, 0, { sem: 1, an: 'observar', v: 1 });

// Vigilância: guardas monitorando
const vigNPC1 = ator('drm', 300, 900, 0, { sem: 1, an: 'vigiar', v: 1 });
const vigNPC2 = ator('il1', 500, 950, 0, { sem: 1, an: 'vigiar', v: 1 });

// Atualização das animações dos NPCs - Ala Leste
setInterval(() => {
  // Biblioteca
  bibNPC1.an = bibNPC1.an === 'leitura' ? 'conversa' : 'leitura';

  // Enfermaria
  enferNPC1.an = enferNPC1.an === 'descansar' ? 'sentar' : 'descansar';

  // Laboratório
  if (Math.random() < 0.02) {
    labNPC1.an = Math.random() < .5 ? 'lendo' : 'trabalhando';
  }

  // Vigilância
  vigNPC1.an = Math.random() < .3 ? 'levantar' : 'vigiar';
  vigNPC2.an = Math.random() < .3 ? 'sentar' : 'vigiar';
}, 1500);

// Portas naturais entre áreas - Ala Leste
// Transição para blocos de celas
function transicaoCelulas() {
  setTimeout(() => {
    cena.frente = null;
    avancarCapitulo('cap-06-celulas');
  }, 1000);
}

document.addEventListener('touchstart', transicaoCelulas);