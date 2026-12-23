"use strict";

(() => {
  const id = name => document.getElementById(name);
  const chave = "surpresa-gpt-02:progresso";
  const tamanho = HISTORIA.capitulos.length;
  const nomes = { lia: "Lia", iara: "Iara" };
  const novo = () => ({ v: 1, cap: 0, linha: 0, abertura: null, transmissao: null, fim: false });
  let estado = novo();
  let jogando = false;
  let capituloVisto = -1;
  let acaoEm = -Infinity;
  let registroDaNota = "";
  let notaAtual = 0;
  let sinal = "";
  let ultimoFoco;

  function salvar() {
    try { localStorage.setItem(chave, JSON.stringify(estado)); } catch (_) {}
  }

  function gravado() {
    try {
      const item = JSON.parse(localStorage.getItem(chave));
      if (item?.v !== 1 || !Number.isInteger(item.cap) || item.cap < 0 || item.cap >= tamanho) return null;
      if (!Number.isInteger(item.linha) || item.linha < 0) return null;
      const cap = HISTORIA.capitulos[item.cap];
      if (item.linha >= cap.cenas(item).length) return null;
      const cenaAtual = cap.cenas(item)[item.linha];
      if (item.cap >= 2 && !["contou", "ensaiou"].includes(item.abertura)) return null;
      if ((item.cap === 3 || item.cap === 2 && item.linha > 6) && !HISTORIA.final[item.transmissao]) return null;
      if (cenaAtual && (!item.fim || item.cap === tamanho - 1)) return { ...novo(), ...item };
    } catch (_) {}
    return null;
  }

  function retratos(cena, cap) {
    const visiveis = cena.elenco ?? cap.elenco;
    ["esquerda", "direita"].forEach((lado, i) => {
      const img = id(lado);
      const pessoa = Object.keys(nomes)[i];
      const tom = cena.tons[i] ?? "quieta";
      img.hidden = !visiveis.includes(pessoa);
      img.classList.toggle("silencio", ["Lia", "Iara"].includes(cena.pessoa) && cena.pessoa !== nomes[pessoa]);
      if (img.hidden) return;
      const asset = "arte/" + pessoa + "-" + tom + ".webp";
      if (img.getAttribute("src") !== asset) img.src = asset;
    });
  }

  function cenario(cap) {
    if (capituloVisto === estado.cap) return;
    capituloVisto = estado.cap;
    id("cenario").style.backgroundImage = 'url("arte/cena-' + cap.fundo + '.webp")';
    id("capitulo-num").textContent = (estado.cap + 1) + " / " + tamanho + " · " + cap.nome;
    [...id("marcas").children].forEach((i, n) => i.classList.toggle("ativo", n <= estado.cap));
    AUDIO.cena(estado.cap);
    const proximos = HISTORIA.capitulos.slice(estado.cap + 1, estado.cap + 2);
    for (const seguinte of proximos) new Image().src = "arte/cena-" + seguinte.fundo + ".webp";
  }

  function podeAgir() {
    if (!jogando || estado.fim || document.querySelector("dialog[open]")) return false;
    const agora = performance.now();
    if (agora - acaoEm < 145) return false;
    acaoEm = agora;
    return true;
  }

  function botoes(cena) {
    const area = id("escolhas");
    area.replaceChildren();
    if (!cena.opcoes) return;
    cena.opcoes.forEach(([valor, rotulo], i) => {
      const botao = document.createElement("button");
      botao.type = "button";
      botao.className = "opcao";
      const numero = document.createElement("b");
      numero.textContent = i + 1;
      numero.setAttribute("aria-hidden", "true");
      botao.append(numero, document.createTextNode(rotulo));
      botao.addEventListener("click", () => {
        if (!podeAgir()) return;
        estado[cena.chave] = valor;
        avancar();
      });
      area.append(botao);
    });
  }

  function pintarNotas(cena) {
    const sinais = id("sinais");
    sinais.replaceChildren(document.createTextNode(sinal || "Sequência"));
    cena.notas.forEach((nota, i) => {
      const span = document.createElement("span");
      span.textContent = nota;
      if (i < notaAtual) span.className = "feito";
      if (i === notaAtual) span.className = "agora";
      sinais.append(span);
    });
    const area = id("notas");
    if (area.childElementCount) return;
    for (const nota of ["Ré", "Mi", "Lá"]) {
      const botao = document.createElement("button");
      botao.type = "button";
      botao.textContent = nota;
      botao.addEventListener("click", () => {
        if (!podeAgir()) return;
        AUDIO.ouvir(nota);
        if (nota === cena.notas[notaAtual]) {
          notaAtual++;
          sinal = "";
        } else {
          notaAtual = nota === cena.notas[0] ? 1 : 0;
          sinal = "Outra vez";
        }
        if (notaAtual === cena.notas.length) avancar();
        else pintarNotas(cena);
      });
      area.append(botao);
    }
  }

  function focarCena(cena) {
    const alvo = cena.opcoes ? id("escolhas").firstElementChild
      : cena.notas ? id("notas").firstElementChild : id("avancar");
    alvo.focus({ preventScroll: true });
  }

  function render() {
    const cap = HISTORIA.capitulos[estado.cap];
    const cena = cap.cenas(estado)[estado.linha];
    cenario(cap);
    retratos(cena, cap);
    id("dialogo").hidden = estado.fim;
    id("fim").hidden = !estado.fim;
    if (estado.fim) {
      id("titulo-fim").textContent = HISTORIA.titulo;
      id("eco").textContent = HISTORIA.final[estado.transmissao];
      id("rever").focus({ preventScroll: true });
      return;
    }
    const teclava = document.activeElement === id("avancar") || id("escolhas").contains(document.activeElement) || id("notas").contains(document.activeElement);
    id("locutor").textContent = cena.pessoa;
    id("fala").textContent = cena.texto;
    id("avancar").hidden = Boolean(cena.opcoes || cena.notas);
    id("escolhas").hidden = !cena.opcoes;
    id("gravacao").hidden = !cena.notas;
    botoes(cena);
    if (cena.notas) {
      const registro = estado.cap + "/" + estado.linha;
      if (registroDaNota !== registro) {
        notaAtual = 0;
        sinal = "";
        id("notas").replaceChildren();
        registroDaNota = registro;
      }
      pintarNotas(cena);
    } else {
      registroDaNota = "";
    }
    if (teclava && !document.querySelector("dialog[open]")) focarCena(cena);
  }

  function avancar() {
    AUDIO.virar();
    const cap = HISTORIA.capitulos[estado.cap];
    if (estado.linha + 1 < cap.cenas(estado).length) {
      estado.linha++;
    } else if (estado.cap + 1 < tamanho) {
      estado.cap++;
      estado.linha = 0;
    } else {
      estado.fim = true;
    }
    salvar();
    render();
  }

  function abrir(progresso) {
    estado = progresso;
    jogando = true;
    acaoEm = -Infinity;
    capituloVisto = -1;
    registroDaNota = "";
    id("capa").hidden = true;
    id("jogo").hidden = false;
    document.title = HISTORIA.titulo;
    salvar();
    render();
    AUDIO.voltar();
    if (!estado.fim) focarCena(HISTORIA.capitulos[estado.cap].cenas(estado)[estado.linha]);
  }

  function capa() {
    jogando = false;
    AUDIO.pausa();
    document.title = "Surpresa GPT";
    id("jogo").hidden = true;
    id("capa").hidden = false;
    const salvo = gravado();
    id("continuar").hidden = !salvo || salvo.fim;
    id("jogar").focus({ preventScroll: true });
  }

  function pausar() {
    if (!jogando || estado.fim || document.querySelector("dialog[open]")) return;
    ultimoFoco = document.activeElement;
    AUDIO.pausa();
    const menu = id("menu");
    menu.returnValue = "resume";
    menu.showModal();
  }

  id("jogar").addEventListener("click", () => {
    const salvo = gravado();
    if (salvo && !salvo.fim) {
      const modal = id("recomecar");
      modal.returnValue = "cancel";
      modal.showModal();
    } else abrir(novo());
  });
  id("continuar").addEventListener("click", () => abrir(gravado() ?? novo()));
  id("recomecar").addEventListener("close", ({ target }) => { if (target.returnValue === "start") abrir(novo()); });
  id("creditos").addEventListener("click", () => id("anotacoes").showModal());
  id("pausa").addEventListener("click", pausar);
  id("menu").addEventListener("close", ({ target }) => {
    if (target.returnValue === "cover") capa();
    else {
      AUDIO.voltar();
      ultimoFoco?.focus({ preventScroll: true });
    }
  });
  id("rever").addEventListener("click", capa);
  id("avancar").addEventListener("click", () => { if (podeAgir()) avancar(); });
  id("som").addEventListener("click", async () => {
    const ligado = await AUDIO.alternar();
    id("som").setAttribute("aria-pressed", String(ligado));
    id("som").textContent = ligado ? "Som on" : "Som off";
  });
  document.addEventListener("keydown", event => {
    if (!jogando || document.querySelector("dialog[open]") || event.repeat) return;
    if (event.key === "Escape") pausar();
    else if (event.key === "1" || event.key === "2") {
      if (!id("escolhas").hidden) id("escolhas").children[Number(event.key) - 1]?.click();
    } else if (event.key === "ArrowRight" && !id("avancar").hidden) {
      event.preventDefault();
      id("avancar").click();
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) AUDIO.pausa();
    else if (jogando && !document.querySelector("dialog[open]")) AUDIO.voltar();
  });
  window.pausaAndroid = pausar;
  window.voltarAndroid = () => {
    const modal = document.querySelector("dialog[open]");
    if (modal) modal.close(modal === id("menu") ? "resume" : "cancel");
    else if (estado.fim && jogando) capa();
    else pausar();
  };
  capa();
})();
