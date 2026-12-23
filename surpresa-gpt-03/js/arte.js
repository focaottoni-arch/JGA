"use strict";

const ARTE = (() => {
  const X = 20, Y = 15, CW = 40, CH = 32;
  const paletas = [
    ["#26334a","#455469","#424a55","#68756c","#354753","#465c60","#293e4a","#7bbcaa"],
    ["#213a46","#3c5a57","#42615d","#698371","#3c625e","#447270","#293e4c","#76b8b5"],
    ["#2b2b43","#4d445a","#4f4359","#82616c","#534b67","#665677","#252b44","#c59bad"],
    ["#34414e","#545d65","#5b5961","#87918b","#626a74","#6c7d82","#364756","#f0c488"],
    ["#243047","#464663","#4f4d64","#776b8a","#444861","#545a79","#283149","#b3dbcc"]
  ];
  const dx = [0,1,0,-1], dy = [-1,0,1,0];
  const pos = (x,y) => [X+x*CW,Y+y*CH];
  const centro = (x,y) => [X+x*CW+CW/2,Y+y*CH+CH/2];
  const arred = Math.round;
  function caixa(g,x,y,w,h,cor) { g.fillStyle=cor;g.fillRect(arred(x),arred(y),w,h); }

  function figura(g,x,y,estilo,tons) {
    const [,,solo,linha,grama,folha,sombra,luz] = tons;
    if (estilo===0 || estilo===4) {
      caixa(g,x-8,y+7,19,3,sombra);
      caixa(g,x-2,y+5,4,6,solo);
      caixa(g,x-7,y-1,14,8,grama);
      caixa(g,x-5,y-5,10,9,folha);
      caixa(g,x-2,y-7,4,2,folha);
      caixa(g,x-4,y-3,3,2,linha);
      caixa(g,x+3,y+3,3,2,sombra);
    } else if (estilo===1 || estilo===2) {
      caixa(g,x-12,y+8,24,4,sombra);
      caixa(g,x-9,y-1,18,11,solo);
      caixa(g,x-11,y-3,22,4,folha);
      caixa(g,x-8,y-7,16,4,linha);
      caixa(g,x-5,y-10,10,3,folha);
      caixa(g,x-7,y+2,3,4,luz);
      caixa(g,x+4,y+2,2,4,luz);
      caixa(g,x-2,y+4,4,6,sombra);
    } else {
      caixa(g,x-13,y-6,26,12,sombra);
      caixa(g,x-10,y-8,21,12,grama);
      caixa(g,x-7,y-1,6,1,luz);
      caixa(g,x+2,y+1,6,1,folha);
      caixa(g,x-6,y-5,9,1,folha);
    }
  }

  function preparar(mapa,fase) {
    const fundo=document.createElement("canvas");
    fundo.width=320;fundo.height=190;
    const g=fundo.getContext("2d");
    const t=paletas[fase.cor];
    caixa(g,0,0,320,190,t[0]);
    for(let x=2;x<319;x+=8) {
      caixa(g,x,6,4,1,t[1]);caixa(g,x,182,4,1,t[1]);
      caixa(g,x,8,1,1,t[2]);
    }
    for(let y=10;y<=176;y+=9) {
      caixa(g,8,y,5,1,t[1]);caixa(g,308,y,5,1,t[1]);
    }
    for(let y=0;y<AURORA.linhas;y++) for(let x=0;x<AURORA.colunas;x++) {
      const n=AURORA.chave(x,y), [cx,cy]=pos(x,y);
      caixa(g,cx,cy,CW,CH,t[6]);
      caixa(g,cx+1,cy+1,CW-2,CH-2,mapa[n]?t[2]:t[4]);
      caixa(g,cx+2,cy+2,CW-4,1,mapa[n]?t[1]:t[5]);
      for(let i=0;i<8;i++) {
        const ix=(n*19+i*13)%35+2, iy=(n*11+i*7)%27+2;
        caixa(g,cx+ix,cy+iy,2,1,i%3===0?t[1]:t[6]);
      }
      if(!mapa[n]) figura(g,cx+20,cy+16,(x*11+y*7+fase.cor*3)%5,t);
    }
    return fundo;
  }

  function encosto(g,x,y,d,aceso) {
    const l=d%2?CW/2:CH/2;
    for(let i=5;i<l+2;i+=6) {
      const a=x+dx[d]*i,b=y+dy[d]*i;
      caixa(g,a-(d%2?1:6),b-(d%2?6:1),d%2?2:12,d%2?12:2,aceso?"#826758":"#4e3e4c");
    }
  }

  function trilho(g,x,y,item,aceso) {
    const [cx,cy]=centro(x,y);
    const cor=aceso?"#f5d096":"#ac9da7";
    for(let d=0;d<4;d++) if(item.mask&(1<<d)) encosto(g,cx,cy,d,aceso);
    const percorrer = (d,desloc,col) => {
      const a=cx+(d%2?0:desloc),b=cy+(d%2?desloc:0);
      const w=d%2?CW/2+1:1,h=d%2?1:CH/2+1;
      caixa(g,a-(d===3?w-1:0),b-(d===0?h-1:0),w,h,col);
    };
    for(let d=0;d<4;d++) if(item.mask&(1<<d)) {
      percorrer(d,-4,cor);percorrer(d,4,cor);
    }
    caixa(g,cx-4,cy-4,9,9,cor);
    caixa(g,cx-3,cy-3,7,7,aceso?"#775b59":"#564656");
    caixa(g,cx-2,cy-2,5,5,item.fixo?"#6b5b6a":"#987581");
    if(item.tipo==="ponte") {
      caixa(g,cx-8,cy-7,17,3,"#33485b");
      caixa(g,cx-8,cy+5,17,3,"#33485b");
      caixa(g,cx-8,cy-5,17,1,"#a7cbd0");
      caixa(g,cx-8,cy+4,17,1,"#a7cbd0");
    }
    if(item.tipo==="estacao") {
      caixa(g,cx-10,cy-15,20,9,"#342638");
      caixa(g,cx-8,cy-14,16,6,aceso?"#caffb9":"#79baa6");
      caixa(g,cx-5,cy-12,10,2,"#344d55");
      caixa(g,cx-6,cy-6,2,3,"#3c3447");
      caixa(g,cx+5,cy-6,2,3,"#3c3447");
    }
    if(item.tipo==="saida" || item.tipo==="chegada") {
      const inicio=item.tipo==="saida";
      const col=inicio?"#7ae7ad":"#ffb984";
      caixa(g,cx-10,cy-10,20,20,"#3c354a");
      caixa(g,cx-9,cy-9,18,18,col);
      caixa(g,cx-7,cy-7,14,14,inicio?"#2d6672":"#875969");
      if(inicio) {
        caixa(g,cx-4,cy-3,3,7,col);caixa(g,cx-1,cy-2,2,5,col);caixa(g,cx+1,cy-1,2,3,col);
      } else {
        caixa(g,cx-4,cy-4,8,8,col);caixa(g,cx,cy-4,4,4,"#744b64");caixa(g,cx-4,cy,4,4,"#744b64");
      }
    }
  }

  function trem(g, x,y,dxT,dyT,dt) {
    const [px,py]=centro(x,y);
    g.save();
    g.translate(arred(px),arred(py));
    g.rotate(Math.abs(dxT) > .01 ? (dxT>0?0:Math.PI) : dyT>0?Math.PI/2:-Math.PI/2);
    caixa(g,-12,5,25,3,"#282237");
    caixa(g,-12,-5,24,10,"#3a2b45");
    caixa(g,-11,-4,21,8,"#f6c281");
    caixa(g,-12,-4,7,8,"#d96b6f");
    caixa(g,-9,-5,4,2,"#fdd3ad");
    caixa(g,2,-3,6,6,"#4b7e88");
    caixa(g,3,-2,3,3,"#a4efca");
    caixa(g,9,-2,3,4,"#fff5bf");
    caixa(g,-9,4,4,2,"#372a42");
    caixa(g,4,4,4,2,"#372a42");
    for(let i=0;i<3;i++) {
      const p=(dt*10+i*4)%12;
      g.globalAlpha=(12-p)/16;caixa(g,-14-p,-2-i%2,2,2,"#fff0c0");
    }
    g.restore();
  }
  return { X,Y,CW,CH,pos,centro,caixa,preparar,trilho,trem };
})();
