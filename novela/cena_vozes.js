// Apresentação das vozes: cada personagem fala a sua fala no corredor. A boca segue o volume da voz (vozes_dados.js).
const NOME={binho:'BINHO',re:'RÊ',pudim:'PUDIM',gi:'GI',zero:'ZERO',teo:'TÉO',lua:'LUA'};
const JEITO={ // u = 0..1 da fala, a = volume, s = segundos
 binho:(u,a,s)=>({F:{hum:u<.3?'bravo':u<.6?'medo':'susto',ox:Math.sin(s*2.3)>0?.7:-.7},vx:.35*Math.sin(s*2.3),br:[-.5-.3*a,-1.5-.7*a,.5+.3*a,1.5+.7*a],ml:'aberta',mr:'aberta',inc:.05*Math.sin(s*9)*a}),
 re:(u,a,s)=>({F:{hum:u>.62?'desconfia':'serio',ox:u>.62?Math.sin(s*1.2)*.8:0},vx:.18,br:[-.25,-.1,.5,2.0+.1*a],ml:'punho',mr:'punho',obj:{r:{f:prancheta}},inc:u>.75?.07:0}),
 pudim:(u,a,s)=>({F:{hum:u>.86?'susto':u>.5?'feliz':'normal',oy:u>.45?.5:0,ox:.2},vx:.22,br:[-.4,-.2,mix(.3,.8,suave((u-.35)/.1)),mix(.5,1.9,suave((u-.35)/.1))],ml:'aberta',mr:'aberta',obj:u<.8?{r:{f:lanche}}:undefined,cab:.05*Math.sin(s*1.6)}),
 gi:(u,a,s)=>({F:{hum:u>.5&&u<.7?'desconfia':'feliz',ox:.6},vx:.45,br:[-.5-.5*a,-2.1-.4*a,1.0,2.45],ml:'aberta',mr:'punho',obj:{r:{f:celular}},cab:.1*Math.sin(s*3),inc:.05*Math.sin(s*3)}),
 zero:(u,a,s)=>({F:{hum:'sono',ox:u>.7?.8:0},vx:u>.7?.4:.1,br:[-.35,.35,.35,-.35],ml:'bolso',mr:'bolso',inc:-.05}),
 teo:(u,a,s)=>u<.68?({F:{hum:'rindo'},vx:.4*Math.sin(s*4),br:[-1-.5*a,-2.2-.4*Math.sin(s*9),1+.5*a,2.2+.4*Math.sin(s*9)],ml:'aberta',mr:'aberta',inc:.08*Math.sin(s*6)}):({F:{hum:'medo',ox:Math.sin(s*2)},vx:.5*Math.sin(s*2),br:[-.3,-1.1,.3,1.1],ml:'punho',mr:'punho'}),
 lua:(u,a,s)=>({F:{hum:u>.6?'serio':'normal',ox:0},vx:.12*(1-u),br:[-.2,.9,.2,-.9],ml:'punho',mr:'punho',obj:{r:{f:caderno}},cab:-.05})};
function quadro(t){let k=VOZ.findIndex(v=>t<v.t+v.d);if(k<0)k=VOZ.length-1;const v=VOZ[k],s=t-v.t,u=clamp(s/v.d),i=Math.floor(s*24),e=v.e,a=((e[i]||0)*2+(e[i-1]||0)+(e[i+1]||0))/4;
 g.setTransform(1,0,0,1,0,0);g.fillStyle='#05060f';g.fillRect(0,0,W,H);
 const X=760+k*1500,al=ELENCO[v.id].alt,z=mix(1.45,2.05,suave(u*1.1)),cx=X+mix(-50,20,suave(u)),cy=mix(-330,-455,suave(u*1.1))*al,luz=v.id==='lua'||(v.id==='teo'&&u>.7)?.45:1;
 camera(cx,cy,z,mix(.025,-.01,u),()=>{corredor(cx,cy,z,t,luz);const J=JEITO[v.id](u,a,s);
  const F=a>.06?{...J.F,boca:'fala',fala:a}:J.F;
  boneco(v.id,{x:X,y:60-a*5,sw:Math.sin(t*2)*.07+a*.05,...J,cab:(J.cab||0)+a*.05*Math.sin(s*7),F,frente:v.id==='binho'?cracha:undefined},t);poeira(t,cx,cy)});vig(.5);
 const en=salta(s/.5);no(W/2,1560,en,0,()=>{g.font='900 118px "Archivo Black","Arial Black","DejaVu Sans",sans-serif';g.textAlign='center';g.lineJoin='round';g.lineWidth=26;g.strokeStyle='#0a0c1c';g.strokeText(NOME[v.id],0,0);g.fillStyle='#fff6d8';g.fillText(NOME[v.id],0,0)});
}
