"use strict";

const AUDIO = (() => {
  let ativo = false;
  let contexto;
  let volume;
  const freq = { "Ré": 293.66, "Lá": 440, "Mi": 329.63 };
  const caminhos = [
    [[293.66, 349.23, 440], [261.63, 329.63, 392]],
    [[329.63, 392, 493.88], [293.66, 349.23, 440]],
    [[261.63, 311.13, 392], [293.66, 349.23, 440]],
    [[293.66, 349.23, 440], [329.63, 392, 493.88]]
  ];
  let fundo, versao = 0, tempo;
  function nota(hz, delay, dur, leve = false) {
    if (!ativo || !contexto || contexto.state !== "running") return;
    const o = contexto.createOscillator();
    const envelope = contexto.createGain();
    const t = contexto.currentTime + delay;
    o.type = leve ? "sine" : "triangle";
    o.frequency.value = hz;
    envelope.gain.setValueAtTime(0.001, t);
    envelope.gain.exponentialRampToValueAtTime(leve ? 0.06 : 0.18, t + 0.055);
    envelope.gain.exponentialRampToValueAtTime(0.001, t + dur);
    o.connect(envelope).connect(volume);
    o.start(t);
    o.stop(t + dur + 0.01);
  }
  function parar() {
    clearTimeout(tempo);
    versao++;
  }
  function ciclo(indice) {
    parar();
    if (!ativo || fundo === undefined || document.hidden) return;
    volume.gain.setTargetAtTime(0.24, contexto.currentTime, 0.06);
    const token = versao;
    const acorde = caminhos[fundo][indice % 2];
    acorde.forEach((hz, i) => nota(hz, i * 0.34, 1.95, true));
    nota(acorde[0] / 2, 0, 2.3, true);
    tempo = setTimeout(() => { if (token === versao) ciclo(indice + 1); }, 3100);
  }
  return {
    async alternar() {
      if (ativo) {
        ativo = false;
        parar();
        volume.gain.setTargetAtTime(0, contexto.currentTime, 0.035);
        return false;
      }
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return false;
      try {
        if (!contexto) {
          contexto = new AC();
          volume = contexto.createGain();
          volume.gain.value = 0;
          volume.connect(contexto.destination);
        }
        await contexto.resume();
        ativo = true;
        volume.gain.setTargetAtTime(0.24, contexto.currentTime, 0.03);
        ciclo(0);
        nota(440, 0, 0.16);
        return true;
      } catch (_) { return false; }
    },
    cena(n) { if (n !== fundo) { fundo = n; ciclo(0); } },
    ouvir(nome) { nota(freq[nome] ?? 349.23, 0, 0.44); },
    virar() { nota(523.25, 0, 0.125, true); },
    pausa() {
      parar();
      if (volume) volume.gain.setTargetAtTime(0, contexto.currentTime, 0.06);
    },
    voltar() { ciclo(0); }
  };
})();
