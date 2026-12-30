
globalThis.thumbCena=async(o={})=>{const id=['tc_m','tc_v'];for(const k of id)await pede(k,0).ok;C.setTransform(1,0,0,1,0,0);C.globalAlpha=1;
 // fundo: paredes da piscina em perspectiva, plateia na borda, lâmpada
 C.fillStyle='#04080b';C.fillRect(0,0,VW,VH);const VX=1060,VY=800;
 const Y0=250;C.fillStyle=RGc(C,VX,330,1200,'#4a6a72','#1d343d','#0a151b');C.fillRect(0,Y0,VW,VY-Y0);
 C.strokeStyle='rgba(2,6,9,.55)';C.lineWidth=4;for(let x=VX-1080;x<=VX+1080;x+=90){C.beginPath();C.moveTo(x,Y0);C.lineTo(x,VY);C.stroke()}for(let y=Y0;y<=VY;y+=78){C.beginPath();C.moveTo(0,y);C.lineTo(VW,y);C.stroke()}
 for(let i=0;i<46;i++){C.fillStyle=`rgba(0,0,0,${.12+.25*rnd(i+4)})`;C.fillRect(VX-1080+Math.floor(rnd(i)*24)*90+2,Y0+Math.floor(rnd(i+50)*7)*78+2,86,74)}
 // chão molhado
 C.fillStyle=LGc(C,0,VY,0,VH,'#1b333c','#0a161c');C.fillRect(0,VY,VW,VH-VY);C.strokeStyle='rgba(2,6,9,.55)';for(let i=-26;i<=26;i++){C.beginPath();C.moveTo(VX+i*90,VY);C.lineTo(VX+i*330,VH);C.stroke()}for(const y of[822,856,908,985]){C.beginPath();C.moveTo(0,y);C.lineTo(VW,y);C.stroke()}
 C.fillStyle=RGc(C,VX,900,760,'rgba(255,206,130,.62)','rgba(255,180,90,.22)','rgba(255,170,80,0)');C.save();C.translate(0,560);C.scale(1,.38);C.fillRect(0,300,VW,1100);C.restore();
 // borda e plateia
 C.fillStyle='#0a1318';C.fillRect(0,0,VW,Y0);C.fillStyle=RGc(C,VX,140,1100,'rgba(130,160,168,.55)','rgba(40,60,70,.30)','rgba(0,0,0,0)');C.fillRect(0,0,VW,Y0);plateia(C,190,26,1.45,.52,'#0b151b');plateia(C,262,22,1.75,.74,'#04080b');C.fillStyle='#5c727a';C.fillRect(0,Y0+18,VW,14);C.fillStyle='#04080b';C.fillRect(0,Y0+32,VW,8);
 // cone de luz
 C.save();C.globalCompositeOperation='screen';C.filter='blur(26px)';const lx=VX,ly=70;for(const[w,a]of[[860,.34],[600,.30]]){C.fillStyle=LGc(C,0,ly,0,1000,`rgba(255,220,150,${a*1.5})`,`rgba(255,196,110,${a*.55})`,'rgba(255,180,90,0)');C.beginPath();C.moveTo(lx-46,ly);C.lineTo(lx+46,ly);C.lineTo(lx+w,1010);C.lineTo(lx-w,1010);C.fill()}C.filter='none';C.fillStyle=RGc(C,lx,ly+10,420,'rgba(255,244,210,1)','rgba(255,206,120,.45)','rgba(255,190,100,0)');C.fillRect(lx-420,-340,840,840);C.restore();
 C.fillStyle='#05080a';C.fillRect(lx-4,-10,8,50);C.beginPath();C.moveTo(lx-84,74);C.lineTo(lx-34,26);C.lineTo(lx+34,26);C.lineTo(lx+84,74);C.fill();C.fillStyle='#fff8df';C.beginPath();C.ellipse(lx,76,72,14,0,0,7);C.fill();
 nev(11.3,5,420,900,.55,0,'150,168,172',1.6);
 // reflexo, contorno de luz e peças
 const poeP=(k,cor,e,bl,br)=>{const m=META[k],i=IMG[k+'_00'],d=cvn(),q=d.getContext('2d');q.drawImage(i,m.x,m.y);q.globalCompositeOperation='source-in';q.fillStyle=cor;q.fillRect(0,0,VW,VH);
  C.save();C.shadowColor=cor;C.shadowBlur=bl;for(let j=0;j<20;j++){const a=j/20*6.283;C.drawImage(d,Math.cos(a)*e,Math.sin(a)*e);if(!j)C.shadowBlur=0}C.restore();C.filter=`brightness(${br}) saturate(1.18) contrast(1.05)`;C.drawImage(i,m.x,m.y);C.filter='none'};
 for(const k of id){const m=META[k],b=m.y+m.h-26;C.save();C.globalAlpha=.30;C.translate(0,b*2);C.scale(1,-1);C.filter='blur(5px)';C.drawImage(IMG[k+'_00'],m.x,m.y);C.restore();C.filter='none'}
 poeP('tc_m','#ffcf86',3,46,1.12);poeP('tc_v','#ffe9c4',4,34,1.24);
 if(o.olhos!==0){C.save();C.globalCompositeOperation='lighter';for(const[x,y]of OLHOS){C.fillStyle=RGc(C,x,y,70,'rgba(255,40,30,.95)','rgba(255,20,20,.28)','rgba(255,0,0,0)');C.fillRect(x-70,y-70,140,140)}C.restore()}
 // água levantada, poeira de luz, neblina baixa
 C.save();C.setTransform(1.5,0,0,1.5,0,0);aguas(470,665,.16,26,520,3,900);aguas(1090,675,.17,34,620,9,900);C.restore();C.setTransform(1,0,0,1,0,0);
 for(let i=0;i<70;i++){const x=VX+(rnd(i)-.5)*1300,y=140+rnd(i+7)*760,r=1.5+3.5*rnd(i+3);C.fillStyle=`rgba(255,226,170,${.15+.5*rnd(i+11)})`;C.beginPath();C.arc(x,y,r,0,7);C.fill()}
 nev(4.1,4,860,1060,.60,0,'120,140,148',1.5);C.globalAlpha=1;C.fillStyle=RGc(C,VX,520,1250,'rgba(0,0,0,0)','rgba(0,0,0,0)','rgba(0,0,0,.70)');C.fillRect(0,0,VW,VH);
 // texto de cartaz
 const t=(s,x,y,z,c1,c2)=>{C.save();C.font=z+'px AB';C.textAlign='left';C.lineJoin='round';C.shadowColor='rgba(0,0,0,.95)';C.shadowBlur=34;C.lineWidth=z*.17;C.strokeStyle='#05070a';C.strokeText(s,x,y);C.shadowBlur=0;C.strokeText(s,x,y);C.fillStyle=LGc(C,0,y-z*.75,0,y,c1,c2);C.fillText(s,x,y);C.restore()};
 if(o.txt!==0){t('NÃO',56,180,150,'#ffffff','#dfe6e6');t('CAIA',56,335,174,'#ffe08a','#f09a1c')}
 return tela.toDataURL('image/jpeg',.95).split(',')[1]};
var OLHOS=[[1142,201],[1213,170]];
