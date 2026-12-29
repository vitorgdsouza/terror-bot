# Poses do elenco do "Rodo". Mesma câmera para a ficha (r_*): a altura relativa é real.
_F = ([0, 1.45, 8.6], [0, 1.30, 0], .36)
OF.update({
 "r_voce": ("no([RY(-.32)],()=>P_R('voce',{quad:.93,sob:'brava',boca:'serio',olho:.84,me:[-.16,.58,.44],md:[.20,.52,.30],he:[-.8,-1,.1],hd:[.7,-1,0],gira:.22,tor:.08,cab:[.08,-.10,.04],pe:[-.30,.09,.30],pd:[.30,.12,-.30],cd:.03,oy:.3}))", *_F),
 "r_rei": ("no([RY(.18)],()=>P_R('rei',{quad:1.05,sob:'calma',boca:'torto',olho:.56,me:[-.42,.02,.16],md:[.40,.0,.20],cab:[-.10,.10,-.05],pe:[-.20,.09,.04],pd:[.24,.09,-.04]}))", *_F),
 "r_rodo": ("no([RY(-.12)],()=>P_R('rodo',{quad:1.0,sob:'triste',boca:'linha',olho:.80,toalha:1,md:[.52,.34,.34],me:[-.44,-.02,.14],fe:1,fd:1,maoD:()=>no([TR(0,-.18,0),RX(-0),RZ(-.02)],()=>rodoObj(1.95)),cab:[.06,.14,.05],pe:[-.18,.09,.10],pd:[.24,.09,-.06],lado:.03}))", *_F),
 "r_risco": ("no([RY(.10)],()=>P_R('risco',{quad:1.0,sob:'alta',boca:'riso',me:[-.27,.04,.20],he:[-1,.1,-.3],fe:1,md:[.44,.62,.30],hd:[.6,-1,0],fd:1,maoD:()=>no([TR(0,.05,.03),RZ(-.15)],lata),cab:[-.06,-.08,-.10],lado:-.04,pe:[-.22,.09,.08],pd:[.22,.09,-.10]}))", *_F),
 "r_gongo": ("no([RY(-.08)],()=>P_R('gongo',{quad:.94,sob:'alta',boca:'riso',me:[-.36,.50,.32],md:[.40,.62,.22],fe:1,fd:1,maoE:()=>no([RZ(.55),RX(.0)],frigideira),maoD:()=>no([RZ(.35)],colher),cab:[-.04,.06,.10],pe:[-.18,.09,.08],pd:[.20,.13,-.12]}))", *_F),
 "r_balde": ("no([RY(.05)],()=>P_R('balde',{quad:1.0,ox:-.4,me:[-.50,.98,.10],md:[.52,.50,.34],hd:[.6,-1,0],fd:1,maoD:()=>no([TR(0,.06,.04),RY(.9)],megafone),cab:[-.05,-.10,.08],lado:.04,pe:[-.20,.09,.06],pd:[.22,.09,-.02]}))", *_F),
 "r_muralha": ("no([RY(-.10)],()=>P_R('muralha',{quad:1.06,sob:'triste',boca:'choro',me:[-.74,.02,.24],md:[.74,.02,.24],cab:[.06,.10,.06],pe:[-.32,.11,.06],pd:[.32,.11,-.02]}))", *_F),
})
