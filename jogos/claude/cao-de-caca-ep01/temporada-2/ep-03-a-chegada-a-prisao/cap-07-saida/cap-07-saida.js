// EP 03 Temporada 2 — Cap. 07: Resgate e Saída da Unidade 7
// Rota de fuga coordenada e transição final com timer sincronizado

// Configuração final da saída - Unidade 7
cena.era = 2;
cena.iluminacao = { modo: 'noite', intensidade: .7, cor: '#0a0c1a' };

// Áreas externas ao ar livre - oceano e costa da Unidade 7
areasExternas15(0, 0, { w: 2000, h: 1200 });

// Timer global de 4 horas já sincronizado (preservado dos capítulos anteriores)
mostrarTimerGlobal();

// Personagem 17 pronto para saída final - posicionado na costa
const ator17 = ator('l15', 100, VH - 100, 0, {
  sem: 1, an: 'se0', v: 1
});

// Veículo de resgate ou barco de extração (conforme estrutura narrativa Unidade 7)
veiculoResgate15({ x: 200, y: VH/2 });

// NPCs auxiliando na fuga - guardas e colaboradores
const npcAux1 = ator('bcx', 300, 400, 0, { sem: 1, an: 'correndo', v: 1 });
const npcAux2 = ator('sil', 500, 350, 0, { sem: 1, an: 'correndo', v: 1 });

// Sequência de saída - 17 entrando no veículo
setTimeout(() => {
  // Animação de 17 entrando no veículo de resgate
  ator17.an = 'entrar';
  setTimeout(() => {
    // Fade out e transição
    cx.globalAlpha = .9;
    cx.fillStyle = '#000';
    cx.fillRect(0, 0, VW, VH);
    cx.globalAlpha = 1;

    // Retornar ao menu ou próximo episódio
    cena.frente = null;
    // Aviso de conclusão do EP 03
    alerta15('EP 03 Concluído: Fuga realizada com sucesso. Timer de 4h preservado.', 3);
    setTimeout(() => {
      avancarParaMenu();
    }, 2000);
  }, 1000);
}, 500);

// Timer global já está sendo gerenciado nos capítulos anteriores
// Este capítulo apenas o confirma e o exibe

// Função para avançar ao menu
function avancarParaMenu() {
  // Retorna ao menu principal ou episódio seguinte
  // O timer global continua ativo para o próximo episódio ou sessão
  cena.frente = null;
}