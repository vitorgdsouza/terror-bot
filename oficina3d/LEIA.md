# Oficina 3D: os vídeos de construção do E Se Fosse Real? (desde 27/12)
Vitor, 27/12: a sorveteria "se encaixa na mesma situação da fazenda", quer em 3D, e o estilo novo vale para os vídeos dinâmicos. Base: `claude/estilo.md` (referência 3, Fazenda) e `claude/formula-viral.md`, no Projeto. A skill que ele está criando em outro chat manda sobre este arquivo quando chegar.
- `motor.js`: WebGL2 próprio. 3D macio, contorno marrom fino e fixo, terra em corte (`mat:2` + `furos`), dia/noite, desfoque de movimento, letreiro letra a letra.
- `elenco.js`: exploradora, camela, casquinha. Personagens NOSSOS: da referência só vêm ritmo, luz e acabamento.
- `cenas/<nome>.js`: `DUR` e `quadro(t)`. Câmera em plano contínuo: chave a cada 2 a 3 s, movimento de 0,5 s, deriva no resto.
- `python3 filmar.py folha <cena> saida.jpg t1 t2...` e `python3 filmar.py video <cena> saida.mp4 [nitidez]`.
- Falta: narração, legenda palavra a palavra e o render no GitHub.

## Plano pedido pelo Vitor em 27/12, 15h53 (para 28/12)
12h17 leões vs pinguim PARTE 2 (ainda não existe: fazer) · 16h17 Fora da Chamada ep. 2 · 20h17 sorveteria 3D inteira. Touros vs pato: 29/12. Tudo precisa do ok dele, vídeo por vídeo.
Visual aprovado por ele: `claude/biblioteca-visual-esfr.md` no Projeto. Exploradora oficial: capacete laranja `#EF6A48` com farol, cabelo `#3B2238` em trança, pele `#DDA077`, macacão `#1FA39B`, mochila `#E9A13B`, luvas `#F3E7D6`, botas `#5B3F78`. Olho, sobrancelha e boca separados; troca de expressão com bounce de 0,40 s. FEITO em 27/12 (elenco.js, `cenas/_ficha.js` mostra as seis expressões).
Render inteiro: dividir em 4 a 6 máquinas do GitHub em paralelo (medido: 1,1 a 1,9 s por quadro parado, 4 a 7 s com desfoque de movimento).
