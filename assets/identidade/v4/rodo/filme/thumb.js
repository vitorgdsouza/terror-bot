// Peças só da thumb (1920x1080)
const thb=(id,cam,g,luz='n')=>{PC[id]={T:1,n:1,cam,luz,tipo:'fala',g}};
thb('th_m',[[-.45,1.30,3.6],[.02,2.02,0],.60],()=>P('muralha',mk(MB,{quad:1.12,tor:.42,gira:-.10,cab:[.02,-.42,.08],me:[-.70,.10,.70],md:[.70,1.12,.62],he:[-1,-.6,.1],hd:[1,-.3,-.2],escL:1.35}),-.10));
thb('th_v',[[0,1.75,3.1],[0,1.72,0],.60],()=>P('voce',mk(VL,{tor:.02,cab:[-.20,.02,.06],oy:.75,ox:.7,sob:'triste',boca:'dentes',olho:1.15,me:[-.22,.42,.46],md:[.34,.48,.44]}),.50),'h');
// versão de cinema: o ringue, os dois em guarda, câmera quase no chão
const CTH=[[.05,.42,6.0],[.05,1.42,0],.60];
thb('tc_m',CTH,()=>P('muralha',mk(MB,{quad:1.04,tor:.30,gira:-.10,cab:[.12,.10,.04],me:[-.34,.44,.80],md:[.98,.96,-.05],he:[-1,-.6,.1],hd:[1,-.3,-.6],pe:[-.46,.12,.50],pd:[.50,.12,-.42],escL:1.15}),-.72,1.30,-.15,[SC(1.30,1.30,1.30)]));
thb('tc_v',CTH,()=>P('voce',mk(VL,{quad:.80,tor:.20,gira:.05,cab:[-.20,-.20,0],oy:.5,ox:.8,sob:'brava',boca:'dentes',olho:1.05,me:[-.16,.56,.66],md:[.40,.50,.34],he:[-1,-.8,.1],hd:[1,-.8,0],pe:[-.30,.09,.52],pd:[.34,.11,-.50]}),.74,-.98,.75),'h');
