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
# dia a dia
OF.update({
 "d_voce": ("no([RY(-.14)],()=>P_R('voce_dia',{quad:1.0,sob:'torta',boca:'linha',olho:.86,me:[-.44,.0,.14],fe:1,md:[.30,.18,.34],hd:[1,-.4,-.2],fd:1,maoD:()=>no([TR(-.06,.03,.05),RY(-.10),RZ(.16)],caderno),cab:[.05,.12,.05],pe:[-.20,.09,.10],pd:[.21,.09,-.06]}))", *_F),
 "d_rei": ("no([RY(.16)],()=>P_R('rei_dia',{quad:1.05,semToalha:1,sob:'calma',boca:'torto',olho:.56,me:[-.28,.03,.12],he:[-1,.1,-.3],fe:1,md:[.40,.50,.34],hd:[.7,-1,0],fd:1,maoD:()=>no([TR(0,.03,.03)],cafe),cab:[-.10,-.12,.05],pe:[-.18,.09,.08],pd:[.24,.09,-.04]}))", *_F),
 "d_muralha": ("no([RY(-.06)],()=>P_R('muralha_dia',{quad:1.06,sob:'triste',boca:'riso',lagrima:0,me:[-.15,.26,.56],md:[.15,.26,.56],he:[-1,-.4,0],hd:[1,-.4,0],fe:1,fd:1,maoD:()=>no([TR(-.12,.10,.06),SC(1.25,1.25,1.25)],vasinho),cab:[.10,.0,.08],pe:[-.30,.11,.06],pd:[.30,.11,-.02]}))", *_F),
 "d_gongo": ("no([RY(-.10)],()=>P_R('gongo_dia',{quad:.95,sob:'alta',boca:'riso',me:[-.25,.04,.12],he:[-1,.1,-.3],fe:1,md:[.42,.92,.14],hd:[1,-.4,0],cab:[-.05,.08,.12],lado:.05,pe:[-.20,.09,.04],pd:[.16,.09,.12]}))", *_F),
 "d_balde": ("no([RY(.10)],()=>P_R('balde_dia',{quad:.98,sob:'triste',boca:'linha',ox:.8,me:[-.06,.22,.34],md:[.10,.32,.34],he:[-1,-.6,0],hd:[1,-.6,0],fe:1,fd:1,maoE:()=>no([TR(.05,.05,-.06),RZ(-.06)],livro),cab:[.12,.16,-.06],pe:[-.13,.09,.06],pd:[.14,.09,.02]}))", *_F),
 "d_rodo": ("no([RY(-.08)],()=>P_R('rodo_dia',{quad:1.0,sob:'triste',boca:'linha',olho:.80,md:[.34,.40,.38],hd:[.8,-1,0],fd:1,maoD:()=>no([TR(0,.02,.05)],caneca),me:[-.46,-.02,.12],fe:1,cab:[.08,.12,.05],pe:[-.19,.09,.06],pd:[.22,.09,-.02]}))", *_F),
 "d_risco": ("no([RY(.06)],()=>P_R('risco_dia',{quad:.96,sob:'alta',boca:'riso',me:[-.36,.62,.36],md:[.36,.56,.40],he:[-.8,-1,0],hd:[.8,-1,0],fe:1,fd:1,maoE:manopla,maoD:manopla,cab:[-.04,-.06,-.08],pe:[-.24,.09,.14],pd:[.26,.09,-.12]}))", *_F),
})
# Muralha guarda-costas e Gancho (o antigo parceiro do Rodo)
OF.update({
 "r_muralha": ("no([RY(-.08)],()=>P_R('muralha',{quad:1.06,sob:'brava',boca:'serio',olho:.78,lagrima:0,me:[-.72,.10,.30],md:[.72,.10,.30],cab:[.10,.06,.0],pe:[-.36,.11,.08],pd:[.36,.11,-.02]}))", *_F),
 "r_gancho": ("no([RY(.14)],()=>P_R('gancho',{quad:1.05,sob:'torta',boca:'torto',olho:.62,me:[-.46,.02,.10],fe:1,md:[.10,.34,.40],hd:[1,-.5,0],fd:1,cab:[.10,-.18,.05],pe:[-.17,.09,.08],pd:[.19,.09,-.04]}))", *_F),
 "d_gancho": ("no([RY(-.12)],()=>P_R('gancho_dia',{quad:1.03,sob:'alta',boca:'riso',olho:.74,me:[-.29,.04,.12],he:[-1,.1,-.3],fe:1,md:[.42,.62,.34],hd:[.8,-1,0],cab:[-.04,.12,-.06],pe:[-.19,.09,.08],pd:[.21,.09,-.04]}))", *_F),
})
OF.update({
 "r_muralha": ("no([RY(-.05)],()=>P_R('muralha',{quad:1.12,tor:.10,me:[-.86,.06,.40],md:[.86,.06,.40],fe:1,fd:1,cab:[.12,.05,.0],pe:[-.42,.12,.10],pd:[.42,.12,-.02]}))", *_F),
 "d_muralha": ("no([RY(-.05)],()=>P_R('muralha_dia',{quad:1.12,tor:.04,me:[-.10,.06,.62],md:[.10,.02,.60],he:[-1,-.3,0],hd:[1,-.3,0],fe:1,fd:1,cab:[.08,.05,.0],pe:[-.36,.12,.08],pd:[.36,.12,0]}))", *_F),
})
_H = ([0, 1.55, 9.6], [0, 1.45, 0], .36)  # câmera um pouco mais longe: Rei e Gancho são mais altos
for _n in ("r_voce", "r_muralha", "d_muralha", "r_rodo", "r_risco", "r_gongo", "r_balde", "d_voce", "d_rodo", "d_risco", "d_gongo", "d_balde"): OF[_n] = (OF[_n][0], *_H)
OF.update({
 "r_rei": ("no([RY(.10)],()=>P_R('rei',{quad:1.24,me:[-.62,.08,.30],md:[.62,.08,.30],cab:[.12,-.06,-.07],pe:[-.24,.09,.08],pd:[.26,.09,-.04]}))", *_H),
 "d_rei": ("no([RY(.10)],()=>P_R('rei_dia',{quad:1.24,me:[-.52,.0,.22],fe:1,md:[.24,.42,.44],hd:[1,-.8,0],fd:1,cab:[.10,-.08,-.08],pe:[-.20,.09,.08],pd:[.26,.09,-.04]}))", *_H),
 "r_gancho": ("no([RY(.08)],()=>P_R('gancho',{quad:1.38,me:[-.60,.02,.20],fe:1,md:[.16,.44,.46],hd:[1,-.6,0],fd:1,cab:[.16,-.05,.05],pe:[-.18,.09,.08],pd:[.20,.09,-.04]}))", *_H),
 "d_gancho": ("no([RY(-.08)],()=>P_R('gancho_dia',{quad:1.38,me:[-.09,.12,.48],md:[.09,.16,.48],he:[-1,-.4,0],hd:[1,-.4,0],fe:1,fd:1,cab:[.10,.08,.07],pe:[-.17,.09,.08],pd:[.19,.09,-.02]}))", *_H),
})
# tom sério (29/12 20h16) e poses de cena
OF.update({
 "r_gongo": ("no([RY(-.08)],()=>P_R('gongo',{quad:.96,sob:'brava',boca:'serio',olho:.80,me:[-.42,.36,.30],md:[.46,.10,.16],fe:1,fd:1,maoE:sino,maoD:()=>no([RZ(-.35)],marreta),cab:[.05,.06,.04],pe:[-.18,.09,.08],pd:[.20,.09,-.06]}))", *_H),
 "r_balde": ("no([RY(.05)],()=>P_R('balde',{quad:1.02,ox:-.4,me:[-.44,.0,.12],fe:1,md:[.40,.40,.34],hd:[.6,-1,0],fd:1,maoD:()=>no([TR(0,.05,.03),RY(.6)],megafone),cab:[.14,-.06,.05],pe:[-.18,.09,.06],pd:[.20,.09,-.02]}))", *_H),
 "d_gongo": ("no([RY(-.10)],()=>P_R('gongo_dia',{quad:.95,sob:'brava',boca:'linha',olho:.82,me:[-.40,-.02,.10],fe:1,md:[.38,.0,.14],fd:1,cab:[.04,.10,.03],pe:[-.18,.09,.04],pd:[.18,.09,.04]}))", *_H),
 "r_risco": ("no([RY(.10)],()=>P_R('risco',{quad:1.0,sob:'calma',boca:'torto',olho:.74,me:[-.27,.04,.20],he:[-1,.1,-.3],fe:1,md:[.42,.10,.24],fd:1,maoD:()=>no([TR(0,.05,.03),RZ(-.10)],lata),cab:[.02,-.10,-.06],pe:[-.20,.09,.08],pd:[.20,.09,-.10]}))", *_H),
 "c_voce_costas": ("no([RY(2.86)],()=>P_R('voce_dia',{quad:1.0,me:[-.40,-.02,.06],md:[.40,-.02,.06],fe:1,fd:1,cab:[-.22,0,0],pe:[-.18,.09,.04],pd:[.18,.09,.0]}))", *_H),
 "c_voce_luta": ("no([RY(2.55)],()=>P_R('voce',{quad:.95,me:[-.24,.44,.44],md:[.26,.38,.36],he:[-.8,-1,.1],hd:[.7,-1,0],cab:[-.08,0,0],pe:[-.20,.09,.28],pd:[.24,.11,-.28]}))", *_H),
 "c_rodo": ("no([RY(.75)],()=>P_R('rodo',{quad:.97,tor:.22,sob:'triste',boca:'linha',olho:.62,toalha:1,me:[-.10,.10,.46],md:[.16,.42,.40],fe:1,fd:1,maoD:()=>no([TR(-.02,-.02,.06),RX(-.50),RZ(-.10)],()=>rodoObj(2.0)),cab:[.26,-.10,.04],pe:[-.16,.09,.22],pd:[.20,.09,-.24]}))", *_H),
})
