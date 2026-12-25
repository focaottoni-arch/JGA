"use strict";

(() => {
  const $=id=>document.getElementById(id);
  const {unidades,porId,raridades,ataques,passivas,mapas,inimigos,ondas}=DADOS;
  const {W,H,PASSO,VELOCIDADES}=MOTOR;
  const CHAVE="vigilia-td:perfil-1";
  const MODOS=["Primeiro","Último","Forte","Próximo"];
  const canvas=$("mapa"),ctx=canvas.getContext("2d");
  ctx.imageSmoothingEnabled=false;
  let perfil=MOTOR.novoPerfil(), tela="capa", g=null, fundo=null, pos=null, pendente=null, sel=null;
  let agora=0,acc=0,proxHud=0,ultimaRecompensa=0,mostrouFim=false,avisoAte=0;
  let audio=null, aoSom=false, somAnterior=0;

  try { perfil=MOTOR.limparPerfil(JSON.parse(localStorage.getItem(CHAVE))); } catch (_) {}
  function salvar(){try{localStorage.setItem(CHAVE,JSON.stringify(perfil));}catch(_){}}
  function btn(texto,f,classe) {
    const b=document.createElement("button");b.type="button";b.textContent=texto;
    if(classe)b.className=classe;
    b.onclick=f;
    return b;
  }
  function elemento(tag,cl,texto) {
    const el=document.createElement(tag);if(cl)el.className=cl;if(texto!==undefined)el.textContent=texto;return el;
  }
  function retrato(u,n=0) {
    if((u.id==="sasuke"||u.id==="itachi")&&n===0) {
      const i=elemento("img","retrato");i.src="arte/"+u.id+".webp";i.alt="";return i;
    }
    const c=elemento("canvas","retrato");c.width=80;c.height=80;ARTE.painelSprite(c,u,n);return c;
  }
  function toca(tipo) {
    if(!aoSom||!audio||audio.state!=="running"||g?.vel===100)return;
    const t=audio.currentTime;
    if(t-somAnterior<.085&&!["upgrade","vitoria","base"].includes(tipo))return;
    somAnterior=t;
    const sons={fogo:[164,.19,"triangle"],sombra:[220,.28,"sine"],raio:[440,.14,"square"],corte:[620,.08,"triangle"],
      flecha:[720,.075,"sine"],gelo:[800,.15,"triangle"],upgrade:[660,.21,"triangle"],vitoria:[880,.4,"triangle"],
      base:[120,.22,"sawtooth"],pago:[590,.16,"sine"],onda:[262,.16,"sine"],boss:[109,.18,"triangle"]};
    const [hz,dur,tipoOsc]=sons[tipo]??[385,.10,"sine"];
    const o=audio.createOscillator(),v=audio.createGain();
    o.type=tipoOsc;o.frequency.setValueAtTime(hz,t);o.frequency.exponentialRampToValueAtTime(hz*(tipo==="upgrade"?1.6:.66),t+dur);
    v.gain.setValueAtTime(.001,t);v.gain.exponentialRampToValueAtTime(.055,t+.012);v.gain.exponentialRampToValueAtTime(.001,t+dur);
    o.connect(v).connect(audio.destination);o.start(t);o.stop(t+dur+.008);
  }

  function mudar(n) {
    tela=n;
    ["capa","lobby","partida"].forEach(k=>$(k).hidden=k!==n);
    document.title=n==="capa"?"Surpresa GPT":"Vigília TD";
  }
  const mapasCache=new Map();
  function mapaArte(i){
    if(!mapasCache.has(i))mapasCache.set(i,ARTE.criarMapa(mapas[i]));
    return mapasCache.get(i);
  }
  function colecaoTamanho(){return unidades.filter(u=>perfil.colecao[u.id]).length;}
  function lobby() {
    mudar("lobby");
    $("fichas-lobby").textContent=perfil.fichas;
    $("colecao-tamanho").textContent=colecaoTamanho()+" / 40 adquiridos";
    $("mapas").replaceChildren(...mapas.map((mapa,i)=>{
      const card=btn("",()=>iniciar(i),"mapa-card");
      card.style.setProperty("--cor",mapa.cor);
      const capa=elemento("img");capa.src=mapaArte(i).toDataURL("image/webp",.78);capa.alt="";
      card.append(capa,elemento("strong",null,mapa.nome),elemento("small",null,
        perfil.vitorias[i]?"✓ Concluído":"Recorde "+perfil.recordes[i]+"/"+ondas.length));
      return card;
    }));
  }
  function iniciar(i){
    if(!perfil.time.length){abrirIndex();return;}
    g=MOTOR.criar(i,perfil.time);
    fundo=mapaArte(i);
    sel=null;pos=null;pendente=null;acc=0;ultimaRecompensa=0;mostrouFim=false;
    $("fim").hidden=true;
    mudar("partida");time();painel();hud();
    aviso("Toque numa unidade e escolha um ponto fora do caminho.",4100);
  }

  function cardUn(u,f,fechado=false) {
    const c=btn("",f,"card"+(fechado?" fechado":""));
    c.style.setProperty("--rar",raridades[u.raridade].cor);
    c.append(retrato(u),elemento("strong",null,u.nome),elemento("small",null,
      fechado?raridades[u.raridade].nome+" · bloqueado":perfil.time.includes(u.id)?"No time":raridades[u.raridade].nome));
    return c;
  }
  function abrirIndex(){
    $("busca").value="";$("so-colecao").checked=false;
    atualizarIndex();$("index").showModal();
  }
  function atualizarIndex(){
    $("index-resumo").textContent=colecaoTamanho()+"/40 adquiridos · Time "+perfil.time.length+"/6 · "+perfil.poeira+" fragmentos";
    const termo=$("busca").value.trim().toLocaleLowerCase("pt-BR");
    const filtrados=unidades.filter(u=>u.nome.toLocaleLowerCase("pt-BR").includes(termo)&&(!$("so-colecao").checked||perfil.colecao[u.id]));
    $("grade").replaceChildren(...filtrados.map(u=>cardUn(u,()=>abrirFicha(u),!perfil.colecao[u.id])));
  }
  function abrirFicha(u) {
    $("ficha-titulo").textContent=u.nome;
    const [nome,txt]=passivas[u.passiva];
    const emTime=perfil.time.includes(u.id), possui=Boolean(perfil.colecao[u.id]);
    const corpo=$("ficha-corpo");
    const head=elemento("div","ficha-head");
    const descricao=elemento("div");
    descricao.append(elemento("span",null,raridades[u.raridade].nome+" · $"+u.preco+" por colocação"),
      elemento("p",null,nome+" · "+txt));
    head.append(retrato(u),descricao);
    corpo.replaceChildren(head);
    u.formas.forEach((f,i)=>{
      const linha=elemento("div","linha-up");
      linha.append(elemento("b",null,i?"+"+i:"Base"),elemento("strong",null,f.nome),elemento("span",null,ataques[f.ataque].nome));
      corpo.append(linha);
    });
    const acoes=elemento("div","ficha-botoes");
    if(possui) {
      const seguir=btn(emTime?"Tirar do time":"Adicionar ao time",()=>{
        if(emTime&&perfil.time.length>1)perfil.time=perfil.time.filter(id=>id!==u.id);
        else if(!emTime&&perfil.time.length<6)perfil.time.push(u.id);
        salvar();atualizarIndex();abrirFicha(u);
      },"ouro");
      seguir.disabled=emTime?perfil.time.length<=1:perfil.time.length>=6;
      acoes.append(seguir);
    } else {
      const liberar=btn("Desbloquear por 5 fragmentos",()=>{
        if(perfil.colecao[u.id]||perfil.poeira<5)return;
        perfil.poeira-=5;perfil.colecao[u.id]=1;salvar();atualizarIndex();abrirFicha(u);toca("upgrade");
      },"ouro");
      liberar.disabled=perfil.poeira<5;
      acoes.append(liberar);
    }
    corpo.append(acoes);
    if(!$("ficha").open)$("ficha").showModal();
  }
  function portal(){
    $("sorteados").replaceChildren();
    atualizarPortal();$("portal").showModal();
  }
  function atualizarPortal(){
    $("saldo-portal").textContent=perfil.fichas+" fichas · "+perfil.poeira+" fragmentos";
    const faltaNovo=colecaoTamanho()<40;
    const porNovo=faltaNovo?"Novo garantido em até "+Math.max(1,5-perfil.semNovo)+". ":"";
    const garantiasJuntas=faltaNovo&&perfil.semNovo>=4&&perfil.semMitico>=14;
    const temMiticoNovo=unidades.some(u=>u.raridade===4&&!perfil.colecao[u.id]);
    const porMitico=garantiasJuntas&&!temMiticoNovo?"Mítico na invocação seguinte à garantia de novo.":
      "Mítico garantido em até "+Math.max(1,15-perfil.semMitico)+".";
    $("garantia").textContent=porNovo+porMitico;
    $("um").disabled=perfil.fichas<1;$("cinco").disabled=perfil.fichas<5;
  }
  function puxar(n){
    if(perfil.fichas<n)return;
    const L=Array.from({length:n},()=>MOTOR.invocar(perfil));
    salvar();atualizarPortal();
    $("sorteados").replaceChildren(...L.map(({u,novo})=>{
      const c=cardUn(u,()=>abrirFicha(u));
      c.querySelector("small").textContent=novo?"Novo · "+raridades[u.raridade].nome:"Duplicata · fragmentos";
      return c;
    }));
    toca("upgrade");
  }

  function aviso(msg,dur=2100){
    const e=$("anuncio");e.textContent=msg;e.hidden=false;avisoAte=performance.now()+dur;
  }
  function time(){
    $("time").replaceChildren(...Array.from({length:6},(_,i)=>{
      const u=porId[g.time[i]];
      if(!u)return elemento("span","slot vazio");
      const b=btn("",()=>{
        if(pendente===u.id){cancelar();return;}
        sel=null;painel();pos=null;pendente=u.id;hud();time();
        aviso(u.nome+" · Toque num espaço livre.",2300);
      },"slot"+(pendente===u.id?" equipado":""));
      b.dataset.unidade=u.id;
      b.setAttribute("aria-label",u.nome+" · "+u.preco+" moedas");
      b.style.setProperty("--rar",raridades[u.raridade].cor);
      const s=elemento("span");s.append(elemento("b",null,u.nome),elemento("small",null,"$"+u.preco));
      b.append(retrato(u),s);
      return b;
    }));
  }
  function textoProxima() {
    if(g.estado==="onda"){
      const f=g.fila[g.cursor];
      return f ? inimigos[f.tipo].nome+" a caminho" : g.monstros.length+" em campo";
    }
    const prox=ondas[g.onda];
    return prox?prox.map(x=>inimigos[x[0]].nome).slice(0,2).join(" · "):"";
  }
  function hud(){
    $("vida").textContent=g.vidas;
    $("moedas").textContent=g.moedas;
    $("onda").textContent="Onda "+g.onda+"/"+ondas.length;
    $("proxima").textContent=textoProxima();
    $("auto").textContent=g.auto?"Auto on":"Auto off";$("auto").setAttribute("aria-pressed",g.auto);
    $("velocidade").textContent=g.vel+"×";
    $("partir").textContent=g.estado==="preparo"?(g.onda?"Próxima onda":"Iniciar onda"):"Em combate";
    $("partir").disabled=g.estado!=="preparo";
    $("partir").hidden=Boolean(pendente);
    $("confirmar").hidden=!pendente;
    $("confirmar").disabled=!pos||!pos.ok;
    $("cancelar").hidden=!pendente;
    if(sel&&$("u-combate")) $("u-combate").textContent=sel.a.renda?
      "Gerado: $"+sel.apurou:"Dano "+Math.round(sel.dano)+" · "+sel.mortes+" abates";
    const upgrade=$("melhorar");
    if(upgrade&&sel)upgrade.disabled=!MOTOR.melhoria(sel.u,sel.nivel)||g.moedas<MOTOR.melhoria(sel.u,sel.nivel);
  }
  function painel(){
    const aside=$("painel");
    aside.hidden=!sel;
    if(!sel)return;
    const t=sel,u=t.u,a=t.a,[nome,desc]=passivas[u.passiva],preco=MOTOR.melhoria(u,t.nivel);
    aside.classList.toggle("esquerda",t.x>W*.62);
    const header=elemento("div","painel-cab");
    const textos=elemento("div");
    textos.append(elemento("strong",null,u.nome),elemento("small",null,a.nome+" · "+t.nivel+"/3"));
    const fechar=btn("×",()=>{sel=null;painel();});fechar.setAttribute("aria-label","Fechar unidade");
    header.append(retrato(u,t.nivel),textos,fechar);
    const info=elemento("p",null,a.renda?"Renda por onda: $"+a.renda:
      a.dano+" dano · "+a.n+" alvos · "+a.alcance+" alcance · "+a.intervalo.toLocaleString("pt-BR")+" s");
    const stats=elemento("p");stats.id="u-combate";
    const pass=elemento("p","passiva",nome+" · "+desc);
    aside.replaceChildren(header,info,pass,stats);
    if(preco) {
      const prox=MOTOR.atributos(u,t.nivel+1);
      aside.append(elemento("p","melhoria",prox.nome+" · "+(prox.renda?"$"+prox.renda+"/onda":
        a.dano+" → "+prox.dano+" dano · "+ataques[prox.ataque].nome)));
    }
    const acoes=elemento("div","painel-acoes");
    const up=btn(preco?"Melhorar $"+preco:"Nível máximo",()=>{
      if(MOTOR.melhorar(g,t)){painel();hud();toca("upgrade");}
    },"ouro");up.id="melhorar";
    const mira=btn("Alvo: "+MODOS[t.modo],()=>{
      t.modo=(t.modo+1)%MODOS.length;painel();hud();
    });
    const venda=btn("Vender $"+MOTOR.revenda(t),()=>{if(MOTOR.vender(g,t)){sel=null;painel();hud();}});
    acoes.append(up,...a.renda?[]:[mira],venda);
    aside.append(acoes);
    hud();
  }
  function cancelar(){pendente=null;pos=null;hud();time();}
  function valida(x,y){
    const u=porId[pendente], ok=MOTOR.pode(g,x,y)&&g.moedas>=u.preco&&g.torres.length<24&&g.torres.filter(t=>t.u===u).length<5;
    return {x,y,u,ok};
  }
  function confirmar(){
    if(!pendente||!pos?.ok)return;
    const t=MOTOR.colocar(g,pendente,pos.x,pos.y);
    if(t){toca("upgrade");cancelar();}
    else aviso("Posição indisponível.");
  }
  function ponto(e){
    const b=canvas.getBoundingClientRect();
    return {x:(e.clientX-b.x)*W/b.width,y:(e.clientY-b.y)*H/b.height};
  }
  canvas.addEventListener("pointerup",e=>{
    if(g.pausa||mostrouFim)return;
    const {x,y}=ponto(e);
    if(pendente){
      if(pos?.ok&&Math.hypot(pos.x-x,pos.y-y)<23){confirmar();return;}
      pos=valida(x,y);hud();return;
    }
    const L=g.torres.filter(t=>Math.hypot(t.x-x,t.y-18-y)<34).sort((a,b)=>
      Math.hypot(a.x-x,a.y-18-y)-Math.hypot(b.x-x,b.y-18-y));
    sel=L[0]??null;painel();hud();
  });

  function atualizarPremio(){
    if(g.pagos===ultimaRecompensa)return;
    ultimaRecompensa=g.pagos;
    if(g.pagos>perfil.recordes[g.indice]){
      perfil.recordes[g.indice]=g.pagos;
      if(g.pagos%3===0){perfil.fichas++;aviso("+1 ficha de invocação · novo recorde");}
      salvar();
    }
  }
  function acabou(){
    if(mostrouFim||!["vitoria","derrota"].includes(g.estado))return;
    mostrouFim=true;
    $("fim").hidden=false;$("painel").hidden=true;
    const venceu=g.estado==="vitoria";
    const primeira=venceu&&!perfil.vitorias[g.indice];
    if(venceu){perfil.vitorias[g.indice]=true;perfil.fichas+=primeira?5:2;salvar();}
    $("fim-titulo").textContent=venceu?"Mapa defendido":"A defesa caiu";
    $("fim-texto").textContent=venceu?(primeira?"+5 fichas pela primeira vitória.":"+2 fichas pela vitória."):
      "Chegou à onda "+g.onda+". Posicione perto das curvas e cubra os dois lados.";
  }
  function frame(t){
    requestAnimationFrame(frame);
    const dt=Math.min(.064,(t-(agora||t))/1000);
    agora=t;
    if(tela!=="partida")return;
    if(!g.pausa&&!mostrouFim){
      acc=Math.min(2.5,acc+dt*g.vel);
      const ate=performance.now()+11.8;
      let n=0;
      while(acc>=PASSO&&n<100&&performance.now()<ate){
        MOTOR.passo(g);acc-=PASSO;n++;
        if(["vitoria","derrota"].includes(g.estado)){acc=0;break;}
      }
      if(g.eventos.includes("pago"))atualizarPremio();
      if(g.eventos.includes("boss"))aviso(g.mapa.nomeChefe+" · segunda fase");
      for(const e of g.eventos)toca(e);
      g.eventos.length=0;
      acabou();
    }
    if(t>=proxHud){
      proxHud=t+100;
      if(!$("anuncio").hidden&&t>=avisoAte)$("anuncio").hidden=true;
      if(pos&&pendente)pos=valida(pos.x,pos.y);
      hud();
    }
    ARTE.desenhar(ctx,g,fundo,pos,sel);
  }
  function pausa(){
    if(tela!=="partida"||mostrouFim||$("menu").open)return;
    g.pausa=true;$("menu").showModal();
  }

  $("abrir").onclick=lobby;
  $("notas-entrada").onclick=$("notas-lobby").onclick=()=>$("notas").showModal();
  $("index-abrir").onclick=abrirIndex;$("portal-abrir").onclick=portal;
  $("busca").oninput=$("so-colecao").onchange=atualizarIndex;
  $("um").onclick=()=>puxar(1);$("cinco").onclick=()=>puxar(5);
  $("portal").addEventListener("close",()=>{if(tela==="lobby")lobby();});
  $("index").addEventListener("close",()=>{if(tela==="lobby")lobby();});
  $("ficha").addEventListener("close",()=>{if($("portal").open)atualizarPortal();else if(!$("index").open)lobby();});
  $("partir").onclick=()=>{MOTOR.iniciar(g);hud();};
  $("auto").onclick=()=>{g.auto=!g.auto;hud();};
  $("velocidade").onclick=()=>{g.vel=VELOCIDADES[(VELOCIDADES.indexOf(g.vel)+1)%VELOCIDADES.length];acc=0;hud();};
  $("confirmar").onclick=confirmar;$("cancelar").onclick=cancelar;
  $("pausa").onclick=pausa;
  $("menu").addEventListener("close",()=>{if(g)g.pausa=false;acc=0;});
  $("sair").onclick=()=>{$("menu").close();lobby();};
  $("fim-voltar").onclick=lobby;
  $("repetir").onclick=()=>iniciar(g.indice);
  $("som").onclick=async()=>{
    if(aoSom)aoSom=false;
    else {try{audio??=new AudioContext();await audio.resume();aoSom=true;}catch(_){}}
    $("som").textContent=aoSom?"Som on":"Som off";$("som").setAttribute("aria-pressed",aoSom);
  };
  for(const b of document.querySelectorAll("[data-fecha]"))b.onclick=()=>$(b.dataset.fecha).close();
  document.addEventListener("visibilitychange",()=>{if(document.hidden)pausa();});
  document.addEventListener("keydown",e=>{
    if(tela!=="partida"||document.querySelector("dialog[open]")||e.repeat)return;
    if(e.key==="Escape"){if(pendente)cancelar();else pausa();}
    if(e.code==="Space"&&e.target===document.body){e.preventDefault();MOTOR.iniciar(g);hud();}
  });
  window.pausaAndroid=pausa;
  window.voltarAndroid=()=>{
    const L=[...document.querySelectorAll("dialog[open]")];
    if(L.length){L.at(-1).close();return;}
    if(tela==="partida"){if(mostrouFim)lobby();else pausa();}
    else if(tela==="lobby")mudar("capa");
  };
  requestAnimationFrame(frame);
})();
