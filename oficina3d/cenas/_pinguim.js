const DUR=4;window.quadro=t=>{const i=Math.floor(t);put(G.pl,mul(TR(0,0,-20),SC(60,1,60)),'#eef4f8',{semSombra:0});
 if(i===0){no([TR(-.8,0,0)],()=>pinguim(1,{}));no([TR(.8,0,0),RY(1.57)],()=>pinguim(1,{}));no([TR(-2.6,0,-1)],()=>exploradora(1,{ex:'feliz'}))}
 else if(i===1)no([RY(.5)],()=>pinguim(1,{anda:1,asa:1}));else if(i===2)no([RY(3.14)],()=>pinguim(1,{}));else no([RY(-.6)],()=>pinguim(1.5,{pisca:1,cabY:.3}));
 pintar({cam:i===0?{e:[-.8,1.3,9],c:[-.8,.9,0],fov:.42}:{e:[0,.8,4],c:[0,.55,0],fov:.36},noite:0,T:1})};window.pronto=1;
