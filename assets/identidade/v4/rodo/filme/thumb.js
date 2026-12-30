// Peças só da thumb (1920x1080)
const thb=(id,cam,g,luz='n')=>{PC[id]={T:1,n:1,cam,luz,tipo:'fala',g}};
thb('th_m',[[-.45,1.30,3.6],[.02,2.02,0],.60],()=>P('muralha',mk(MB,{quad:1.12,tor:.42,gira:-.10,cab:[.02,-.42,.08],me:[-.70,.10,.70],md:[.70,1.12,.62],he:[-1,-.6,.1],hd:[1,-.3,-.2],escL:1.35}),-.10));
thb('th_v',[[0,1.75,3.1],[0,1.72,0],.60],()=>P('voce',mk(VL,{tor:.02,cab:[-.20,.02,.06],oy:.75,ox:.7,sob:'triste',boca:'dentes',olho:1.15,me:[-.22,.42,.46],md:[.34,.48,.44]}),.50),'h');
