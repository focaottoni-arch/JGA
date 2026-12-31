// Janelas medidas em segundos de jogo. Só a primeira tentativa vale em cada batida.
const RITMO16 = {
  alvo: 72,
  sobe: { 'Perfeito': 3, 'No ritmo': 2.25 },   // quanto cada acerto enche a barra
  setores: [
    { intervalo: 1.08, janela: .235 },
    { intervalo: .995, janela: .195 },
    { intervalo: .90, janela: .156 },
    { intervalo: .80, janela: .125 },
  ],
};

function novaEscalada16() {
  return { t: 0, ponto: 0, max: 0, base: 0, etapa: 0, batidas: 0, alvo: 1.4,
    janela: RITMO16.setores[0].janela, espera: 'A', resultado: '', ate: 0,
    resolvido: false, aviso: false, pausa: false, ult: null, fim: false };
}

function resolveBatida16(r, resultado) {
  const certo = RITMO16.sobe[resultado];
  r.resolvido = true;
  r.resultado = resultado;
  r.ate = r.t + .48;
  if (certo) {
    r.ponto = Math.min(RITMO16.alvo, r.ponto + certo);
    r.max = Math.max(r.max, r.ponto);
    r.ult = { mao: r.espera, t: r.t, caiu: false };
    r.espera = r.espera === 'A' ? 'B' : 'A';
    r.fim = r.ponto >= RITMO16.alvo;
    r.base = Math.floor(r.max / 18) * 18;
  } else {
    r.ponto = Math.max(r.base, r.ponto - .75);
    r.ult = { mao: r.espera, t: r.t, caiu: true };
  }
  return resultado;
}

function tocaEscalada16(r, letra) {
  if (r.fim || r.resolvido || (r.pausa && r.t < r.alvo - .55)) return '';
  const d = Math.abs(r.t - r.alvo);
  if (d > r.janela) return resolveBatida16(r, 'Fora do tempo');
  if (letra !== r.espera) return resolveBatida16(r, 'Mão trocada');
  return resolveBatida16(r, d <= r.janela * .46 ? 'Perfeito' : 'No ritmo');
}

function passoEscalada16(r, dt) {
  if (r.fim) return '';
  r.t += dt;
  if (r.t > r.alvo + r.janela) {
    const resultado = r.resolvido ? '' : resolveBatida16(r, 'Batida perdida');
    r.batidas++;
    const etapa = Math.min(Math.floor(r.max / 18), RITMO16.setores.length - 1);
    const { intervalo, janela } = RITMO16.setores[etapa];
    const mudou = etapa !== r.etapa;
    r.pausa = mudou || r.batidas % 6 === 0;
    r.alvo += intervalo + (mudou ? 1.8 : r.pausa ? .75 : 0);
    r.janela = janela;
    r.etapa = etapa;
    r.resolvido = r.aviso = false;
    return resultado;
  }
  if (!r.aviso && !r.resolvido && r.t >= r.alvo - .055) {
    r.aviso = true;
    return 'Pulso';
  }
  return '';
}
