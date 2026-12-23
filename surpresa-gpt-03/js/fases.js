"use strict";

const AURORA = (() => {
  const colunas = 7;
  const linhas = 5;
  const delta = [[0, -1], [1, 0], [0, 1], [-1, 0]];
  const oposto = d => (d + 2) % 4;
  const bit = d => 1 << d;
  const chave = (x, y) => y * colunas + x;
  const girar = m => ((m << 1) & 15) | (m >> 3);
  const direcao = ([x, y], [nx, ny]) => delta.findIndex(([dx, dy]) => x + dx === nx && y + dy === ny);
  const fases = [
    {
      nome:"Primeiro ramal", dica:"Toque nos trilhos soltos para girar. Ligue a saída à chegada e passe pela estação.",
      cor:0, rota:[[0,2],[1,2],[2,2],[2,1],[3,1],[4,1],[4,2],[5,2],[6,2]],
      estacoes:[[3,1]], travados:[[1,2],[5,2]], ajustes:[[2,2,1],[2,1,3],[4,1,2],[4,2,1]], extras:[[3,2,10],[3,3,5]]
    },
    {
      nome:"Vila do rio", dica:"Os quadrados com placa de estação são fixos. Passe pelas duas antes da chegada.",
      cor:1, rota:[[0,3],[1,3],[1,2],[1,1],[2,1],[3,1],[3,2],[4,2],[5,2],[5,1],[6,1]],
      estacoes:[[2,1],[5,2]], travados:[[4,2]], ajustes:[[1,3,3],[1,2,1],[1,1,1],[3,1,2],[3,2,1],[5,1,3]],
      extras:[[2,2,10],[4,1,10],[3,3,9],[4,3,10],[5,3,3]]
    },
    {
      nome:"Vale das luzes", dica:"Use o brilho do trecho conectado para encontrar onde o próximo trilho precisa virar.",
      cor:2, rota:[[0,1],[1,1],[2,1],[2,2],[2,3],[3,3],[4,3],[4,2],[4,1],[5,1],[5,2],[5,3],[6,3]],
      estacoes:[[2,3],[4,1]], travados:[[3,3]], ajustes:[[1,1,1],[2,1,2],[2,2,1],[4,3,3],[4,2,1],[5,1,3],[5,2,1],[5,3,2]],
      extras:[[1,2,3],[2,0,12],[3,0,10],[3,1,5],[3,2,3],[3,4,3],[5,4,9]]
    },
    {
      nome:"Colina do farol", dica:"A ferrovia sobe pela colina. Trens só seguem por lados que se encaixam.",
      cor:3, rota:[[0,4],[1,4],[1,3],[2,3],[3,3],[3,2],[2,2],[2,1],[3,1],[4,1],[4,0],[5,0],[6,0]],
      estacoes:[[1,3],[3,2],[4,1]], travados:[[2,3]], ajustes:[[1,4,3],[3,3,1],[2,2,3],[2,1,1],[3,1,1],[4,0,2],[5,0,1]],
      extras:[[1,1,6],[1,2,9],[2,0,6],[3,0,10],[4,2,12],[4,3,5],[5,1,5],[5,2,9],[5,3,12]]
    },
    {
      nome:"Ponte da aurora", dica:"A ponte tem dois trilhos independentes. Ao entrar nela, o trem segue em frente.",
      cor:4, rota:[[0,2],[1,2],[2,2],[3,2],[4,2],[4,1],[4,0],[3,0],[3,1],[3,2],[3,3],[3,4],[4,4],[5,4],[5,3],[5,2],[6,2]],
      estacoes:[[2,2],[4,0],[3,3]], travados:[[5,3]], ajustes:[[1,2,1],[4,2,2],[4,1,1],[3,0,1],[3,1,1],[3,4,2],[4,4,1],[5,4,3],[5,2,2]],
      extras:[[1,1,6],[2,1,12],[2,3,3],[2,4,10],[4,3,5],[5,1,12],[6,1,12],[6,3,9]]
    }
  ];

  function tabuleiro(fase, resolver = false) {
    const mapa = Array(colunas * linhas).fill(null);
    fase.rota.forEach((pos, i) => {
      const [x,y] = pos;
      const idx = chave(x,y);
      const entrada = i > 0 ? bit(direcao(pos,fase.rota[i - 1])) : 0;
      const saida = i + 1 < fase.rota.length ? bit(direcao(pos,fase.rota[i + 1])) : 0;
      const ponte = Boolean(mapa[idx]);
      const estacao = fase.estacoes.some(([a,b]) => x === a && y === b);
      const tipo = ponte ? "ponte" : !entrada ? "saida" : !saida ? "chegada" : estacao ? "estacao" : "trilho";
      mapa[idx] = {
        tipo, mask: (mapa[idx]?.mask ?? 0) | entrada | saida,
        fixo: tipo !== "trilho" || fase.travados.some(([a,b]) => x === a && y === b)
      };
    });
    for (const [x,y,mask] of fase.extras) {
      const idx = chave(x,y);
      if (!mapa[idx]) mapa[idx] = { tipo:"trilho", mask, fixo:false };
    }
    if (!resolver) {
      for (const [x,y,n] of fase.ajustes) {
        const t = mapa[chave(x,y)];
        for (let i = 0; i < n; i++) t.mask = girar(t.mask);
      }
    }
    return mapa;
  }

  function simular(mapa, fase) {
    let [x,y] = fase.rota[0];
    let entrada = -1;
    const caminho = [];
    const visitados = new Set();
    const estacoes = new Set();
    function sair(ok, motivo, avanco = null) { return { ok, motivo, caminho, estacoes, avanco }; }

    while (true) {
      const id = chave(x,y);
      const t = mapa[id];
      const par = id + ":" + entrada;
      if (visitados.has(par)) return sair(false,"Circuito fechado sem saída.");
      visitados.add(par);
      caminho.push({ x,y,id });
      if (t.tipo === "estacao") estacoes.add(id);
      if (t.tipo === "chegada") {
        return estacoes.size === fase.estacoes.length ? sair(true,"Rota conectada.") : sair(false,"Faltou passar por uma estação.");
      }
      const p = t.tipo === "ponte" ? oposto(entrada) : delta.findIndex((_,d) => d !== entrada && (bit(d) & t.mask));
      if (p < 0) return sair(false,"Trilho sem saída.");
      const [dx,dy] = delta[p];
      const a = x + dx, b = y + dy;
      const vizinho = a >= 0 && a < colunas && b >= 0 && b < linhas ? mapa[chave(a,b)] : null;
      entrada = oposto(p);
      if (!(vizinho?.mask & bit(entrada))) return sair(false,"Trilho aberto adiante.", {x:x + dx*.44,y:y + dy*.44});
      x = a;
      y = b;
    }
  }
  return { fases, colunas, linhas, chave, girar, tabuleiro, simular };
})();
if (typeof module !== "undefined") module.exports = AURORA;
