"use strict";

const ARTE = (() => {
  const {W,H}=MOTOR;
  const cx={sombra:"#231b35",pele:"#f4d9b7",tinta:"#171928"};
  function rect(g,x,y,w,h,c) { g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h)); }
  function pol(g,c,pts) {
    g.beginPath();pts.forEach(([x,y],n)=>g[n?"lineTo":"moveTo"](Math.round(x),Math.round(y)));g.closePath();g.fillStyle=c;g.fill();
  }
  function el(g,x,y,a,b,c) { g.beginPath();g.ellipse(x,y,a,b,0,0,Math.PI*2);g.fillStyle=c;g.fill(); }
  function linha(g,ps,c,w) {
    g.beginPath();ps.forEach(([x,y],i)=>g[i?"lineTo":"moveTo"](x,y));g.strokeStyle=c;g.lineWidth=w;g.lineJoin="round";g.lineCap="round";g.stroke();
  }
  function folha(u, n=1) {
    const c=document.createElement("canvas");c.width=80;c.height=80;
    const g=c.getContext("2d");g.translate(41,67);g.scale(1.22,1.22);personagem(g,u,n,1,0,0);
    return c;
  }

  function arma(g,u,n,x,y,mos) {
    const a=DADOS.ataques[u.formas[n].ataque].forma;
    const cor=u.cores[2];
    g.save();g.translate(Math.round(x),Math.round(y));g.rotate(-.42-mos*.76);
    if(["corte","sabre","lamina","broca"].includes(a)) {
      pol(g,cx.tinta,[[0,3],[9,-21],[14,-25],[16,-20],[5,4]]);
      pol(g,n>1?cor:"#eff0db",[[3,0],[12,-22],[14,-23],[13,-19],[5,0]]);
      linha(g,[[0,1],[7,4]],cor,3);
    } else if(["flecha","pena"].includes(a)){
      linha(g,[[0,8],[5,2],[5,-7],[0,-14]],cx.tinta,4);
      linha(g,[[0,7],[5,0],[5,-7],[0,-14]],cor,2);
      linha(g,[[0,-14],[0,8]],"#fff1d2",1);
    } else if(["impacto","credito"].includes(a)){
      linha(g,[[0,4],[3,-13]],cx.tinta,5);
      rect(g,-4,-21,13,9,cx.tinta);rect(g,-3,-20,11,6,cor);rect(g,4,-18,3,3,"#ffe9bf");
    } else {
      linha(g,[[0,5],[3,-18]],cx.tinta,4);
      linha(g,[[0,4],[3,-17]],u.cores[1],2);
      pol(g,cx.tinta,[[3,-24],[9,-17],[4,-11],[-2,-16]]);
      pol(g,cor,[[3,-22],[7,-17],[3,-12],[-1,-16]]);
      rect(g,2,-20,2,4,"#fff1df");
    }
    g.restore();
  }

  function personagem(g,u,n,dir,an,t) {
    const [cabelo,traje,brilho,pele]=u.cores;
    const tipo=u.visual, sas=u.id==="sasuke", ita=u.id==="itachi";
    const bal=Math.round(Math.sin(t*3+u.ordem)*1.1), soco=an>0?Math.sin(Math.PI*Math.min(an,1)):0;
    g.save();g.scale(dir,1);g.translate(0,bal);
    if(n>=1) {
      const c1=n>=2?brilho:traje;
      if(sas&&n===3){
        g.globalAlpha=.57;
        pol(g,"#4d326d",[[-25,1],[-29,-23],[-21,-45],[-17,-58],[-10,-48],[10,-48],[17,-58],[21,-45],[29,-23],[25,1],[15,-10],[-15,-10]]);
        linha(g,[[-23,-11],[-19,-27],[-23,-40],[-16,-49],[-13,-38]],"#c5a2ff",3);
        linha(g,[[23,-11],[19,-27],[23,-40],[16,-49],[13,-38]],"#c5a2ff",3);
        linha(g,[[-22,-21],[-13,-16],[0,-22],[13,-16],[22,-21]],"#b082eb",3);
        g.globalAlpha=1;
      } else if(ita&&n>=2){
        g.globalAlpha=.75;
        pol(g,"#37233e",[[-23,-32],[-18,-19],[-27,-8],[-11,-11],[0,2],[8,-9],[24,-13],[16,-22],[26,-35],[4,-26]]);
        linha(g,[[-22,-22],[-14,-16],[-20,-10]],"#cc6c8d",2);
        linha(g,[[21,-28],[15,-22],[21,-15]],"#cc6c8d",2);
        g.globalAlpha=1;
      } else {
        pol(g,cx.tinta,[[-14,-37],[-7,-30],[10,-34],[19,-27],[17,-9],[13,2],[-3,-3],[-16,3],[-18,-17]]);
        pol(g,c1,[[-13,-35],[-7,-28],[10,-32],[18,-26],[16,-10],[12,0],[-4,-5],[-15,1],[-16,-17]]);
        if(n>=2)linha(g,[[-15,-15],[-11,-9],[-14,-2]],brilho,2);
        if(n===3) for(let i=0;i<3;i++) {
          const y=-13-i*11+(t*12+i*3)%6;
          pol(g,brilho,[[17+i*2,y-3],[20+i*2,y],[17+i*2,y+3],[15+i*2,y]]);
        }
      }
    }
    // Pernas, quadril, torso, antebraços e cabeça mantêm pivôs próprios.
    const perna=Math.round(soco*3);
    pol(g,cx.tinta,[[-10,-16],[9,-16],[12,0],[8,3],[1,2],[-1,-8],[-3,1],[-9,3],[-12,0]]);
    pol(g,traje,[[-8,-14],[-2,-15],[-4,-1],[-10,-1]]);
    pol(g,traje,[[1,-15],[7,-15],[10+perna,-1],[4,-1]]);
    rect(g,-12,0,9,3,"#20202e");rect(g,3+perna,0,9,3,"#20202e");
    const ombro=Math.round(soco*4), corp=tipo==="armadura"||tipo==="punhos"?15:12;
    pol(g,cx.tinta,[[-corp,-28],[-7,-34],[8,-34],[corp+ombro,-28],[11,-14],[-10,-13]]);
    pol(g,traje,[[-corp+2,-27],[-6,-32],[8,-32],[corp-1+ombro,-27],[9,-15],[-9,-15]]);
    pol(g,n>0?brilho:traje,[[-corp+2,-26],[-6,-31],[-2,-27],[-8,-21],[-10,-19]]);
    if(ita){
      rect(g,-7,-30,15,11,"#252136");rect(g,-7,-32,14,7,"#4c3754");
      rect(g,1,-22,7,3,"#ed7c93");rect(g,3,-24,3,6,"#ed7c93");rect(g,0,-21,9,1,"#a53d5c");
    } else if(sas) {
      pol(g,"#b7b1ce",[[-7,-30],[7,-32],[11,-27],[6,-22],[5,-16],[-6,-17]]);
      linha(g,[[-9,-16],[-3,-17],[5,-16],[9,-18]],"#a78af0",3);
      el(g,5,-16,3,2,"#d1a9ff");
    } else {
      rect(g,-5,-20,12,2,brilho);
      if(tipo==="armadura"||tipo==="punhos")rect(g,-12,-27,7,5,brilho);
      if(tipo==="monge"||tipo==="manto")linha(g,[[-5,-30],[-1,-20],[6,-16]],brilho,2);
    }
    const mx=11+ombro+Math.round(soco*10),my=-21-Math.round(soco*7);
    linha(g,[[-11,-28],[-14,-21],[-11,-16]],cx.tinta,6);
    linha(g,[[-11,-28],[-13,-21],[-11,-16]],traje,3);
    rect(g,-13,-18,4,4,pele);
    linha(g,[[10,-29],[13+ombro,-25],[mx,my]],cx.tinta,7);
    linha(g,[[10,-29],[13+ombro,-25],[mx,my]],n>1?brilho:traje,4);
    arma(g,u,n,mx,my,soco);
    rect(g,mx-2,my-2,5,4,pele);

    const faceX=2+Math.round(soco*2);
    g.translate(faceX,-40);
    const larga=tipo==="armadura"?13:12,alt=tipo==="monge"?11:13;
    pol(g,cx.tinta,[[-larga,-6],[-7,-alt],[4,-alt-1],[11,-7],[12,4],[7,10],[-5,11],[-12,5]]);
    pol(g,pele,[[-10,-4],[-7,-alt+3],[5,-alt+3],[10,-5],[10,4],[6,9],[-5,9],[-9,5]]);
    pol(g,"#ac735d",[[-10,-2],[-6,2],[-4,9],[-7,7],[-10,4]]);
    if(sas)pol(g,cabelo,[[-13,-2],[-15,-10],[-17,-14],[-9,-13],[-11,-19],[-3,-15],[-1,-19],[4,-15],[11,-15],[9,-12],[14,-9],[10,2],[7,-4],[3,-8],[1,-3],[-3,-8],[-8,4]]);
    else if(ita)pol(g,cabelo,[[-13,-6],[-9,-14],[6,-14],[12,-7],[13,5],[9,10],[7,-5],[2,-8],[-4,-8],[-9,6],[-12,7]]);
    else if(tipo==="rabo") {
      pol(g,cabelo,[[-7,-9],[-13,-16],[-20,-16],[-23,-10],[-22,0],[-16,3],[-18,-4],[-15,-9],[-9,-4]]);
      pol(g,cabelo,[[-12,-1],[-11,-9],[-4,-14],[4,-14],[12,-8],[9,1],[5,-6],[-4,-5],[-8,5]]);
      rect(g,-16,-14,4,3,brilho);
    } else if(tipo==="capuz"||tipo==="manto"){
      pol(g,cx.tinta,[[-15,5],[-15,-10],[-6,-17],[7,-16],[14,-7],[15,6],[8,10],[10,-5],[4,-10],[-5,-10],[-10,-5],[-10,9]]);
      pol(g,traje,[[-14,4],[-13,-9],[-6,-15],[7,-14],[12,-7],[14,5],[9,8],[11,-4],[5,-11],[-6,-11],[-11,-5],[-11,7]]);
    } else if(tipo==="monge"){
      pol(g,cabelo,[[-12,-6],[-7,-12],[4,-12],[11,-6],[10,-2],[6,-6],[-5,-7],[-8,2]]);
      rect(g,-6,-7,14,3,brilho);
    } else if(tipo==="chapeu"||tipo==="gorro"){
      pol(g,cabelo,[[-13,-4],[-9,-13],[5,-15],[11,-10],[13,-4],[9,1],[-7,0],[-10,5]]);
      pol(g,traje,[[-15,-6],[-9,-10],[-4,-15],[7,-13],[11,-9],[17,-5],[10,-3],[-12,-4]]);
      rect(g,-9,-8,17,2,brilho);
    } else {
      const c=u.ordem%4;
      pol(g,cabelo,[[-13,4],[-12,-9],[-8,-14-c],[0,-12],[5,-15+c],[11,-11],[13,-6],[10,1],[6,-6],[2,-4],[-1,-7],[-6,1],[-8,5]]);
      if(tipo==="flor") {el(g,-10,-9,4,4,brilho);rect(g,-11,-10,2,2,"#fff3dc");}
      if(tipo==="arco"||tipo==="leque")rect(g,-9,-8,4,3,brilho);
    }
    if(n===3 && !sas && !ita && tipo!=="capuz") pol(g,brilho,[[-10,-11],[-8,-16],[-5,-12],[0,-14],[4,-12],[8,-16],[10,-10]]);
    if(ita) {rect(g,-7,-10,15,4,"#68758b");rect(g,-3,-10,8,3,"#bbc0cc");}
    const olho=ita?"#ff738c":sas&&n>=1?"#f96a80":"#ede7ef";
    rect(g,-4,0,5,2,cx.tinta);rect(g,4,0,5,2,cx.tinta);
    rect(g,-3,1,3,2,olho);rect(g,5,1,3,2,olho);
    rect(g,-1,1,1,2,n>=2?brilho:cabelo);rect(g,7,1,1,2,n>=2?brilho:cabelo);
    if(tipo==="oculos"){linha(g,[[-6,-1],[-1,-1],[2,1],[4,-1],[9,-1]],brilho,1);linha(g,[[-6,3],[-1,4],[2,1],[5,4],[9,3]],traje,2);}
    if(tipo==="mascara")pol(g,traje,[[-8,4],[-4,3],[1,5],[8,3],[9,6],[5,9],[-4,9]]);
    else rect(g,1,6,4,1,"#8a5668");
    g.restore();
  }

  function painelSprite(canvas,u,n=0) {
    const g=canvas.getContext("2d");
    g.clearRect(0,0,80,80);
    g.drawImage(folha(u,n),0,0);
  }

  function criarMapa(m) {
    const c=document.createElement("canvas");c.width=W;c.height=H;
    const g=c.getContext("2d");
    rect(g,0,0,W,H,m.fundo);
    const rand=(i,s)=>((Math.imul(i+s*733,48271)>>>11)&1023)/1023;
    const sun=m.modo===2?"#dc8c81":m.modo===1?"#7aa9bc":"#709395";
    for(let i=0;i<45;i++){
      const x=rand(i,1)*W,y=rand(i,3)*H;
      pol(g,i%4===0?m.chao:m.chao2,[[x-55,y-20],[x-25,y-31],[x+22,y-34],[x+70,y-9],[x+30,y+24],[x-35,y+36]]);
    }
    for(let i=0;i<250;i++){
      const x=rand(i,3)*W,y=rand(i,6)*H;
      rect(g,x,y,4+i%7,2,i%6?m.fundo:sun);
      if(i%16===0){rect(g,x+4,y-4,2,5,m.cor);rect(g,x+2,y-2,7,1,m.cor);}
    }
    const faixas=[m.rota,...m.rota2?[m.rota2]:[]];
    for(const ps of faixas) linha(g,ps.map(([x,y])=>[x,y+5]),m.fundo,76);
    for(const ps of faixas) linha(g,ps,m.sombra,69);
    for(const ps of faixas) linha(g,ps,m.caminho,51);
    for(const ps of faixas) {
      for(let s=1;s<ps.length;s++){
        const [x,y]=ps[s-1],[ax,ay]=ps[s],d=Math.hypot(ax-x,ay-y);
        for(let t=11;t<d-8;t+=22){
          const f=t/d,p=x+(ax-x)*f,z=y+(ay-y)*f;
          rect(g,p-5,z+(t%4-2),9,1,m.sombra);
          if(t%3===0)rect(g,p+5,z+5,5,1,sun);
        }
      }
    }
    const pontos=m.modo===0?[[89,220],[342,134],[560,378],[827,111],[57,401],[231,387]]:
      m.modo===1?[[54,118],[267,214],[493,99],[774,319],[391,363],[56,429]]:[[78,219],[361,105],[395,388],[650,193],[841,319],[605,98]];
    for(const [i,[x,y]] of pontos.entries()){
      if(i%3===0) {
        rect(g,x-20,y-21,40,30,m.sombra);rect(g,x-18,y-19,36,20,m.chao2);
        pol(g,m.fundo,[[x-26,y-14],[x-19,y-27],[x-11,y-29],[x+16,y-27],[x+26,y-14]]);
        linha(g,[[x-25,y-16],[x-18,y-26],[x+16,y-26],[x+25,y-16]],sun,3);
        rect(g,x-6,y-11,12,15,m.fundo);rect(g,x-4,y-10,8,10,"#efb783");
      }else{
        el(g,x,y+3,24,8,m.fundo);
        rect(g,x-3,y-25,6,28,m.sombra);
        for(let j=0;j<4;j++){
          const z=y-13-j*8,w=23-j*4;
          pol(g,j%2?m.chao:m.agua,[[x-w,z+6],[x-9,z-5],[x-3,z-12],[x+4,z-12],[x+w,z+6],[x+5,z+9]]);
          rect(g,x-6,z-5,9,2,sun);
        }
      }
    }
    for(let i=0;i<6;i++){const x=55+i*143,y=i%2?428:25;rect(g,x-1,y-7,2,10,m.sombra);rect(g,x-4,y-8,8,6,"#e8ad75");rect(g,x-1,y-7,2,3,"#ffdc9e");}
    const end=m.rota.at(-1)[1];
    rect(g,868,end-31,8,70,m.sombra);rect(g,891,end-31,8,70,m.sombra);rect(g,862,end-35,38,12,"#b57d78");rect(g,866,end-37,34,3,m.cor);
    return c;
  }

  function monstro(g,m,t) {
    const r=m.base.r, c=m.base.cor, x=Math.round(m.x),y=Math.round(m.y), f=Math.sin(m.s*.1)*2;
    g.save();g.translate(x,y);
    el(g,0,2,r,4,"#18203375");
    const cont=m.hit>0?"#f6e4e6":"#29243c";
    pol(g,cont,[[-r,-2],[-r-1,-r*.65],[-r*.68,-r*1.23],[-r*.25,-r*1.48],[r*.42,-r*1.5],[r*.83,-r*1.11],[r+1,-r*.61],[r,-3],[r*.62,0],[-r*.67,0]]);
    pol(g,m.hit>.05?"#ffe1c5":c,[[-r+2,-3],[-r+1,-r*.66],[-r*.66,-r*1.14-f],[-r*.24,-r*1.38-f],[r*.35,-r*1.38],[r*.76,-r],[r-1,-r*.56],[r-2,-4],[r*.54,-2],[-r*.65,-2]]);
    rect(g,-r*.53,-r*.76,Math.max(2,r*.25),r*.27,cx.tinta);rect(g,r*.27,-r*.76,Math.max(2,r*.25),r*.27,cx.tinta);
    rect(g,-r*.47,-r*.75,1,2,"#fff1e6");rect(g,r*.32,-r*.75,1,2,"#fff1e6");
    if(m.base.arm) {
      pol(g,"#5f6076",[[-r*.89,-r*.91],[-r*.49,-r*1.45],[r*.44,-r*1.50],[r*.86,-r*.99],[r*.45,-r*.89],[-r*.46,-r*.9]]);
      rect(g,-3,-r*1.38,6,4,m.base.boss?"#f2bc82":c);
    }
    if(m.base.boss) {
      pol(g,"#574362",[[-r*.86,-r*.94],[-r-6,-r*1.55],[-r*.20,-r*1.18],[r*.27,-r*1.2],[r+5,-r*1.56],[r*.87,-r*.87]]);
      const q=m.vida/m.max;
      rect(g,-r,-r*1.85,2*r,5,cx.tinta);rect(g,-r+1,-r*1.85+1,(2*r-2)*q,3,m.fase?"#ff94b0":"#ffce89");
    }
    if(m.marcaT>0)rect(g,-2,-r*1.61,4,4,"#ecc5ff");
    if(m.lentoT>0)rect(g,-r*.65,1,r*1.3,2,"#a3eafd");
    if(m.barreira>0){g.strokeStyle="#ffd6a7";g.lineWidth=2;g.strokeRect(-r,-r*1.6,r*2,r*1.7);}
    g.restore();
  }

  function projetil(g,p) {
    const k=Math.min(1,p.idade/p.dur), q=1-k;
    const x=p.x+(p.alvo.x-p.x)*k,y=p.y+(p.alvo.y-12-p.y)*k;
    const c=p.t.u.cores[2], f=p.a.forma;
    if(["fogo","sombra","agua","gelo","flor"].includes(f)) {
      for(let i=0;i<3;i++){const n=Math.max(0,k-.06-i*.035);rect(g,p.x+(p.alvo.x-p.x)*n,p.y+(p.alvo.y-12-p.y)*n,4-i,4-i,c);}
      pol(g,f==="sombra"?"#3a244c":c,[[x-8,y],[x-3,y-5],[x+4,y-6],[x+7,y],[x+2,y+6],[x-5,y+4]]);
      rect(g,x-2,y-2,4,4,"#ffedbd");
    } else if(f==="raio") {
      linha(g,[[p.x,p.y],[x-12*q,y-9],[x-5,y+6],[x,y]],c,3);
      rect(g,x-2,y-3,5,5,"#eefaff");
    } else {
      const dx=(p.alvo.x-p.x),dy=(p.alvo.y-12-p.y),l=Math.hypot(dx,dy)||1;
      linha(g,[[x-dx/l*12,y-dy/l*12],[x,y]],c,f==="sabre"?5:2);
      rect(g,x-1,y-1,3,3,"#fff0cf");
    }
  }

  function fx(g,f) {
    const t=1-f.dur/f.total, r=f.raio*(.34+t*.72);
    g.save();g.globalAlpha=Math.max(0,1-t);
    if(f.tipo==="raio" && f.ax) {
      linha(g,[[f.ax,f.ay],[f.x+(f.ax-f.x)*.64,f.y+(f.ay-f.y)*.55-11],[f.x+(f.ax-f.x)*.31,f.y+(f.ay-f.y)*.31+9],[f.x,f.y-9]],f.cor,4);
    }
    if(["corte","sabre","lamina","pena","broca","raio"].includes(f.tipo)){
      for(let i=0;i<3;i++)pol(g,i===1?"#fff5de":f.cor,[[f.x-r+i*5,f.y+6-i*3],[f.x+r*.95-i*6,f.y-r*.74+i*6],[f.x+r*.72-i*7,f.y+2+i*4]]);
    }else{
      const n=f.tipo==="evo"?13:f.tipo==="moeda"?5:8;
      for(let i=0;i<n;i++){
        const a=i/n*Math.PI*2+t*2;
        const x=f.x+Math.cos(a)*r,y=f.y-6+Math.sin(a)*r*.58;
        if(f.tipo==="sombra")pol(g,"#52305e",[[x-5,y+4],[x-1,y-9],[x+2,y-4],[x+6,y+4]]);
        else rect(g,x-2,y-2,4+(i%2)*2,4,f.cor);
      }
      if(["fogo","impacto","agua","gelo","prisma"].includes(f.tipo)){
        g.globalAlpha*=.45;
        el(g,f.x,f.y-8,r*.8,r*.44,f.cor);
      }
    }
    g.restore();
  }

  function desenhar(g,inst,cache,preview,sel) {
    const t=inst.tempo;
    g.drawImage(cache,0,0);
    for(let i=0;i<19;i++){
      const x=((i*137+t*(6+i%4))%W+W)%W,y=(i*89+t*3)%H;
      const a=.27+Math.sin(t*2+i)*.18;
      g.globalAlpha=a;rect(g,x,y,2+i%2,2,inst.mapa.cor);
    }
    g.globalAlpha=1;
    if(sel&&inst.torres.includes(sel)){
      el(g,sel.x,sel.y,sel.a.alcance,sel.a.alcance,"#9bafe419");
      g.beginPath();g.arc(sel.x,sel.y,sel.a.alcance,0,Math.PI*2);
      g.strokeStyle="#b9cae883";g.lineWidth=1.5;g.stroke();
    }
    const objetos=[...inst.monstros.map(m=>({y:m.y,m})),...inst.torres.map(u=>({y:u.y,u}))].sort((a,b)=>a.y-b.y);
    for(const p of objetos) {
      if(p.m) monstro(g,p.m,t);
      else {
        const u=p.u;
        el(g,u.x,u.y+1,16,6,"#171a2c66");
        g.save();g.translate(Math.round(u.x),Math.round(u.y));
        personagem(g,u.u,u.nivel,u.dir,u.anim/.32,t);
        g.restore();
      }
    }
    for(const p of inst.tiros)projetil(g,p);
    for(const f of inst.fx)fx(g,f);
    if(preview){
      const {x,y,u,ok}=preview;
      el(g,x,y,u.alcance,u.alcance,ok?"#a1f2c21a":"#ff94a71e");
      g.beginPath();g.arc(x,y,18,0,Math.PI*2);g.strokeStyle=ok?"#a1efbf":"#ff8ca5";g.lineWidth=3;g.stroke();
      g.globalAlpha=.64;g.save();g.translate(x,y);personagem(g,u,0,1,0,t);g.restore();g.globalAlpha=1;
    }
  }
  return {criarMapa,desenhar,painelSprite};
})();
