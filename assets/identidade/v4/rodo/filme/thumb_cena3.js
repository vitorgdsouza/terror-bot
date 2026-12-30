globalThis.thumbCena=async(o={})=>{o={...o,...(globalThis.OPC||{})};const id=['td_m','td_v'];for(const k of id)await pede(k,0).ok;C.setTransform(1,0,0,1,0,0);C.globalAlpha=1;
 azulejo(C,0,0,VW,VH,120,'#24414c','#13252d');C.fillStyle=RGc(C,960,330,1150,'rgba(255,200,120,.62)','rgba(190,120,60,.20)','rgba(0,0,0,.30)');C.fillRect(0,0,VW,VH);
 // pixações dos dois lados, de tinta clara e viva
 const px=(t,x,y,w,h,e,c,r)=>{C.save();C.translate(x,y);C.rotate(r);C.shadowColor='rgba(0,0,0,.8)';C.shadowBlur=16;pixoEm(C,t,0,0,w,h,e*1.7,'#070a0d');C.shadowBlur=0;pixoEm(C,t,0,0,w,h,e,c);C.restore()};
 C.miterLimit=3;if(o.v==='nomes'){px('RODO',34,84,112,200,33,'#f6f1e4',-.04);px('RISCO',1292,56,88,200,31,'#ffb51e',.04)}
 else{px('NAO',38,104,146,186,35,'#f6f1e4',-.05);C.save();C.translate(38,104);C.rotate(-.05);C.miterLimit=3;for(const[e,c]of[[54,'#070a0d'],[31,'#f6f1e4']]){C.strokeStyle=c;C.lineWidth=e;C.lineJoin='miter';C.beginPath();C.moveTo(206,-28);C.lineTo(244,-56);C.lineTo(288,-30);C.lineTo(328,-58);C.stroke()}C.restore();px('CAIA',1326,62,108,200,34,'#ffb51e',.05)}
 const put=(k,x,y,s,cor,e,bl,br,pre)=>{const m=META[k],i=IMG[k+'_00'],X=x+(m.x-960)*s,Y=y+(m.y-540)*s,w=m.w*s,h=m.h*s,d=cvn(),q=d.getContext('2d');q.drawImage(i,X,Y,w,h);q.globalCompositeOperation='source-in';q.fillStyle=cor;q.fillRect(0,0,VW,VH);
  C.save();C.shadowColor=pre||cor;C.shadowBlur=bl;for(let j=0;j<24;j++){const a=j/24*6.283;C.drawImage(d,Math.cos(a)*e,Math.sin(a)*e);if(!j)C.shadowBlur=0}C.restore();C.filter=`brightness(${br}) saturate(1.2) contrast(1.05)`;C.drawImage(i,X,Y,w,h);C.filter='none'};
 put('td_m',...(o.M||[960,540,1.0]),'#ffcf86',5,60,1.12);
 C.save();C.globalCompositeOperation='lighter';for(const[x,y]of(o.O||[])){C.fillStyle=RGc(C,x,y,90,'rgba(255,40,30,.95)','rgba(255,20,20,.28)','rgba(255,0,0,0)');C.fillRect(x-90,y-90,180,180)}C.restore();
 C.fillStyle=LGc(C,0,430,0,VH,'rgba(4,8,12,0)','rgba(4,8,12,.62)');C.fillRect(0,430,VW,650);
 put('td_v',...(o.V||[960,700,1.0]),'#ffffff',8,46,1.16,'rgba(0,0,0,.9)');
 nev(4.1,4,900,1080,.35,0,'120,140,148',1.5);C.fillStyle=RGc(C,960,520,1300,'rgba(0,0,0,0)','rgba(0,0,0,0)','rgba(0,0,0,.55)');C.fillRect(0,0,VW,VH);return tela.toDataURL('image/jpeg',.95).split(',')[1]};
