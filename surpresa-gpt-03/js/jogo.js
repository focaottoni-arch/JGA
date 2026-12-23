"use strict";

(() => {
  const $ = id => document.getElementById(id);
  const canvas = $("mundo");
  const ctx = canvas.getContext("2d");
  const TOTAL = AURORA.fases.length;
  const titulo = "Trilhos da Aurora";
  const save = "surpresa-gpt-03:fase";
  const passo = 0.19;
  let indice = 0, fase, mapa, fundo, rota;
  let cena = "capa", cursor = null, ultimoGiro = -1, pulso = 0;
  let historico = [], tempo = 0, anterior = 0, tremPasso = -1;
  let pausado = false, audio, som = false;

  function carregar() {
    try {
      const n = Number(localStorage.getItem(save));
      if(Number.isInteger(n) && n >= 0 && n < TOTAL) return n;
    } catch (_) {}
    return 0;
  }
  function salvar(n) { try { localStorage.setItem(save,String(n)); } catch (_) {} }
  function voz(hz, dur = .17, amp = .09, espera = 0) {
    if (!som || !audio || audio.state !== "running") return;
    const o = audio.createOscillator(), v = audio.createGain(), t = audio.currentTime+espera;
    o.type="triangle";o.frequency.value=hz;
    v.gain.setValueAtTime(0.001,t);
    v.gain.exponentialRampToValueAtTime(amp,t+.014);
    v.gain.exponentialRampToValueAtTime(0.001,t+dur);
    o.connect(v).connect(audio.destination);o.start(t);o.stop(t+dur+.01);
  }
  function aviso() {
    if (cena==="preparo") {
      $("estado").textContent=rota.ok ? "Via livre. Pode partir." : rota.motivo;
      $("estacoes").textContent=rota.estacoes.size+" / "+fase.estacoes.length;
    }
    $("partir").disabled=cena!=="preparo";
    $("desfazer").disabled=cena!=="preparo" || !historico.length;
    $("reiniciar").disabled=cena!=="preparo";
  }
  function simular() { rota=AURORA.simular(mapa,fase);aviso(); }

  function iniciar(n) {
    indice=n;fase=AURORA.fases[n];
    mapa=AURORA.tabuleiro(fase);
    fundo=ARTE.preparar(mapa,fase);
    historico=[];cursor=null;ultimoGiro=-1;pulso=0;
    cena="preparo";pausado=false;
    $("capa").hidden=true;$("jogo").hidden=false;$("resultado").hidden=true;
    $("marca").textContent=titulo;
    $("indice").textContent="TRECHO "+(n+1)+" / "+TOTAL;
    $("fase").textContent=fase.nome;
    $("dica").textContent=fase.dica;
    document.title=titulo;
    simular();
    desenhar();
  }

  function ajustar(x,y) {
    if(cena!=="preparo" || pausado || x<0 || y<0 || x>=AURORA.colunas || y>=AURORA.linhas) return;
    const id=AURORA.chave(x,y), item=mapa[id];
    if(!item || item.fixo) return;
    historico.push([id,item.mask]);
    item.mask=AURORA.girar(item.mask);
    ultimoGiro=id;pulso=.21;
    voz(390+item.mask*13,.105,.055);
    simular();
  }

  function partida() {
    if(cena!=="preparo" || pausado) return;
    cena="viagem";tempo=0;tremPasso=-1;
    $("estado").textContent="Trem em movimento.";
    $("estacoes").textContent="0 / "+fase.estacoes.length;
    aviso();
    voz(440,.26,.085);voz(550,.22,.06,.075);
  }

  function final() {
    cena=rota.ok?"vitoria":"retorno";
    const terminou=indice+1===TOTAL;
    if(rota.ok) {
      salvar(terminou?0:indice+1);
      $("resultado-titulo").textContent=terminou?"Aurora completa":"Trem na estação";
      $("resultado-texto").textContent=terminou ? "Todas as estações receberam o primeiro trem do dia." : "Todas as estações deste trecho receberam a visita.";
      $("proximo").textContent=terminou?"Jogar novamente":"Próximo trecho";
      [440,554,659,880].forEach((hz,i)=>voz(hz,.36,.066,i*.07));
    } else {
      $("resultado-titulo").textContent="Trem parado";
      $("resultado-texto").textContent=rota.motivo+" Você pode ajustar a rota.";
      $("proximo").textContent="Voltar aos trilhos";
      voz(180,.24,.07);
    }
    $("estado").textContent=rota.ok?"Viagem concluída.":rota.motivo;
    $("resultado").hidden=false;
    $("proximo").focus({preventScroll:true});
  }

  function desenhar() {
    ctx.drawImage(fundo,0,0);
    const acesos=new Set(rota.caminho.map(p=>p.id));
    for(let y=0;y<AURORA.linhas;y++) for(let x=0;x<AURORA.colunas;x++) {
      const id=AURORA.chave(x,y), item=mapa[id];
      if(item) ARTE.trilho(ctx,x,y,item,acesos.has(id));
      if((pulso>0 && id===ultimoGiro) || (cursor && x===cursor.x && y===cursor.y && cena==="preparo")) {
        const [px,py]=ARTE.pos(x,y), cor="#ffe0a1";
        ARTE.caixa(ctx,px+1,py+1,6,1,cor);ARTE.caixa(ctx,px+1,py+1,1,6,cor);
        ARTE.caixa(ctx,px+ARTE.CW-7,py+ARTE.CH-2,6,1,cor);
        ARTE.caixa(ctx,px+ARTE.CW-2,py+ARTE.CH-7,1,6,cor);
      }
    }

    if(cena==="viagem") {
      const trilha=rota.caminho;
      const n=Math.min(Math.floor(tempo/passo),trilha.length-1);
      const a=trilha[n], b=trilha[n+1] || rota.avanco || a;
      const fra=Math.min(1,tempo/passo-n);
      const dx=b.x-a.x,dy=b.y-a.y;
      const anterior=trilha[n-1];
      ARTE.trem(ctx,a.x+dx*fra,a.y+dy*fra,dx||(!dy && anterior?a.x-anterior.x:0),dy||(!dx && anterior?a.y-anterior.y:0),tempo);
    }
  }

  function frame(t) {
    const dt=Math.min((t-(anterior||t))/1000,.06);
    anterior=t;
    if(cena!=="capa" && !pausado) {
      pulso=Math.max(0,pulso-dt);
      if(cena==="viagem") {
        tempo+=dt;
        const atual=Math.min(Math.floor(tempo/passo),rota.caminho.length-1);
        if(atual!==tremPasso) {
          tremPasso=atual;
          const visitadas=new Set(rota.caminho.slice(0,atual+1).filter(p=>mapa[p.id].tipo==="estacao").map(p=>p.id));
          $("estacoes").textContent=visitadas.size+" / "+fase.estacoes.length;
          if(mapa[rota.caminho[atual].id].tipo==="estacao") voz(670,.13,.075);
          else if(atual%2===0) voz(165,.085,.044);
        }
        const duracao=(rota.caminho.length-1+(rota.avanco?1:.33))*passo;
        if(tempo>=duracao) final();
      }
      desenhar();
    }
    requestAnimationFrame(frame);
  }

  function pausar() {
    if(cena==="capa" || $("menu").open || !$("resultado").hidden) return;
    pausado=true;$("menu").returnValue="retomar";$("menu").showModal();
  }

  canvas.addEventListener("pointerdown", e => {
    if(e.button!==0) return;
    e.preventDefault();
    const r=canvas.getBoundingClientRect();
    const px=(e.clientX-r.left)*canvas.width/r.width, py=(e.clientY-r.top)*canvas.height/r.height;
    cursor=null;
    ajustar(Math.floor((px-ARTE.X)/ARTE.CW),Math.floor((py-ARTE.Y)/ARTE.CH));
  });
  canvas.addEventListener("keydown", e => {
    const setas={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]};
    if(setas[e.key]) {
      e.preventDefault();
      const [x,y]=setas[e.key];
      const v=cursor??{x:-x,y:-y};
      cursor={x:Math.max(0,Math.min(AURORA.colunas-1,v.x+x)),y:Math.max(0,Math.min(AURORA.linhas-1,v.y+y))};
    } else if((e.key===" " || e.key==="Enter") && cursor && !e.repeat) {
      e.preventDefault();ajustar(cursor.x,cursor.y);
    }
  });

  $("abrir").onclick=()=>iniciar(carregar());
  $("creditos").onclick=()=>$("notas").showModal();
  $("partir").onclick=partida;
  $("reiniciar").onclick=()=>iniciar(indice);
  $("desfazer").onclick=()=>{
    const giro=historico.pop();
    if(!giro || cena!=="preparo") return;
    const [id,mask]=giro;mapa[id].mask=mask;ultimoGiro=id;pulso=.21;simular();
  };
  $("proximo").onclick=()=>{
    if(cena==="vitoria") iniciar((indice+1)%TOTAL);
    else { cena="preparo";$("resultado").hidden=true;aviso();$("partir").focus({preventScroll:true}); }
  };
  $("audio").onclick=async()=>{
    if(som) som=false;
    else {
      try { audio??=new AudioContext();await audio.resume();som=true;voz(550); }
      catch (_) { som=false; }
    }
    $("audio").textContent=som?"Som on":"Som off";
    $("audio").setAttribute("aria-pressed",String(som));
    $("audio").setAttribute("aria-label",som?"Desativar som":"Ativar som");
  };
  $("pausa").onclick=pausar;
  $("menu").addEventListener("close",()=>{
    if($("menu").returnValue==="capa"){
      cena="capa";$("jogo").hidden=true;$("capa").hidden=false;document.title="Surpresa GPT";
      $("abrir").focus({preventScroll:true});
    }else $("pausa").focus({preventScroll:true});
    pausado=false;
  });
  document.addEventListener("visibilitychange",()=>{if(document.hidden && cena==="viagem") pausar();});
  window.pausaAndroid=pausar;
  window.voltarAndroid=()=>{
    const dialog=document.querySelector("dialog[open]");
    if(dialog) dialog.close("retomar");
    else if(!$("resultado").hidden) $("proximo").click();
    else pausar();
  };
  requestAnimationFrame(frame);
})();
