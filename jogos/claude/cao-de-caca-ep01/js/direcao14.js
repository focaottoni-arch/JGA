// A pista usa três faixas (-1, 0, 1) e distância normalizada até o jogador.
const PISTA14 = { jogador: .86, troca: 6.8, alcance: .105, largura: .57 };
function novaDirecao14() {
  return { faixa: 0, x: 0, carros: [], tempo: 0, proximo: .65, pontos: 0, viagem: 0,
    lentidao: 0, aviso: 0, batidas: 0, ultrapassagens: 0 };
}
function faixa14(p, lado) {
  p.faixa = Math.max(-1, Math.min(1, p.faixa + lado));
}
function passoDirecao14(p, dt, sorte = Math.random) {
  p.tempo += dt;
  p.aviso = Math.max(0, p.aviso - dt);
  p.lentidao = Math.max(0, p.lentidao - dt);
  const velocidade = (.25 + Math.min(.16, p.tempo * .003)) * (p.lentidao ? .56 : 1);
  p.viagem += velocidade * dt;
  p.pontos += velocidade * dt * 37;
  p.x += (p.faixa - p.x) * Math.min(1, dt * PISTA14.troca);
  p.proximo -= dt * (p.lentidao ? .56 : 1);
  if (p.proximo <= 0) {
    const livre = Math.floor(sorte() * 3) - 1;
    const dupla = p.tempo > 15 && sorte() < Math.min(.57, p.tempo / 90);
    const faixas = dupla ? [-1, 0, 1].filter(k => k !== livre) : [livre];
    const ritmo = .95 + sorte() * .10;
    for (const faixa of faixas) {
      p.carros.push({ faixa, z: .035, ritmo, cor: Math.floor(sorte() * 5), avaliado: false });
    }
    p.proximo = 1.15 - Math.min(.24, p.tempo * .004) + sorte() * .40;
  }
  let colisao = false;
  for (const carro of p.carros) {
    carro.z += velocidade * carro.ritmo * dt;
    if (carro.avaliado) continue;
    if (Math.abs(carro.z - PISTA14.jogador) <= PISTA14.alcance && Math.abs(carro.faixa - p.x) < PISTA14.largura) {
      carro.avaliado = true;
      if (!p.lentidao) {
        p.batidas++;
        p.pontos = Math.max(0, p.pontos - 90);
        p.lentidao = 1.25;
        p.aviso = 1.15;
        colisao = true;
      }
    } else if (carro.z > PISTA14.jogador + PISTA14.alcance) {
      carro.avaliado = true;
      p.ultrapassagens++;
      p.pontos += 35;
    }
  }
  p.carros = p.carros.filter(c => c.z < 1.32);
  return colisao;
}
