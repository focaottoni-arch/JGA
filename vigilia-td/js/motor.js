"use strict";

const MOTOR = (() => {
  const D = typeof module !== "undefined" ? require("./dados.js") : DADOS;
  const W=900, H=460, PASSO=1/40, VELOCIDADES=[1,2,3,5,10,100];
  const LINHAS = [1,1.67,2.78,4.33];
  const conta = (a,b) => (a.x-b.x)**2+(a.y-b.y)**2;
  const limite = (v,a,b) => Math.max(a,Math.min(b,v));
  const iniciais=["sasuke","itachi","mina"];

  function trilha(pontos) {
    let total=0;
    const partes=pontos.slice(1).map(([x,y],i)=>{
      const [a,b]=pontos[i],dist=Math.hypot(x-a,y-b);
      const p={x:a,y:b,dx:x-a,dy:y-b,dist,inicio:total};
      total+=dist;
      return p;
    });
    return {partes,total};
  }
  function posicao(c,s) {
    const p=c.partes.find(v=>s<=v.inicio+v.dist) ?? c.partes.at(-1);
    const n=limite((s-p.inicio)/p.dist,0,1);
    return {x:p.x+p.dx*n,y:p.y+p.dy*n};
  }
  function distanciaPonto(x,y,p) {
    const n=limite(((x-p.x)*p.dx+(y-p.y)*p.dy)/(p.dist*p.dist),0,1);
    return Math.hypot(x-p.x-p.dx*n,y-p.y-p.dy*n);
  }
  function criar(indice,time) {
    const mapa=D.mapas[indice];
    return {mapa,indice,time:[...time],rotas:[trilha(mapa.rota),...(mapa.rota2?[trilha(mapa.rota2)]:[])],
      vidas:24,moedas:830,onda:0,estado:"preparo",torres:[],monstros:[],tiros:[],fx:[],eventos:[],
      fila:[],cursor:0,tempoOnda:0,espera:0,vel:1,auto:false,pausa:false,id:1,tempo:0,pagos:0,mortes:0};
  }
  function atributos(u,nivel) {
    const forma=u.formas[nivel];
    const ataque=D.ataques[forma.ataque];
    return {...forma,...ataque,nome:forma.nome,dano:Math.round(u.dano*LINHAS[nivel]*ataque.f*1.20),
      alcance:u.alcance+nivel*9, intervalo:Number((u.intervalo*[1,.9,.82,.73][nivel]).toFixed(2)),
      renda:ataque.renda?Math.round(ataque.renda*LINHAS[nivel]):0};
  }
  function melhoria(u,nivel) { return nivel>=3?null:Math.round(u.preco*[1.03,1.72,2.9][nivel]/5)*5; }
  function pode(g,x,y) {
    if(g.estado==="vitoria"||g.estado==="derrota"||g.pausa||!Number.isFinite(x)||!Number.isFinite(y)) return false;
    if(x<25||y<24||x>W-24||y>H-23) return false;
    if(g.rotas.some(c=>c.partes.some(p=>distanciaPonto(x,y,p)<40))) return false;
    return !g.torres.some(t=>conta(t,{x,y})<38**2);
  }
  function colocar(g,id,x,y) {
    const u=D.porId[id];
    if(!u||!g.time.includes(id)||g.moedas<u.preco||!pode(g,x,y)||g.torres.length>=24||g.torres.filter(t=>t.u===u).length>=5) return null;
    const t={id:g.id++,u,x,y,nivel:0,a:atributos(u,0),gasto:u.preco,cd:.28,modo:0,golpes:0,dir:1,anim:0,alarme:0,
      dano:0,mortes:0,apurou:0,repetiu:0,ultimo:0,premio:false};
    g.torres.push(t);g.moedas-=u.preco;efeito(g,"evo",x,y,0,0,u.cores[2],.42,35);
    return t;
  }
  function melhorar(g,t) {
    if(!g.torres.includes(t)||g.pausa||g.estado==="vitoria"||g.estado==="derrota") return false;
    const c=melhoria(t.u,t.nivel);
    if(!c||c>g.moedas) return false;
    t.gasto+=c;g.moedas-=c;t.nivel++;t.a=atributos(t.u,t.nivel);
    t.cd=Math.min(t.cd,t.a.intervalo);
    efeito(g,"evo",t.x,t.y,0,0,t.u.cores[2],.64,42+t.nivel*7);
    evento(g,"upgrade");
    return true;
  }
  const revenda=t=>Math.floor(t.gasto*.70);
  function vender(g,t) {
    const i=g.torres.indexOf(t);
    if(i<0||g.pausa||["vitoria","derrota"].includes(g.estado)) return false;
    g.moedas+=revenda(t);
    g.torres.splice(i,1);
    return true;
  }

  function planejar(g,n) {
    let tempo=.45;
    const fila=[];
    for(const [tipo,quant,intervalo] of D.ondas[n-1]) {
      const salto = intervalo*(1-g.indice*.075);
      const q=quant+(quant>5?g.indice:0);
      for(let i=0;i<q;i++) fila.push({tipo,t:tempo+i*salto,rota:g.rotas.length===2?(fila.length%2):0});
      tempo+=q*salto+.53;
    }
    return fila;
  }
  function iniciar(g) {
    if(g.estado!=="preparo"||g.pausa||g.onda>=D.ondas.length) return false;
    g.onda++;g.estado="onda";g.tempoOnda=0;g.cursor=0;g.fila=planejar(g,g.onda);
    for(const t of g.torres){t.golpes=0;t.premio=false;t.ultimo=0;t.repetiu=0;}
    evento(g,"onda");
    return true;
  }
  function gerar(g,tipo,rota,s=0,hp=1) {
    const base=D.inimigos[tipo],r=g.rotas[rota];
    const max=Math.round(base.hp*hp*(1+g.indice*.11)*(1+Math.max(0,g.onda-2)*.040));
    const m={id:g.id++,tipo,base,rota,s,vida:max,max,...posicao(r,s),lento:0,lentoT:0,marca:0,marcaT:0,
      burn:0,burnT:0,queimador:null,hit:0,fase:0,barreira:0};
    g.monstros.push(m);
    return m;
  }
  function evento(g,tipo) { if(g.eventos.length<28)g.eventos.push(tipo); }
  function efeito(g,tipo,x,y,ax,ay,cor,dur,raio=20) {
    if(g.vel>=100&&tipo!=="evo") return;
    if(g.fx.length<75)g.fx.push({tipo,x,y,ax,ay,cor,dur,total:dur,raio});
  }
  function matar(g,m,t) {
    if(m.morto)return;
    m.morto=true;
    let premio=m.base.moeda;
    if(t) {
      t.mortes++;
      if(t.u.passiva==="premio")premio+=3;
      if(t.u.passiva==="divida"&&!t.premio){t.premio=true;premio+=22;}
    }
    g.moedas+=premio;g.mortes++;
    if(m.base.filhos) {
      gerar(g,"nevoa",m.rota,m.s,.54);
      gerar(g,"nevoa",m.rota,Math.max(0,m.s-10),.54);
    }
    efeito(g,"poeira",m.x,m.y,0,0,m.base.cor,.32,m.base.r*1.35);
  }
  function dano(g,m,v,t,perfurante=false) {
    if(m.morto||m.vida<=0)return;
    const p=t?.u.passiva;
    const arm=m.base.arm??0;
    v*=1+(m.marcaT>0?m.marca:0);
    if(!perfurante)v*=1-arm*(p==="quebra"?.4:1);
    if(m.barreira>0)v*=.48;
    if(p==="chefia"&&m.base.boss)v*=1.35;
    if(p==="filo"&&m.vida/m.max<.30)v*=1.38;
    if(p==="neve"&&m.lentoT>0)v*=1.28;
    if(p==="ferida"&&m.marcaT>0)v*=1.30;
    if(p==="guarda"&&m.base.v>80)v*=1.30;
    if(p==="vacina"&&m.burnT>0)v*=1.26;
    const fim=m.s/g.rotas[m.rota].total;
    if(p==="frente"&&fim>.5)v*=1.28;
    if(p==="atra"&&fim<.5)v*=1.30;
    const real=Math.min(v,m.vida);
    m.vida-=real;
    if(t)t.dano+=real;
    m.hit=.12;
    if(m.vida<.001) matar(g,m,t);
  }

  function alvos(g,t) {
    const raio=t.a.alcance**2;
    const L=g.monstros.filter(m=>!m.morto&&conta(t,m)<=raio&&m.x>=0);
    if(t.modo===2) return L.sort((a,b)=>b.vida-a.vida);
    if(t.modo===3) return L.sort((a,b)=>conta(t,a)-conta(t,b));
    const avanco=(a,b)=>a.s/g.rotas[a.rota].total-b.s/g.rotas[b.rota].total;
    return L.sort((a,b)=>t.modo===1?avanco(a,b):avanco(b,a));
  }
  function disparar(g,t,L) {
    const a=t.a, p=t.u.passiva, alvo=L[0];
    t.dir=alvo.x>=t.x?1:-1;
    t.golpes++;t.anim=.32;
    t.repetiu=t.ultimo===alvo.id?t.repetiu+1:1;t.ultimo=alvo.id;
    let d=a.dano;
    if(p==="arranque"&&t.golpes===1)d*=1.45;
    if(p==="eco"&&t.golpes%4===0)d*=1.65;
    if(p==="sol"&&g.vidas<=12)d*=1.30;
    if(p==="alcance"&&conta(t,alvo)>(a.alcance*.75)**2)d*=1.32;
    if(p==="perto"&&conta(t,alvo)<(a.alcance*.5)**2)d*=1.35;
    if(p==="duelo"&&t.repetiu>=3)d*=1.32;
    const n=a.n+(p==="centelha"&&t.golpes%3===0?2:0);
    function tiro(m,q,fatia) {
      const x=t.x+t.dir*12,y=t.y-22;
      g.tiros.push({t,a,d:d*fatia,n:q,x,y,ax:m.x,ay:m.y-9,alvo:m,
        idade:0,dur:Math.max(.065,Math.hypot(m.x-x,m.y-y)/a.v)});
    }
    if(!a.raio&&n>1) {
      L.slice(0,n).forEach((m,i)=>tiro(m,1,i? .84:1));
    } else tiro(alvo,n,1);
    evento(g,a.forma);
  }
  function impacto(g,p) {
    const {a,t,alvo}=p;
    const x=alvo.x,y=alvo.y;
    const proximos=a.raio?g.monstros.filter(m=>!m.morto && (m.x-x)**2+(m.y-y)**2<=a.raio**2)
      .sort((u,v)=>Number(v===alvo)-Number(u===alvo)||conta(alvo,u)-conta(alvo,v)).slice(0,p.n)
      : alvo.morto?[]:[alvo];
    for(const m of proximos) {
      dano(g,m,p.d*(m===alvo?1:.78),t,a.perfurante);
      const lento=Math.max(a.lento??0,t.u.passiva==="rastro"?.13:0);
      if(lento){m.lento=Math.max(m.lento,lento*(m.base.boss?.38:1));m.lentoT=Math.max(m.lentoT,1.2);}
      const marca=Math.max(a.marca??0,t.u.passiva==="laço"?.14:0);
      if(marca){m.marca=Math.max(m.marca,marca);m.marcaT=2;}
      const queima=Math.max(a.queima??0,t.u.passiva==="cinza"?.24:0);
      if(queima&&p.d*queima>=m.burn){m.burn=p.d*queima;m.burnT=2;m.queimador=t;}
      if(a.forma==="raio"&&m!==alvo)efeito(g,"raio",x,y,m.x,m.y,t.u.cores[2],.21,14);
    }
    efeito(g,a.forma,x,y,p.x,p.y,t.u.cores[2],a.forma==="sombra"?.62:.34,a.raio||23);
  }
  function concluir(g) {
    if(g.pagos>=g.onda)return;
    g.pagos=g.onda;g.moedas+=147+g.onda*16;
    for(const t of g.torres){
      const ganho=t.a.renda+(t.u.passiva==="bolsa"?40:0);
      if(ganho){g.moedas+=ganho;t.apurou+=ganho;efeito(g,"moeda",t.x,t.y,0,0,"#ffe59b",.75,23);}
    }
    g.tiros=[];
    evento(g,"pago");
    if(g.onda>=D.ondas.length){g.estado="vitoria";evento(g,"vitoria");}
    else{g.estado="preparo";g.espera=.65;}
  }
  function passo(g,dt=PASSO) {
    if(g.pausa||["vitoria","derrota"].includes(g.estado))return;
    g.tempo+=dt;
    for(const f of g.fx) f.dur-=dt;
    g.fx=g.fx.filter(f=>f.dur>0);
    if(g.estado==="preparo") {
      if(g.auto&&g.onda>0&&(g.espera-=dt)<=0)iniciar(g);
      return;
    }
    g.tempoOnda+=dt;
    while(g.cursor<g.fila.length&&g.fila[g.cursor].t<=g.tempoOnda){
      const f=g.fila[g.cursor++];gerar(g,f.tipo,f.rota);
    }
    for(const m of g.monstros) {
      if(m.morto)continue;
      if(m.hit>0)m.hit-=dt;
      m.marcaT-=dt;m.lentoT-=dt;m.burnT-=dt;m.barreira-=dt;
      if(m.marcaT<=0)m.marca=0;
      if(m.lentoT<=0)m.lento=0;
      if(m.burnT>0)dano(g,m,m.burn*dt,m.queimador,true);
      else m.burn=0;
      if(m.morto)continue;
      if(m.base.boss&&m.fase===0&&m.vida/m.max<.5){
        m.fase=1;m.barreira=1.4;
        gerar(g,"corre",m.rota,Math.max(0,m.s-19),.83);
        gerar(g,"dupla",m.rota,Math.max(0,m.s-38),.72);
        evento(g,"boss");
      }
      const c=g.rotas[m.rota];
      m.s+=m.base.v*(m.fase?1.2:1)*(1-m.lento)*dt;
      Object.assign(m,posicao(c,m.s));
      if(m.s>=c.total) {
        m.morto=true;g.vidas=Math.max(0,g.vidas-m.base.dano);
        evento(g,"base");
        if(!g.vidas){g.estado="derrota";evento(g,"derrota");return;}
      }
    }
    const guias=g.torres.filter(t=>t.u.passiva==="vizinho");
    for(const t of g.torres) {
      t.anim=Math.max(0,t.anim-dt);
      const guiado=guias.some(q=>q!==t&&conta(q,t)<q.a.alcance**2);
      t.cd-=dt*(guiado?1.12:1)*(t.u.passiva==="calma"&&t.golpes>=4?1.18:1);
      if(t.cd>0||!t.a.n)continue;
      const L=alvos(g,t);
      if(L.length){disparar(g,t,L);t.cd=t.a.intervalo;}
      else t.cd=.075;
    }
    for(const p of g.tiros) {
      p.idade+=dt;
      if(p.idade>=p.dur)impacto(g,p);
    }
    g.tiros=g.tiros.filter(p=>p.idade<p.dur);
    g.monstros=g.monstros.filter(m=>!m.morto);
    if(g.cursor>=g.fila.length&&!g.monstros.length)concluir(g);
  }

  function novoPerfil() {
    return {v:1,colecao:Object.fromEntries(iniciais.map(id=>[id,1])),time:[...iniciais],fichas:10,
      poeira:0,tentativas:0,semNovo:0,semMitico:0,recordes:[0,0,0],vitorias:[false,false,false]};
  }
  function limparPerfil(x) {
    const s=novoPerfil();
    if(x?.v!==1)return s;
    for(const u of D.unidades)if(Number.isSafeInteger(x.colecao?.[u.id])&&x.colecao[u.id]>0)s.colecao[u.id]=Math.min(999,x.colecao[u.id]);
    if(Array.isArray(x.time))s.time=[...new Set(x.time.filter(id=>D.porId[id]&&s.colecao[id]))].slice(0,6);
    if(!s.time.length)s.time=[...iniciais];
    for(const k of ["fichas","poeira","tentativas","semNovo","semMitico"])if(Number.isSafeInteger(x[k])&&x[k]>=0)s[k]=Math.min(1000000,x[k]);
    if(Array.isArray(x.recordes))s.recordes=s.recordes.map((_,i)=>limite(Number(x.recordes[i])||0,0,D.ondas.length));
    if(Array.isArray(x.vitorias))s.vitorias=s.vitorias.map((_,i)=>Boolean(x.vitorias[i]));
    return s;
  }
  function invocar(s,rand=Math.random) {
    if(s.fichas<=0)return null;
    const lista=D.unidades.filter(u=>u.raridade>0);
    const novas=lista.filter(u=>!s.colecao[u.id]);
    const mitico=s.semMitico>=14;
    const garantido=s.semNovo>=4&&novas.length>0;
    const novoMitico=novas.some(u=>u.raridade===4);
    const elegiveis=mitico&&(!garantido||novoMitico)?(garantido?novas:lista).filter(u=>u.raridade===4):garantido?novas:lista;
    const pesos=elegiveis.map(u=>D.raridades[u.raridade].peso/elegiveis.filter(v=>v.raridade===u.raridade).length);
    let sorte=rand()*pesos.reduce((a,b)=>a+b,0);
    const i=pesos.findIndex(p=>(sorte-=p)<0);
    const u=elegiveis[i<0?elegiveis.length-1:i],novo=!s.colecao[u.id];
    s.fichas--;s.tentativas++;s.semNovo=novo?0:s.semNovo+1;
    s.semMitico=u.raridade===4?0:s.semMitico+1;
    s.colecao[u.id]=(s.colecao[u.id]||0)+1;
    if(!novo)s.poeira+=u.raridade>=3?2:1;
    return {u,novo};
  }
  return {W,H,PASSO,VELOCIDADES,conta,atributos,melhoria,criar,pode,colocar,melhorar,vender,revenda,iniciar,passo,alvos,gerar,
    novoPerfil,limparPerfil,invocar,planejar};
})();
if(typeof module!=="undefined")module.exports=MOTOR;
