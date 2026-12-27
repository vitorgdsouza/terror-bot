# Oficina 3D: os vídeos de construção do E Se Fosse Real? (desde 27/12)
Vitor, 27/12: a sorveteria "se encaixa na mesma situação da fazenda", quer em 3D, e o estilo novo vale para os vídeos dinâmicos. Base: `claude/estilo.md` (referência 3, Fazenda) e `claude/formula-viral.md`, no Projeto. A skill que ele está criando em outro chat manda sobre este arquivo quando chegar.
- `motor.js`: WebGL2 próprio. 3D macio, contorno marrom fino e fixo, terra em corte (`mat:2` + `furos`), dia/noite, desfoque de movimento, letreiro letra a letra.
- `elenco.js`: exploradora, camela, casquinha. Personagens NOSSOS: da referência só vêm ritmo, luz e acabamento.
- `cenas/<nome>.js`: `DUR` e `quadro(t)`. Câmera em plano contínuo: chave a cada 2 a 3 s, movimento de 0,5 s, deriva no resto.
- `python3 filmar.py folha <cena> saida.jpg t1 t2...` e `python3 filmar.py video <cena> saida.mp4 [nitidez]`.
- Falta: narração, legenda palavra a palavra e o render no GitHub.
