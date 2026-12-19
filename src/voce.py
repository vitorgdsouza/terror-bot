"""Formato "voce": terror minimalista em segunda pessoa, no ritmo dos vídeos que estão indo bem no TikTok.

Visual de 2 ou 3 cores (fundo + figuras chapadas + um destaque), uma imagem nova a cada frase, tudo se mexendo,
interface de celular e relógio na tela, e regras ("REGRA 1") falando com VOCÊ. Não precisa de ilustração:
tudo é desenhado em código. A legenda é grande, com 1 a 3 palavras, e a palavra forte em cor (montagem.py).

Roteiro: "formato": "voce", "paleta": noite | sangue | papel, "hora": "03:14" (relógio do canto, que anda com o vídeo),
         "parte": "PARTE 1" (selo no alto, opcional)
Cena: {"narracao": "...", "quadro": "<tipo>", ...}
  ligacao      celular tocando; "nome" (quem liga, ex.: "VOCÊ", "MÃE"), "estado": tocando | atendida | recusada
  chat         conversa aparecendo; "msgs": [["ele", "abre a porta"], ["voce", "quem é?"]], "nome" no topo
  relogio      relógio grande; "hora": "03:16", "vira": "03:17" (vira no meio da cena, em vermelho)
  andares      prédio em corte; "andares": 12, "voce": 11, "de": 1, "ate": 11 (algo subindo andar por andar)
  mapa         ruas vistas de cima; um ponto vem até VOCÊ; "eta": "12:00" (contagem regressiva), "rotulo": "VIATURA"
  regra        cartão "REGRA n"; "n": 1, "texto": "não abra" (escrita de máquina)
  porta        porta de frente com olho mágico; "luz": true (luz por baixo), "pes": true (sombra de pés),
               "batendo": true (a porta treme), "aberta": true (fresta preta)
  olho_magico  a visão pelo olho mágico; "figura": pessoa | oco | ninguem, "vapor": true (sai vapor da boca),
               "embaca": true (o vidro embaça), "geada": true (geada no cabelo; "derrete": true ela some)
  silhueta     você no cômodo; "acao": parado | andando | tremendo | escondido, "outra": true (outra figura no canto)
  texto        palavras grandes no meio, escrita de máquina; "texto": "NÃO ATENDA" ("|" quebra a linha)
  preto        tela preta
Ciência (paleta "ciencia", canal E Se Fosse Real?):
  planeta      a Terra girando no espaço; "eixo": true (mostra o eixo), "balanca": true (eixo bamboleando), "lua": false, "some_lua": true, "para": true (rotação freia), "vento": true, "ponto" (ponto pulsando), "seta" (seta empurrando para baixo), "rotulo"
  terra_corte  a Terra em corte com o buraco; "de"/"ate" (0 a 1: posição de quem cai), "rotulo" (ex.: "5.400 °C")
  espaco       astronauta flutuando; "sem_capacete": true, "segundos": 15 (contagem regressiva)
  numero       número grande contando; "de", "ate", "antes" (ex.: "QUASE"), "ano": true (sem ponto de milhar), "unidade" (km/h), "rotulo"
  comparar     barras crescendo; "itens": [["Furacão", 300], ["Sem rotação", 1670]], "unidade": "km/h", "numeros": false (só as barras)
  multidao     multidão em fileiras pulando; "pulando": false, "ondas" (som se espalhando), "celulares" (+ "sem_sinal"), "andando", "transito" (estrada lotada de carros), "rotulo"
  sol          o Sol e a Terra em órbita; "apaga", "apagado", "onda" (a última luz indo até a Terra), "tangente" (a Terra sai em linha reta), "so_terra" + "congela" (a Terra virando gelo), "rotulo"
  buraco_negro buraco negro com disco de gás; "de"/"ate" (0 longe, 1 na borda: astronauta caindo), "congela" (parece parar na borda, avermelhando), "atravessa", "dentro" (o céu vira um círculo que encolhe), "estica" (espaguetificação; com "pequeno": true estica antes da borda), "rotulo"
  aneis        a Terra com anel; "asteroide", "quebra", "forma" (o anel se fecha), "faixa" + "crateras" (faixa de 30° do equador), "cai", "sombra", "gelo", "some", "ceu" (arco no céu visto do chão), "rotulo"
  astro        qualquer planeta no visual novo; "nome", "com" (outro planeta ao lado), "zoom", "nave", "brilho" (calor), "rotulo"
  pouso        o você no chão de um planeta (igual ao vídeo longo); "nome" (mercurio, venus, marte, terra, lua), "efeitos" (calor, frio, pressao, vento, poeira, noite, sol_nasce), "traje" (0 a 1), "pose"
  perfuracao   poço de sondagem em corte; "de"/"ate" (metros), "medidor": false, "termometro": [de, ate] °C, "calor", "treme", "fosseis", "agua", "lama"; modos "boca" (+ "medida"), "perfil" (você ao lado do poço), "planeta" (a marca minúscula na Terra em corte), "rotulo"
  impacto      o asteroide dos dinossauros; "espaco" (+ "de"/"ate", "impacto"); paisagem com dinossauros e você: "bola", "plumas", "vento", "tsunami", "fogo", "escuro", "frio", "vazio", "ave", "voce": false, "rotulo"
  mergulho     submarino descendo; "de"/"ate" (metros no medidor), "luz", "peixe", "pressao", "fonte" (fonte de calor no fundo), "escala": true (mar em corte com o Everest dentro), "medidor": false, "rotulo"
  apophis      o asteroide que passa em 2029; vista em escala com o anel dos satélites ("de"/"ate", "orbita", "espreme", "medida", "mira"); modos "perto", "data", "tamanho", "risco" (+ "recorde", "valor"), "ceu" (+ "gente"), "mapa"
  estrela      Betelgeuse em Órion ("linhas", "destaca", "explode", "brilha", "apaga", "lua"); modos "tamanho", "neutrinos", "supernova", "dia", "sombra", "longe", "meses" (+ "ate")
  oceano       descida pelas camadas do mar ("de"/"ate" em metros; "peixes", "lulas", "brilho", "cachalote", "paredes", "peixe_caracol", "fundo", "nome_zona": false); modo "zonas" (o mar em corte)
  solar        tempestade solar; o Sol solta a nuvem até a Terra ("de"/"ate", "choque"); modos "telegrafo" ("faiscas", "fogo", "choque", "sem_bateria"), "aurora" ("jornal"), "cidade" ("apaga", "apagado", "transformador", "sem_internet", "aurora"), "gps"
  gelo         gelo da Antártida; o litoral com o mar subindo ("de"/"ate" em metros, prédio de 20 andares); modos "mapa" ("derrete", "solta") e "corte" ("medida", "abaixo", "lagos")
  fermi        Paradoxo de Fermi; a galáxia ("conta", "planetas", "busca", "onda"); modos "almoco", "tempo", "primeiros", "filtro" (+ "frente"), "floresta" (+ "grita"), "votar"
  tsunami      megatsunami da baía de Lituya; de lado ("treme", "queda", "sobe" + "de"/"ate" em metros, "marca", "predio", "barcos"); modos "mapa" ("onda", "barcos") e "barco" ("por_cima", "surfa")
  magnetico    inversão do campo magnético; a Terra com as linhas ("vira", "invertido", "bagunca", "fraco", "vento", "satelites"); modos "bussola" ("aponta": norte | sul | gira | vira), "tempo" ("marca"), "aurora" ("longe"), "animais" ("confuso"), "forca" ("de"/"ate" em %)
  raio         o megaflash (raio mais longo); o céu com o raio cruzando ("cresce"); modos "mapa" ("de_nome", "ate_nome", "km"), "carro", "aviao", "satelite" ("acha"), "tempo" ("ate" segundos), "abrigo" ("distancia")
  tunguska     a explosão de 1908 na Sibéria; a floresta com você ("bola", "explode", "vento"); modos "cima" ("cai", "caido"), "expedicao", "centro", "altura" ("medida"), "noite", "votar"
  sinal        o sinal "Wow!"; radiotelescópio ("onda"); modos "radio" ("chega"), "grafico" ("pico"), "tempo" ("ate" segundos), "papel" ("circula"), "procura", "nuvem" ("clarao"), "votar"
  yr4          o asteroide 2024 YR4 e a Lua (2032); a Lua e a rocha vindo ("de"/"ate", "batida", "passa" + "medida"); modos "achado", "tamanho" ("medida"), "mira" ("alvo": terra | lua, "ate" %, "sai"), "data", "clarao", "detritos", "webb" ("acerta")
  andromeda    Via Láctea x Andrômeda; as duas galáxias ("de"/"ate", "batem"); modos "ceu", "distancia" ("medida"), "simulacoes" ("ate"), "vizinhas" ("puxa": triangulo | nuvem | as_duas), "moeda", "estrelas", "votar"
  voyager      a Voyager 1 a um dia-luz; a Terra e a sonda com a onda ("pergunta"); modos "lancamento", "data", "luz" ("ate" horas), "comando" ("volta"), "chip", "disco", "estrela", "antena" ("apaga"); "medida"
  araponga     a araponga-da-amazônia gritando para você ("grita", "pergunta"); modos "montanha", "tamanho", "medidor", "britadeira", "casal" ("vira", "grita", "foge"), "barriga"; "medida"
  quente       o chão mais quente (deserto de Lut); você no deserto ("pergunta"); modos "mapa", "satelite", "termometro", "anos", "pedras", "chao_ar" ("chao", "ar"); "medida"
  cratera      Vredefort, a maior cratera da Terra; o chão pelado e a rocha em brasa vindo ("batida", "pergunta"); modos "mapa", "tamanho" (as duas rochas, sem números), "vazio" (sem árvores), "clarao", "lista" (as crateras e o anel enorme), "hoje" (o anel some e sobra o arco de morros); "medida"
  falcao       o falcão-peregrino (o animal mais rápido); você no prédio e ele passando ("pergunta"); modos "pousado", "continentes", "reto", "mergulho", "aviao", "chip", "ataque", "nariz", "rota"; "medida"
  ameba        a ameba de fogo (vida complexa a 63 °C); a fonte quente com a lente ("pergunta"); modos "fonte", "lab", "microscopio", "divide", "capa", "acorda", "limite", "formas" ("qual": lenta | rapida | as_duas); "medida"
  hoba         Hoba, o maior meteorito (Namíbia); o campo arado com o bloco de ferro meio enterrado e você ("cai", "pergunta"); modos "mapa", "arado", "cava", "tamanho", "queda", "cratera", "hoje"; "medida"
  camarao      o camarão-pistola (estalo e bolha quente); ele na areia estalando ("pergunta"); modos "apresenta", "garra", "jato", "bolha", "tempo", "sol", "luz", "presa", "sonar"; "medida"
  vidro        HD 189733 b, o planeta azul da chuva de vidro de lado; você no céu do planeta com os cacos voando ("pergunta"); modos "longe", "tamanho", "estrela", "dia_noite", "azul", "nuvens" ("gotas"), "vento"; "medida"
  onda         a onda monstro Draupner (Mar do Norte, 1995, 25,6 m); você na plataforma e a parede de água ("pergunta", "depois"); modos "lenda" ("carimbo"), "mapa", "laser" ("sobe"), "grafico" ("pico"), "regua" ("ate"), "cruzado", "agora" ("ate"), "recorde"; "medida"
  piche        a gota de piche (o experimento mais longo, desde 1927); o funil na cúpula e você esperando ("pergunta"); modos "mapa", "funil", "compara", "corta", "gota", "ninguem", "apagao", "recorde", "proxima"; "medida"
  olimpo       o Monte Olimpo (Marte), o maior vulcão do Sistema Solar; você no pé do paredão ("pergunta"); modos "apresenta", "everest", "largura", "paredao", "rampa", "caldeira", "crosta" ("empilha"), "volume", "lava"; "medida"
  tardigrado   o tardígrado (urso-d'água) que voltou vivo do espaço; ele flutuando sobre a Terra e você ("pergunta"); modos "apresenta", "tamanho", "patas", "seca", "tun", "foguete", "orbita", "gota", "acorda", "uv", "ovos"; "medida"
  vento        a rajada de vento recorde (408 km/h, Ilha Barrow, 1996); você na ilha no ciclone ("pergunta"); modos "mapa" ("ciclone"), "ciclone", "anemometro" ("medida"), "escala" ("itens"), "redemoinho", "checagem", "estrago", "sonda", "recorde"
  baleia       a baleia-azul (o maior animal que já existiu); você mergulhando e ela passando ("pergunta"); modos "dino", "tamanho", "elefantes" ("ate"), "lingua", "coracao", "batida", "krill", "filhote", "cresce", "canto", "caca", "hoje"; "medida"
  chuva        a maior chuva em 24 h (Foc-Foc, ilha da Reunião, 1966); você na trilha no temporal, a água subindo ("pergunta"); modos "mapa", "ciclone" ("medida"), "tanque" ("ate"/"altura" em metros; você dentro e a água subindo), "relogio" (12 h + tanque), "montanha" (o ar do mar sobe o morro e chove), "compara" ("itens": [[nome, mm], ...]), "erro" ("medida": a ficha carimbada), "recorde"; "medida"
  andorinha    a andorinha-do-ártico (96 mil km num ano); você no penhasco e as aves passando ("pergunta"); modos "apresenta", "rastreador" ("ate"), "mapa" ("de"/"ate" 0 a 1 da rota ida e volta), "compara" ("itens"), "anos" ("ate"), "lua" ("ate" viagens), "recorde"; "medida"
  cachoeira    a maior cachoeira do mundo, no fundo do mar (Estreito da Dinamarca); você mergulhando na beira da encosta ("pergunta"); modos "superficie", "mapa", "queda", "compara", "vazao", "niagara" ("ate"), "densidade", "afunda", "devagar", "sonda"; "medida"
  catatumbo    o relâmpago do Catatumbo (Lago de Maracaibo), o lugar com mais raios do mundo; você na palafita ("pergunta"); modos "mapa", "noites" ("ate"), "horas", "minuto" ("ate"), "km2" ("ate"), "compara", "montanhas" ("ventos"), "nuvem", "farol", "apagou"; "medida"
  tubarao      o tubarão-da-Groenlândia (o vertebrado que vive mais); você mergulhando sob o gelo e ele passando ("pergunta"); modos "mapa", "redes" ("ate"), "olho", "idade" ("de"/"ate"), "regua", "adulto" ("ate"), "compara", "recorde", "linha", "cego"; "medida"
  son_doong    Son Doong (Vietnã), a maior caverna do mundo; você no salão com a selva e a nuvem ("pergunta"); modos "mapa", "entrada", "equipe", "altura", "predio" ("ate"), "aviao", "selva", "nuvem" ("explica"), "muralha"; "medida"
  pedras       as pedras que andam sozinhas (Racetrack Playa, Vale da Morte); você no lago seco e a pedra deslizando ("pergunta"); modos "mapa", "cima", "rastro", "ninguem", "teorias" ("itens"), "gps" ("ate"), "espera" ("ate" anos), "data", "lagoa", "gelo", "placas", "empurra"; "medida"
  europa       Europa, a lua de Júpiter com oceano escondido; você no gelo com Júpiter no céu ("pergunta"); modos "tamanho", "corte" ("camada": gelo | oceano, "sub"), "agua", "mare" ("calor"), "pluma", "data" ("de", "ate"), "sonda" ("ate"); "medida"
  mar_leite    o "mar de leite" (o oceano aceso à noite por bactérias); você no veleiro no mar brilhando ("pergunta", "acende"); modos "lenda" ("carimbo"), "diario" ("ano", "frase"), "registros" ("ate"), "satelite", "area" ("ate" km²; "fixo": já cheia), "iate" ("ate" horas), "fundo" ("ate" metros), "balde", "bacterias", "lua", "foto"; "medida"
  tornado      o tornado mais largo já registrado (El Reno, Oklahoma, 2013); você na planície e o funil vindo ("pergunta"); modos "mapa", "cresce", "largura" ("campos" + "ate"), "radar", "curva", "estrada", "nota" ("de"/"para"), "campo", "recorde"; "medida"
Em qualquer cena: "foco": [x, y, zoom] (close fixo), "seguir": true (close acompanhando quem cai, no terra_corte), "alerta": true (borda vermelha piscando), "susto": true (tremor), "texto_topo": "aviso no alto".
"""
import math
import random
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .util import RAIZ

W, H, FPS = 1080, 1920, 24
PALETAS = {
    "noite": {"fundo": (13, 19, 44), "fundo2": (24, 33, 70), "fig": (238, 240, 248), "acento": (232, 44, 56),
              "acento2": (255, 199, 64), "apagado": (70, 84, 128)},
    "sangue": {"fundo": (128, 8, 18), "fundo2": (60, 2, 8), "fig": (12, 5, 8), "acento": (250, 245, 240),
               "acento2": (255, 210, 90), "apagado": (90, 10, 18)},
    "ciencia": {"fundo": (8, 18, 46), "fundo2": (22, 50, 104), "fig": (245, 247, 252), "acento": (255, 196, 36),
                "acento2": (86, 214, 255), "apagado": (66, 96, 150)},
    "papel": {"fundo": (8, 8, 10), "fundo2": (26, 26, 30), "fig": (236, 236, 236), "acento": (230, 40, 46),
              "acento2": (255, 199, 64), "apagado": (70, 70, 78)},
}
FONTE = str(RAIZ / "assets" / "fontes" / "Poppins-Bold.ttf")
MONO = next((p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
                         "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf", FONTE) if Path(p).exists()))
_cache: dict = {}


def _f(px, mono=False):
    k = (px, mono)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(MONO if mono else FONTE, px)
    return _cache[k]


def _suave(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def _fundo(p) -> Image.Image:
    k = ("fundo", p["fundo"])
    if k not in _cache:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H * 0.45) / (H * 0.55)) ** 2).clip(0, 1)[..., None]
        a = np.array(p["fundo2"], np.float32) * (1 - d) + np.array(p["fundo"], np.float32) * d
        _cache[k] = Image.fromarray(a.astype(np.uint8))
    return _cache[k]


def _centro_texto(d, cx, cy, txt, fonte, cor):
    b = d.textbbox((0, 0), txt, font=fonte)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), txt, font=fonte, fill=cor)


# ---------------------------------------------------------------- figuras
_ESTILO = {"astro": False, "personagem": "astronauta", "_n": 0, "elenco": None}

# Elenco do E Se Fosse Real?: quando aparece mais de uma pessoa no mesmo quadro (dois pesquisadores, uma família...),
# cada uma tem cara própria. A 1ª é sempre o "você" (astronauta ou explorador); as outras vêm daqui, em ordem,
# ou da lista "elenco" da cena (nomes abaixo). Pele, cabelo, roupa e acessórios mudam.
ELENCO = {
    "cientista_oculos": {"pele": (198, 140, 100), "cabelo": (40, 30, 26), "estilo": "curto", "roupa": (245, 245, 248), "jaleco": True, "oculos": True, "chapeu": False, "mochila": False},
    "cientista_coque": {"pele": (240, 200, 165), "cabelo": (170, 90, 40), "estilo": "coque", "roupa": (245, 245, 248), "jaleco": True, "chapeu": False, "mochila": False},
    "pesquisadora_cachos": {"pele": (120, 78, 52), "cabelo": (30, 22, 20), "estilo": "cacheado", "roupa": (60, 170, 150), "chapeu": False, "mochila": True},
    "guia_bone": {"pele": (225, 172, 130), "cabelo": (70, 50, 36), "estilo": "curto", "roupa": (220, 70, 60), "bone": True, "chapeu": False, "barba": True, "mochila": True},
    "idoso": {"pele": (232, 190, 160), "cabelo": (225, 225, 230), "estilo": "careca", "roupa": (110, 90, 160), "oculos": True, "barba": True, "chapeu": False, "mochila": False},
    "jovem_longo": {"pele": (205, 150, 110), "cabelo": (20, 16, 14), "estilo": "longo", "roupa": (80, 130, 230), "chapeu": False, "mochila": True},
}
ORDEM_ELENCO = ["cientista_oculos", "pesquisadora_cachos", "cientista_coque", "guia_bone", "jovem_longo", "idoso"]
PROTAGONISTAS = ["cientista_oculos", "pesquisadora_cachos", "cientista_coque", "guia_bone", "jovem_longo"]


def protagonista_de(r: dict) -> str:
    """Quem é o "você" dos temas da Terra (no lugar do antigo explorador de chapéu, o "fazendeiro").
    O roteiro escolhe com "protagonista"; sem isso, cada vídeo sorteia um do elenco pelo título (vídeo e thumb iguais)."""
    if r.get("protagonista") == "explorador":       # o "fazendeiro" de chapéu: só quando o tema pede (campo, mata, aventura)
        return None
    if r.get("protagonista") in ELENCO:
        return r["protagonista"]
    import zlib
    chave = (r.get("titulo") or r.get("titulo_youtube") or "").encode()
    return PROTAGONISTAS[zlib.crc32(chave) % len(PROTAGONISTAS)]   # "astro" ligado no quadro() quando a paleta é "ciencia"


def _escurece(c, f=0.85):
    return tuple(int(v * f) for v in c[:3])


def _explorador(d, x, chao, h, t=0.0, acao="parado", olha=1, look=None):
    """O "você" dos temas da Terra (bichos, florestas, clima, lugares): explorador de chapéu e jaqueta amarela,
    no mesmo estilo do astronauta (volume, sombra, olhos grandes). Mesmas poses e mesmo retorno de _astronauta."""
    s = h / 400
    medo = acao == "tremendo"
    x = x + (math.sin(t * 47) * 5 * s if medo else 0)
    pulo = abs(math.sin(t * 3)) * 60 * s if acao == "pulando" else 0
    bal = math.sin(t * 2.2) * 4 * s if acao in ("parado", "apontando", "segurando") else 0
    passo = math.sin(t * 7) * 22 * s if acao == "andando" else 0
    lk = look or {}
    jaq = lk.get("roupa", (255, 190, 40))
    jaq_s = _escurece(jaq, 0.86)
    calca, calca_s = (52, 74, 120), (38, 56, 96)
    pele = lk.get("pele", (240, 192, 150))
    pele_s = _escurece(pele, 0.89)
    cab = lk.get("cabelo", (84, 52, 32))
    y0 = chao - h + bal - pulo
    if d._image.mode != "RGBA":
        d.ellipse((x - 110 * s, chao - 13 * s, x + 110 * s, chao + 13 * s), fill=(0, 0, 0, 70))
    if lk.get("estilo") == "longo":                                                                    # cabelo comprido, atrás
        d.rounded_rectangle((x - 70 * s, y0 + 40 * s, x + 70 * s, y0 + 205 * s), radius=int(40 * s), fill=cab)
    if lk.get("mochila", True):
        d.rounded_rectangle((x - olha * 92 * s - 34 * s, y0 + 150 * s, x - olha * 92 * s + 34 * s, y0 + 290 * s),
                            radius=int(18 * s), fill=(150, 96, 54))                                   # mochila
    for lado in (-1, 1):                                                                               # pernas e botas
        p_ = passo * lado
        x0_, x1_ = sorted((x + lado * 8 * s - p_ * lado, x + lado * 56 * s - p_ * lado))
        d.rounded_rectangle((x0_, y0 + 270 * s, x1_, chao - 20 * s - pulo), radius=int(20 * s), fill=calca if lado < 0 else calca_s)
        b0, b1 = sorted((x + lado * 4 * s - p_ * lado, x + lado * 66 * s - p_ * lado))
        d.rounded_rectangle((b0, chao - 34 * s - pulo, b1, chao + 2 * s - pulo), radius=int(12 * s), fill=(110, 70, 40))
    d.rounded_rectangle((x - 72 * s, y0 + 140 * s, x + 72 * s, y0 + 292 * s), radius=int(46 * s), fill=jaq)   # jaqueta
    d.rounded_rectangle((x + 18 * s, y0 + 150 * s, x + 72 * s, y0 + 286 * s), radius=int(36 * s), fill=jaq_s)
    d.line((x, y0 + 160 * s, x, y0 + 290 * s), fill=(180, 120, 20), width=max(2, int(5 * s)))
    d.polygon([(x - 34 * s, y0 + 142 * s), (x, y0 + 178 * s), (x + 34 * s, y0 + 142 * s)], fill=(250, 245, 235))  # gola
    d.rounded_rectangle((x - 60 * s, y0 + 200 * s, x - 24 * s, y0 + 236 * s), radius=int(6 * s), fill=jaq_s)   # bolso
    if lk.get("jaleco"):                                                                               # jaleco aberto: camisa colorida por baixo
        d.rounded_rectangle((x - 22 * s, y0 + 150 * s, x + 22 * s, y0 + 290 * s), radius=int(8 * s), fill=(70, 120, 200))
        d.polygon([(x - 22 * s, y0 + 145 * s), (x - 4 * s, y0 + 200 * s), (x - 30 * s, y0 + 200 * s)], fill=(225, 225, 232))
        d.polygon([(x + 22 * s, y0 + 145 * s), (x + 4 * s, y0 + 200 * s), (x + 30 * s, y0 + 200 * s)], fill=(225, 225, 232))
    ombro_y = y0 + 160 * s
    mao = (x + olha * 90 * s, y0 + 260 * s)
    for lado in (-1, 1):                                                                               # braços
        bx = x + lado * 82 * s
        frente = lado == olha
        if medo:
            ang = (-2.2 if lado < 0 else -0.94) + math.sin(t * 9 + lado) * 0.08
            ex, ey = bx + math.cos(ang) * 115 * s, ombro_y + math.sin(ang) * 115 * s
        elif frente and acao == "apontando":
            ex, ey = bx + olha * 125 * s, ombro_y - 60 * s + math.sin(t * 3) * 6 * s
        elif frente and acao == "segurando":
            ex, ey = bx + olha * 115 * s, ombro_y + 50 * s
        else:
            ex, ey = bx + lado * 6 * s, ombro_y + 100 * s + (math.sin(t * 7) * 10 * s * lado if acao == "andando" else 0)
        d.line((bx, ombro_y, ex, ey), fill=jaq if lado < 0 else jaq_s, width=int(42 * s))
        d.ellipse((bx - 21 * s, ombro_y - 21 * s, bx + 21 * s, ombro_y + 21 * s), fill=jaq if lado < 0 else jaq_s)
        d.ellipse((ex - 22 * s, ey - 22 * s, ex + 22 * s, ey + 22 * s), fill=pele)                    # mão
        if frente:
            mao = (ex, ey)
    _ESTILO["mao"] = mao
    hx, hy, hr = x, y0 + 82 * s, 76 * s                                                                # cabeça
    d.rectangle((hx - 18 * s, hy + hr * 0.7, hx + 18 * s, y0 + 150 * s), fill=pele_s)                 # pescoço
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=pele)
    d.chord((hx - hr, hy - hr, hx + hr, hy + hr), -70, 70, fill=pele_s)
    d.ellipse((hx - olha * hr * 0.98 - 14 * s, hy - 12 * s, hx - olha * hr * 0.98 + 14 * s, hy + 16 * s), fill=pele_s)  # orelha
    est = lk.get("estilo", "curto")
    if est == "careca":                                                                                # só os lados
        for k in (-1, 1):
            d.chord((hx + k * hr * 0.55 - hr * 0.5, hy - hr * 0.35, hx + k * hr * 0.55 + hr * 0.5, hy + hr * 0.4), 90 + k * 90 - 60, 90 + k * 90 + 60, fill=cab)
    elif est == "cacheado":
        for k in range(9):
            a_ = math.radians(190 + k * 20)
            cx_, cy_ = hx + math.cos(a_) * hr * 0.92, hy - hr * 0.1 + math.sin(a_) * hr * 0.92
            d.ellipse((cx_ - hr * 0.32, cy_ - hr * 0.32, cx_ + hr * 0.32, cy_ + hr * 0.32), fill=cab)
    else:
        d.chord((hx - hr * 1.02, hy - hr * 1.05, hx + hr * 1.02, hy + hr * 0.2), 180, 360, fill=cab)    # cabelo
        if est == "coque":
            d.ellipse((hx - hr * 0.34, hy - hr * 1.5, hx + hr * 0.34, hy - hr * 0.86), fill=cab)
        if est == "longo":
            for k in (-1, 1):
                d.rounded_rectangle((hx + k * hr * 0.98 - hr * 0.22, hy - hr * 0.4, hx + k * hr * 0.98 + hr * 0.22, hy + hr * 1.1), radius=int(hr * 0.2), fill=cab)
    if lk.get("barba"):
        d.chord((hx - hr * 0.78, hy - hr * 0.2, hx + hr * 0.78, hy + hr * 1.02), 10, 170, fill=cab)
    if lk.get("bone"):
        d.chord((hx - hr * 1.02, hy - hr * 1.1, hx + hr * 1.02, hy + hr * 0.1), 180, 360, fill=jaq)
        d.ellipse((hx + olha * hr * 0.2 - hr * 0.2, hy - hr * 0.62, hx + olha * hr * 1.45, hy - hr * 0.38), fill=jaq_s)
    elif lk.get("chapeu", True):
        d.ellipse((hx - hr * 1.55, hy - hr * 0.78, hx + hr * 1.55, hy - hr * 0.48), fill=(186, 150, 96))   # chapéu: aba
        d.rounded_rectangle((hx - hr * 0.86, hy - hr * 1.45, hx + hr * 0.86, hy - hr * 0.6), radius=int(30 * s), fill=(200, 164, 108))
        d.rectangle((hx - hr * 0.86, hy - hr * 0.86, hx + hr * 0.86, hy - hr * 0.68), fill=(110, 70, 40))   # fita
    ox = olha * hr * 0.1
    pisca = ((t + 1.0) % 3.7) < 0.12 and not medo                                              # (nunca em t = 0: thumb)
    for k in (-1, 1):                                                                                  # olhos e sobrancelhas
        ex_, ey_ = hx + ox + k * hr * 0.32, hy - hr * 0.02
        rx_, ry_ = (hr * 0.17, hr * 0.21) if medo else (hr * 0.14, hr * 0.17)
        if pisca:
            d.line((ex_ - rx_, ey_, ex_ + rx_, ey_), fill=(40, 30, 30), width=max(2, int(5 * s)))
        else:
            d.ellipse((ex_ - rx_, ey_ - ry_, ex_ + rx_, ey_ + ry_), fill=(255, 255, 255))
            pr = rx_ * (0.5 if medo else 0.62)
            d.ellipse((ex_ + ox * 0.5 - pr, ey_ - pr + ry_ * 0.12, ex_ + ox * 0.5 + pr, ey_ + pr + ry_ * 0.12), fill=(40, 28, 24))
            d.ellipse((ex_ + ox * 0.5 - pr * 0.2 - pr * 0.3, ey_ - pr * 0.4, ex_ + ox * 0.5 - pr * 0.2 + pr * 0.1, ey_), fill=(255, 255, 255))
        sob = hr * (0.42 if medo else 0.3)
        d.line((ex_ - rx_, ey_ - sob + (k * 4 * s if medo else 0), ex_ + rx_, ey_ - sob - (k * 4 * s if medo else 0)),
               fill=cab, width=max(3, int(7 * s)))
        if lk.get("oculos"):
            d.ellipse((ex_ - rx_ * 1.45, ey_ - ry_ * 1.25, ex_ + rx_ * 1.45, ey_ + ry_ * 1.25), outline=(30, 30, 36), width=max(3, int(6 * s)))
    if lk.get("oculos"):
        d.line((hx + ox - hr * 0.12, hy - hr * 0.04, hx + ox + hr * 0.12, hy - hr * 0.04), fill=(30, 30, 36), width=max(3, int(6 * s)))
    for k in (-1, 1):
        d.ellipse((hx + ox + k * hr * 0.55 - 12 * s, hy + hr * 0.25 - 7 * s, hx + ox + k * hr * 0.55 + 12 * s, hy + hr * 0.25 + 7 * s), fill=(240, 150, 140, 160))
    if medo:
        d.ellipse((hx + ox - hr * 0.13, hy + hr * 0.3, hx + ox + hr * 0.13, hy + hr * 0.58), fill=(120, 40, 50))
    else:
        d.arc((hx + ox - hr * 0.2, hy + hr * 0.18, hx + ox + hr * 0.2, hy + hr * 0.46), 20, 160, fill=(120, 40, 50), width=max(3, int(6 * s)))
    return hx, hy, hr


def _astronauta(d, x, chao, h, t=0.0, acao="parado", olha=1):
    """v2 (Vitor, 18/12): o astronauta no MESMO estilo dos astros que conversam: cabeça grande e redonda dentro de
    um capacete de vidro, o rosto dos astros (íris, dois brilhos, sobrancelha, bochecha, boca), traje com volume
    (luz do alto-esquerda, sombra do outro lado). Mesmas poses e o mesmo retorno do antigo (_astronauta_v1)."""
    if not _ESTILO.get("boneco_v1"):
        return _astronauta_v2(d, x, chao, h, t, acao, olha)
    return _astronauta_v1(d, x, chao, h, t, acao, olha)


def _astronauta_v2(d, x, chao, h, t=0.0, acao="parado", olha=1):
    import numpy as np
    from .astros_falam import rosto, _IRIS_ATUAL, IRIS
    s = h / 400
    medo = acao == "tremendo"
    x = x + (math.sin(t * 47) * 5 * s if medo else 0)
    pulo = abs(math.sin(t * 3)) * 60 * s if acao == "pulando" else 0
    bal = math.sin(t * 2.2) * 4 * s if acao in ("parado", "apontando", "segurando") else 0
    passo = math.sin(t * 7) * 22 * s if acao == "andando" else 0
    y0 = chao - h + bal - pulo
    # camada local (RGBA) onde o boneco é desenhado e ganha volume antes de ir para a tela
    L, T = int(x - 340 * s), int(chao - h - 200 * s)
    Wl, Hl = int(680 * s), int(h + 230 * s)
    cam = Image.new("RGBA", (max(8, Wl), max(8, Hl)), (0, 0, 0, 0))
    g = ImageDraw.Draw(cam)
    X = lambda v: v - L
    Y = lambda v: v - T
    traje, traje_s, detalhe = (242, 244, 250, 255), (205, 212, 228, 255), (255, 140, 60, 255)
    g.rounded_rectangle((X(x - olha * 98 * s - 32 * s), Y(y0 + 175 * s), X(x - olha * 98 * s + 32 * s), Y(y0 + 300 * s)),
                        radius=int(20 * s), fill=(190, 198, 216, 255))                                # mochila
    for lado in (-1, 1):                                                                               # pernas curtas e botas
        p_ = passo * lado
        a0, a1 = sorted((x + lado * 12 * s - p_ * lado, x + lado * 60 * s - p_ * lado))
        g.rounded_rectangle((X(a0), Y(y0 + 290 * s), X(a1), Y(chao - pulo)), radius=int(24 * s), fill=traje)
        b0, b1 = sorted((x + lado * 6 * s - p_ * lado, x + lado * 68 * s - p_ * lado))
        g.rounded_rectangle((X(b0), Y(chao - 30 * s - pulo), X(b1), Y(chao + 4 * s - pulo)), radius=int(14 * s), fill=(120, 128, 150, 255))
    g.ellipse((X(x - 82 * s), Y(y0 + 170 * s), X(x + 82 * s), Y(y0 + 318 * s)), fill=traje)            # corpo redondo
    g.rounded_rectangle((X(x - 34 * s), Y(y0 + 215 * s), X(x + 34 * s), Y(y0 + 255 * s)), radius=int(10 * s), fill=(170, 178, 200, 255))
    for k, cor in enumerate(((232, 60, 60, 255), (86, 214, 255, 255), (255, 196, 36, 255))):
        g.ellipse((X(x - 24 * s + k * 18 * s), Y(y0 + 229 * s), X(x - 12 * s + k * 18 * s), Y(y0 + 241 * s)), fill=cor)
    g.rectangle((X(x - 80 * s), Y(y0 + 268 * s), X(x + 80 * s), Y(y0 + 280 * s)), fill=detalhe)        # faixa laranja
    ombro_y = y0 + 195 * s
    mao = (x + olha * 90 * s, y0 + 285 * s)
    for lado in (-1, 1):                                                                               # braços
        bx = x + lado * 78 * s
        frente = lado == olha
        if medo:
            ang = (-2.2 if lado < 0 else -0.94) + math.sin(t * 9 + lado) * 0.08
            ex, ey = bx + math.cos(ang) * 105 * s, ombro_y + math.sin(ang) * 105 * s
        elif frente and acao == "apontando":
            ex, ey = bx + olha * 115 * s, ombro_y - 55 * s + math.sin(t * 3) * 6 * s
        elif frente and acao == "segurando":
            ex, ey = bx + olha * 105 * s, ombro_y + 45 * s
        else:
            ex, ey = bx + lado * 8 * s, ombro_y + 92 * s + (math.sin(t * 7) * 10 * s * lado if acao == "andando" else 0)
        g.line((X(bx), Y(ombro_y), X(ex), Y(ey)), fill=traje, width=int(42 * s))
        g.ellipse((X(bx - 21 * s), Y(ombro_y - 21 * s), X(bx + 21 * s), Y(ombro_y + 21 * s)), fill=traje)
        g.ellipse((X(ex - 25 * s), Y(ey - 25 * s), X(ex + 25 * s), Y(ey + 25 * s)), fill=detalhe)      # luva laranja
        if frente:
            mao = (ex, ey)
    _ESTILO["mao"] = mao
    hx, hy, hr = x, y0 + 92 * s, 100 * s                                                               # capacete grande (cabeção)
    g.ellipse((X(hx - hr), Y(hy - hr), X(hx + hr), Y(hy + hr)), fill=traje)
    g.ellipse((X(hx - 58 * s), Y(hy + hr * 0.78), X(hx + 58 * s), Y(hy + hr * 1.02)), fill=(170, 178, 200, 255))  # gola
    # volume: luz do alto-esquerda e sombra do outro lado, como nos astros
    arr = np.asarray(cam).astype(np.float32)
    yy, xx = np.mgrid[0:cam.height, 0:cam.width].astype(np.float32)
    luz = ((X(hx) - xx) * 0.6 + (Y(y0 + 160 * s) - yy) * 0.8) / (260 * s)
    arr[..., :3] *= np.clip(0.97 + 0.16 * luz, 0.78, 1.06)[..., None]
    cam = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA")
    g = ImageDraw.Draw(cam)
    # visor: vidro escuro e grande, com a cabeça dentro
    vr = hr * 0.80
    g.ellipse((X(hx - vr), Y(hy - vr * 0.92), X(hx + vr), Y(hy + vr * 0.92)), fill=(22, 34, 70, 255))
    fr = vr * 0.86                                                                                     # o rosto (pele)
    fy = hy + vr * 0.06
    g.ellipse((X(hx - fr), Y(fy - fr * 0.9), X(hx + fr), Y(fy + fr * 0.9)), fill=(246, 200, 160, 255))
    g.chord((X(hx - fr), Y(fy - fr * 0.9), X(hx + fr), Y(fy + fr * 0.9)), -65, 65, fill=(232, 182, 142, 255))
    g.chord((X(hx - fr), Y(fy - fr * 0.95), X(hx + fr), Y(fy - fr * 0.05)), 180, 360, fill=(96, 60, 36, 255))   # franja
    _IRIS_ATUAL[0] = "voce"
    IRIS.setdefault("voce", (110, 70, 40, 255))
    expr = "choque" if medo else ("fala" if acao in ("apontando", "segurando") else "feliz")
    pisca = 1.0 if (((t + 1.0) % 3.7) < 0.12 and not medo) else 0.0
    rosto(cam, X(hx + olha * fr * 0.06), Y(fy + fr * 0.08), fr * 0.95, expr, (olha * 0.4, 0.1),
          boca_amp=0.6 + 0.4 * abs(math.sin(t * 9)) if acao in ("apontando", "segurando") else 1.0, piscar=pisca)
    # vidro: reflexo grande e borda clara, por cima do rosto
    g = ImageDraw.Draw(cam)
    g.ellipse((X(hx - vr), Y(hy - vr * 0.92), X(hx + vr), Y(hy + vr * 0.92)), outline=(200, 230, 255, 255), width=max(2, int(5 * s)))
    g.chord((X(hx - vr * 0.86), Y(hy - vr * 0.82), X(hx + vr * 0.3), Y(hy + vr * 0.2)), 200, 250, fill=(255, 255, 255, 110))
    g.ellipse((X(hx + vr * 0.45), Y(hy - vr * 0.55), X(hx + vr * 0.62), Y(hy - vr * 0.38)), fill=(255, 255, 255, 150))
    if d._image.mode != "RGBA":                                                                        # sombra no chão
        d.ellipse((x - 115 * s, chao - 14 * s, x + 115 * s, chao + 14 * s), fill=(0, 0, 0, 70))
    d._image.paste(cam, (L, T), cam)
    return hx, hy, hr


def _astronauta_v1(d, x, chao, h, t=0.0, acao="parado", olha=1):
    """O "você" do E Se Fosse Real?: o mesmo astronauta do vídeo longo, com volume (sombra de lado, brilho no
    capacete, sombra no chão) e cara dentro do visor. acao: parado | andando | tremendo (medo: braços para cima,
    olhos arregalados) | apontando | segurando (braço para a frente) | pulando. Devolve (hx, hy, hr) do capacete
    e guarda a mão da frente em _ESTILO["mao"]."""
    s = h / 400
    medo = acao == "tremendo"
    x = x + (math.sin(t * 47) * 5 * s if medo else 0)
    pulo = abs(math.sin(t * 3)) * 60 * s if acao == "pulando" else 0
    bal = math.sin(t * 2.2) * 4 * s if acao in ("parado", "apontando", "segurando") else 0
    passo = math.sin(t * 7) * 22 * s if acao == "andando" else 0
    branco, sombra, cinza = (240, 243, 250), (196, 204, 222), (176, 186, 206)
    y0 = chao - h + bal - pulo
    if d._image.mode != "RGBA":                                                                        # sombra no chão
        d.ellipse((x - 120 * s, chao - 14 * s, x + 120 * s, chao + 14 * s), fill=(0, 0, 0, 70))
    d.rounded_rectangle((x - olha * 100 * s - 30 * s, y0 + 150 * s, x - olha * 100 * s + 30 * s, y0 + 300 * s),
                        radius=int(20 * s), fill=cinza)                                                # mochila
    d.rounded_rectangle((x - 75 * s, y0 + 140 * s, x + 75 * s, y0 + 300 * s), radius=int(50 * s), fill=branco)
    d.rounded_rectangle((x + 20 * s, y0 + 150 * s, x + 75 * s, y0 + 292 * s), radius=int(40 * s), fill=sombra)
    d.rounded_rectangle((x - 38 * s, y0 + 180 * s, x + 38 * s, y0 + 228 * s), radius=int(8 * s), fill=(150, 158, 178))
    for k, cor in enumerate(((232, 60, 60), (86, 214, 255), (255, 196, 36))):
        d.ellipse((x - 26 * s + k * 20 * s, y0 + 196 * s, x - 14 * s + k * 20 * s, y0 + 208 * s), fill=cor)
    for lado in (-1, 1):                                                                               # pernas
        p_ = passo * lado
        d.rounded_rectangle((min(x + lado * 10 * s, x + lado * 62 * s) - p_ * lado, y0 + 280 * s,
                             max(x + lado * 10 * s, x + lado * 62 * s) - p_ * lado, chao - pulo), radius=int(24 * s),
                            fill=branco if lado < 0 else sombra)
        d.rounded_rectangle((min(x + lado * 6 * s, x + lado * 66 * s) - p_ * lado, chao - 26 * s - pulo,
                             max(x + lado * 6 * s, x + lado * 66 * s) - p_ * lado, chao + 4 * s - pulo), radius=int(12 * s), fill=cinza)
    ombro_y = y0 + 160 * s
    mao = (x + olha * 90 * s, y0 + 265 * s)
    for lado in (-1, 1):                                                                               # braços
        bx = x + lado * 87 * s
        frente = lado == olha
        if medo:
            ang = -2.2 if lado < 0 else -0.94                                                          # mãos para o alto
            ang += math.sin(t * 9 + lado) * 0.08
            ex, ey = bx + math.cos(ang) * 120 * s, ombro_y + math.sin(ang) * 120 * s
        elif frente and acao == "apontando":
            ex, ey = bx + olha * 130 * s, ombro_y - 60 * s + math.sin(t * 3) * 6 * s
        elif frente and acao == "segurando":
            ex, ey = bx + olha * 120 * s, ombro_y + 50 * s
        else:
            ex, ey = bx + lado * 6 * s, ombro_y + 105 * s + (math.sin(t * 7) * 10 * s * lado if acao == "andando" else 0)
        d.line((bx, ombro_y, ex, ey), fill=branco if lado < 0 else sombra, width=int(46 * s))
        d.ellipse((bx - 23 * s, ombro_y - 23 * s, bx + 23 * s, ombro_y + 23 * s), fill=branco if lado < 0 else sombra)
        d.ellipse((ex - 27 * s, ey - 27 * s, ex + 27 * s, ey + 27 * s), fill=cinza)                    # luva
        if frente:
            mao = (ex, ey)
    _ESTILO["mao"] = mao
    hx, hy, hr = x, y0 + 80 * s, 82 * s                                                                # capacete
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=branco)
    d.chord((hx - hr, hy - hr, hx + hr, hy + hr), -60, 60, fill=sombra)
    vx0, vy0, vx1, vy1 = hx - hr * 0.72, hy - hr * 0.45, hx + hr * 0.72, hy + hr * 0.5
    d.rounded_rectangle((vx0, vy0, vx1, vy1), radius=int(40 * s), fill=(24, 40, 80))
    ox = olha * hr * 0.08                                                                              # olhos no visor
    pisca = ((t + 1.0) % 3.7) < 0.12 and not medo                                              # (nunca em t = 0: thumb)
    for k in (-1, 1):
        ex_, ey_ = hx + ox + k * hr * 0.26, hy + hr * 0.02
        rx_, ry_ = (hr * 0.13, hr * 0.17) if medo else (hr * 0.1, hr * 0.13)
        if pisca:
            d.line((ex_ - rx_, ey_, ex_ + rx_, ey_), fill=(240, 246, 255), width=max(2, int(5 * s)))
        else:
            d.ellipse((ex_ - rx_, ey_ - ry_, ex_ + rx_, ey_ + ry_), fill=(240, 246, 255))
            pr = rx_ * (0.45 if medo else 0.6)
            d.ellipse((ex_ + ox * 0.4 - pr, ey_ - pr + ry_ * 0.1, ex_ + ox * 0.4 + pr, ey_ + pr + ry_ * 0.1), fill=(16, 24, 48))
    if medo:                                                                                           # boca aberta
        d.ellipse((hx + ox - hr * 0.1, hy + hr * 0.24, hx + ox + hr * 0.1, hy + hr * 0.42), fill=(240, 246, 255))
    else:
        d.arc((hx + ox - hr * 0.16, hy + hr * 0.12, hx + ox + hr * 0.16, hy + hr * 0.36), 20, 160, fill=(240, 246, 255), width=max(2, int(5 * s)))
    d.ellipse((vx0 + hr * 0.12, vy0 + hr * 0.08, vx0 + hr * 0.42, vy0 + hr * 0.26), fill=(86, 214, 255, 170))   # reflexo
    return hx, hy, hr


def _pessoa(d, cx, chao, alt, cor, t=0.0, acao="parado", oco=False, fundo=(0, 0, 0), olhos=True):
    """Pictograma de pessoa: cabeça redonda e corpo arredondado. O Oco é mais alto e de olhos vazios.
    No canal de ciência (paleta "ciencia") vira o astronauta do vídeo longo (_astronauta)."""
    if _ESTILO["astro"] and not oco:
        k = _ESTILO["_n"]
        _ESTILO["_n"] = k + 1
        prot = _ESTILO.get("protagonista") if _ESTILO.get("personagem") == "explorador" else None
        if k > 0:                                     # 2ª pessoa em diante no mesmo quadro: alguém diferente
            lista = [x for x in (_ESTILO.get("elenco") or ORDEM_ELENCO) if x != prot] or ORDEM_ELENCO
            nome = lista[(k - 1) % len(lista)]
            return _explorador(d, cx, chao, alt, t, acao, look=ELENCO.get(nome, ELENCO[ORDEM_ELENCO[0]]))
        if _ESTILO.get("personagem") == "explorador":
            return _explorador(d, cx, chao, alt, t, acao, look=ELENCO.get(prot) if prot else None)
        return _astronauta(d, cx, chao, alt, t, acao)
    if oco:
        alt *= 1.12
    balanco = math.sin(t * 7) * alt * 0.012 if acao == "andando" else 0
    treme = math.sin(t * 47) * alt * 0.006 if acao == "tremendo" else 0
    x = cx + treme
    r = alt * 0.13
    topo = chao - alt
    corpo = (x - alt * 0.17, topo + r * 2.25 + balanco, x + alt * 0.17, chao - alt * 0.36)
    d.rounded_rectangle(corpo, radius=int(alt * 0.12), fill=cor)
    perna = alt * 0.07
    passo = math.sin(t * 7) * alt * 0.05 if acao == "andando" else 0
    d.rounded_rectangle((x - alt * 0.14 + passo, chao - alt * 0.42, x - alt * 0.14 + perna * 2 + passo, chao), radius=int(perna), fill=cor)
    d.rounded_rectangle((x + alt * 0.14 - perna * 2 - passo, chao - alt * 0.42, x + alt * 0.14 - passo, chao), radius=int(perna), fill=cor)
    inclina = math.sin(t * 1.3) * r * 0.25 if oco else 0
    hx, hy = x + inclina, topo + r + balanco
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=cor)
    if olhos:
        o = r * 0.16
        for s in (-1, 1):
            ex = hx + s * r * 0.36
            d.ellipse((ex - o, hy - o, ex + o, hy + o), fill=fundo)
            if not oco:                                  # gente tem pupila; o Oco não
                d.ellipse((ex - o * 0.45, hy - o * 0.2, ex + o * 0.45, hy + o * 0.7), fill=cor)
    return hx, hy, r


def _celular(d, cx, cy, w, h, p):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=int(w * 0.13), fill=p["fundo"],
                        outline=p["fig"], width=8)
    d.rounded_rectangle((cx - w * 0.12, cy - h / 2 + 22, cx + w * 0.12, cy - h / 2 + 40), radius=9, fill=p["apagado"])


# ---------------------------------------------------------------- quadros
def _ligacao(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    cx, cy, w, h = W / 2, H * 0.47, 560, 1040
    estado = cena.get("estado", "tocando")
    sx = math.sin(t * 60) * 6 if estado == "tocando" and (t % 1.2) < 0.6 else 0
    cx += sx
    if estado == "tocando":                              # ondas saindo do celular
        for k in range(3):
            fase = ((t * 0.9 + k / 3) % 1)
            rr = 300 + fase * 380
            cor = tuple(int(c * (1 - fase) + f * fase) for c, f in zip(p["acento"], p["fundo"]))
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=cor, width=6)
    _celular(d, cx, cy, w, h, p)
    av = 120
    ay = cy - 230
    d.ellipse((cx - av, ay - av, cx + av, ay + av), fill=p["apagado"])
    _pessoa(d, cx, ay + av * 0.95, av * 1.55, p["fig"], olhos=False)
    _centro_texto(d, cx, cy - 40, cena.get("nome", "DESCONHECIDO"), _f(64), p["fig"])
    if estado == "atendida":
        seg = int(t)
        _centro_texto(d, cx, cy + 40, f"00:{seg:02d}", _f(40, True), p["acento2"])
        for k in range(14):                              # ondas de voz
            a = abs(math.sin(t * 9 + k * 0.8)) * 60 + 8
            x = cx - 210 + k * 32
            d.rounded_rectangle((x, cy + 150 - a, x + 16, cy + 150 + a), radius=8, fill=p["fig"])
    else:
        _centro_texto(d, cx, cy + 40, "chamando..." if estado == "tocando" else "recusada", _f(38, True), p["apagado"])
    by = cy + h / 2 - 150
    for bx, cor in ((cx - 140, p["acento"]), (cx + 140, (60, 190, 90))):
        if estado == "recusada" and bx > cx:
            continue
        pulsa = 1 + 0.08 * math.sin(t * 8) if estado == "tocando" else 1
        rb = 62 * pulsa
        d.ellipse((bx - rb, by - rb, bx + rb, by + rb), fill=cor)
    if estado == "recusada":
        d.line((cx - 220, cy - 360, cx + 220, cy + 360), fill=p["acento"], width=18)


def _chat(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    cx, cy, w, h = W / 2, H * 0.43, 880, 1180
    _celular(d, cx, cy, w, h, p)
    _centro_texto(d, cx, cy - h / 2 + 95, cena.get("nome", "DESCONHECIDO"), _f(50), p["fig"])
    d.line((cx - w / 2 + 30, cy - h / 2 + 140, cx + w / 2 - 30, cy - h / 2 + 140), fill=p["apagado"], width=3)
    msgs = cena.get("msgs") or []
    passo = max(0.5, dur * 0.75 / max(1, len(msgs)))
    y = cy - h / 2 + 180
    fonte = _f(56)
    for i, (lado, txt) in enumerate(msgs):
        if t < 0.2 + i * passo:
            if t > 0.2 + i * passo - 0.5:                 # "digitando..."
                pts = "•" * (1 + int(t * 4) % 3)
                x0 = cx - w / 2 + 50 if lado != "voce" else cx + w / 2 - 170
                d.rounded_rectangle((x0, y, x0 + 140, y + 84), radius=36, fill=p["apagado"])
                d.text((x0 + 26, y + 6), pts, font=fonte, fill=p["fig"])
            break
        linhas, atual = [], ""
        for pal in str(txt).split():
            teste = (atual + " " + pal).strip()
            if d.textlength(teste, font=fonte) > w * 0.68:
                linhas.append(atual)
                atual = pal
            else:
                atual = teste
        linhas.append(atual)
        bw = max(d.textlength(lin, font=fonte) for lin in linhas) + 60
        bh = 76 * len(linhas) + 34
        meu = lado == "voce"
        x0 = cx + w / 2 - 50 - bw if meu else cx - w / 2 + 50
        cor = p["acento"] if lado in ("ele", "oco") else (p["apagado"] if not meu else p["fig"])
        d.rounded_rectangle((x0, y, x0 + bw, y + bh), radius=32, fill=cor)
        for k, lin in enumerate(linhas):
            d.text((x0 + 30, y + 12 + 76 * k), lin, font=fonte, fill=p["fundo"] if meu else p["fig"])
        y += bh + 30


def _relogio(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    hora, vira = cena.get("hora", "03:16"), cena.get("vira")
    virou = bool(vira) and t > dur * 0.5
    txt = vira if virou else hora
    if not virou and (t % 1) < 0.5:
        txt = txt.replace(":", " ")
    cor = p["acento"] if virou else p["fig"]
    escala = 1.0 + (0.12 * max(0, 1 - (t - dur * 0.5) * 4) if virou else 0)
    _centro_texto(d, W / 2, H * 0.43, txt, _f(int(250 * escala), True), cor)


def _andares(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    total, voce = int(cena.get("andares", 12)), int(cena.get("voce", 11))
    de, ate = int(cena.get("de", 1)), int(cena.get("ate", voce))
    x0, x1, base, alt = W * 0.3, W * 0.62, H * 0.82, H * 0.62
    h1 = alt / total
    for k in range(total):
        y = base - (k + 1) * h1
        d.rectangle((x0, y, x1, y + h1 - 6), outline=p["apagado"], width=3)
        d.text((x0 - 70, y + h1 * 0.25), f"{k + 1}º", font=_f(30, True), fill=p["apagado"])
        if k + 1 == voce:
            d.rounded_rectangle((x1 - 150, y + 12, x1 - 20, y + h1 - 18), radius=10, fill=p["acento2"])
            d.text((x1 - 140, y + 14), "VOCÊ", font=_f(30), fill=p["fundo"])
    prog = _suave(t / max(0.1, dur * 0.85))
    atual = de + (ate - de) * prog
    y = base - atual * h1 + h1 * 0.15
    d.rounded_rectangle((x0 + 30, y, x0 + 110, y + h1 * 0.7), radius=8, fill=p["acento"])
    _centro_texto(d, W * 0.82, H * 0.22, f"{int(round(atual)):02d}", _f(150, True), p["acento"])
    d.polygon([(W * 0.82 - 30, H * 0.13), (W * 0.82 + 30, H * 0.13), (W * 0.82, H * 0.13 - 40)], fill=p["acento"])


def _mapa(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    for k in range(-2, 9):                               # ruas
        y = H * 0.2 + k * 190
        d.line((0, y, W, y), fill=p["fundo2"], width=40)
        x = k * 190 + 60
        d.line((x, H * 0.12, x, H * 0.85), fill=p["fundo2"], width=40)
    destino = (W * 0.7, H * 0.32)
    origem = (W * 0.18, H * 0.78)
    pts = [origem, (origem[0], H * 0.5), (destino[0], H * 0.5), destino]
    d.line(pts, fill=p["apagado"], width=10)
    prog = _suave(t / max(0.1, dur * 0.95))
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(3)]
    alvo = prog * sum(segs)
    pos = pts[0]
    for i, s in enumerate(segs):
        if alvo <= s:
            f = alvo / s
            pos = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
            break
        alvo -= s
        pos = pts[i + 1]
    r = 26 + 6 * math.sin(t * 6)
    d.ellipse((pos[0] - r, pos[1] - r, pos[0] + r, pos[1] + r), fill=p["acento"])
    d.ellipse((destino[0] - 30, destino[1] - 30, destino[0] + 30, destino[1] + 30), fill=p["acento2"])
    d.text((destino[0] - 60, destino[1] - 95), "VOCÊ", font=_f(44), fill=p["acento2"])
    if cena.get("eta"):
        mm, ss = (int(x) for x in str(cena["eta"]).split(":"))
        resto = max(0, mm * 60 + ss - int(t * 7))
        caixa = (W / 2 - 230, H * 0.86, W / 2 + 230, H * 0.86 + 150)
        d.rounded_rectangle(caixa, radius=24, fill=p["fundo"], outline=p["acento"], width=5)
        _centro_texto(d, W / 2, H * 0.86 + 45, cena.get("rotulo", "CHEGANDO EM"), _f(32), p["fig"])
        _centro_texto(d, W / 2, H * 0.86 + 105, f"{resto // 60:02d}:{resto % 60:02d}", _f(56, True), p["acento"])


def _regra(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    entra = _suave(t / 0.35)
    y = H * 0.36 - (1 - entra) * 120
    caixa = (W / 2 - 300, y, W / 2 + 300, y + 190)
    d.rounded_rectangle(caixa, radius=20, fill=p["fig"])
    _centro_texto(d, W / 2, y + 95, f"REGRA {cena.get('n', 1)}", _f(96), p["fundo"])
    texto = str(cena.get("texto", "")).upper()
    mostra = texto[:int(len(texto) * min(1.0, max(0.0, (t - 0.3) / max(0.3, dur * 0.5))))]
    for k, lin in enumerate(mostra.split("|")):
        _centro_texto(d, W / 2, y + 300 + k * 80, lin.strip(), _f(60, True), p["acento2"])


def _porta(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    sx = 0
    if cena.get("batendo"):
        fase = t % 1.1
        if fase < 0.45 and int(fase / 0.15) % 2 == 0:
            sx = 7
    x0, y0, x1, y1 = W * 0.29 + sx, H * 0.16, W * 0.71 + sx, H * 0.7
    d.rectangle((x0 - 26, y0 - 26, x1 + 26, y1), fill=p["apagado"])
    if cena.get("aberta"):
        d.rectangle((x0, y0, x1, y1), fill=(0, 0, 0))
        d.rectangle((x0 + (x1 - x0) * 0.3, y0, x1, y1), fill=p["fig"])
    else:
        d.rectangle((x0, y0, x1, y1), fill=p["fig"])
        for yy in (0.18, 0.55):
            d.rectangle((x0 + 50, y0 + (y1 - y0) * yy, x1 - 50, y0 + (y1 - y0) * (yy + 0.3)), outline=p["fundo2"], width=5)
        d.ellipse((W / 2 - 22 + sx, y0 + 150, W / 2 + 22 + sx, y0 + 194), fill=p["fundo"])     # olho mágico
        d.ellipse((x1 - 90, H * 0.5, x1 - 50, H * 0.5 + 40), fill=p["acento2"])                # maçaneta
    d.rectangle((0, y1, W, H), fill=p["fundo"])
    if cena.get("luz"):
        brilho = 0.75 + 0.25 * math.sin(t * 3)
        cor = tuple(int(c * brilho) for c in p["acento2"])
        d.rectangle((x0, y1, x1, y1 + 14), fill=cor)
        if cena.get("pes"):
            for px in (W / 2 - 80, W / 2 + 20):
                d.rectangle((px, y1, px + 60, y1 + 14), fill=(0, 0, 0))


def _olho_magico(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    cx, cy, r = W / 2, H * 0.44, 470
    d.rectangle((0, 0, W, H), fill=(0, 0, 0))
    lente = Image.new("RGB", (W, H), p["fundo2"])
    dl = ImageDraw.Draw(lente)
    for k in range(40):                                   # neve caindo
        rnd = random.Random(k)
        x = rnd.random() * W
        y = (rnd.random() * H + t * (80 + rnd.random() * 80)) % H
        dl.ellipse((x - 4, y - 4, x + 4, y + 4), fill=p["apagado"])
    fig = cena.get("figura", "pessoa")
    if fig != "ninguem":
        oco = fig == "oco"
        hx, hy, rr = _pessoa(dl, cx, cy + r * 1.25, r * 1.55, p["fig"] if not oco else (190, 200, 220), t, "parado", oco, p["fundo2"])
        if cena.get("vapor") and not oco:                 # gente solta vapor no frio
            fase = (t * 0.8) % 1
            vx = hx + rr * 0.2 + fase * 110
            dl.ellipse((vx - 30 - fase * 40, hy + rr * 0.55 - fase * 60, vx + 30 + fase * 40, hy + rr * 0.55 - fase * 60 + 60 + fase * 40),
                       outline=(220, 228, 240), width=4)
        if cena.get("geada"):
            derrete = cena.get("derrete") and not oco
            a = 1 - _suave((t - dur * 0.3) / max(0.3, dur * 0.5)) if derrete else 1
            if a > 0.05:
                for k in range(16):
                    ang = math.pi + k * math.pi / 15
                    gx, gy = hx + math.cos(ang) * rr * 1.02, hy + math.sin(ang) * rr * 1.02
                    tam = 10 * a
                    dl.line((gx - tam, gy, gx + tam, gy), fill=(255, 255, 255), width=3)
                    dl.line((gx, gy - tam, gx, gy + tam), fill=(255, 255, 255), width=3)
            elif derrete:
                for k in range(5):
                    gx = hx - rr * 0.8 + k * rr * 0.4
                    gy = hy - rr * 0.6 + ((t * 120 + k * 40) % 140)
                    dl.ellipse((gx - 7, gy - 10, gx + 7, gy + 10), fill=(170, 200, 255))
    mascara = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mascara).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    if cena.get("embaca"):
        a = _suave((t - 0.3) / max(0.3, dur * 0.6))
        lente = Image.blend(lente, Image.new("RGB", (W, H), (200, 205, 215)), 0.55 * a)
    img.paste(lente, (0, 0), mascara)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=p["apagado"], width=26)


def _silhueta(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    chao = H * 0.74
    d.line((0, chao, W, chao), fill=p["apagado"], width=6)
    acao = cena.get("acao", "parado")
    x = W * 0.45
    if acao == "andando":
        x = W * 0.2 + W * 0.5 * _suave(t / max(0.1, dur))
    if acao == "escondido":
        d.rectangle((W * 0.18, chao - 520, W * 0.5, chao), fill=p["apagado"])
        x = W * 0.42
    _pessoa(d, x, chao, 560, p["fig"], t, acao, False, p["fundo"])
    if cena.get("outra"):
        a = _suave(t / max(0.1, dur * 0.6))
        cor = tuple(int(f + (c - f) * a) for c, f in zip(p["fig"], p["fundo"]))
        _pessoa(d, W * 0.84, chao, 560, cor, t, "parado", True, p["fundo"])


def _texto(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    texto = str(cena.get("texto", "")).upper()
    mostra = texto[:int(len(texto) * min(1.0, t / max(0.3, dur * 0.45)))]
    linhas = mostra.split("|")
    tam = 104                                           # diminui a letra até a linha mais longa caber na tela
    while tam > 56 and max(d.textlength(lin.strip(), font=_f(tam)) for lin in texto.split("|")) > W * 0.88:
        tam -= 6
    for k, lin in enumerate(linhas):
        _centro_texto(d, W / 2, H * 0.42 + (k - (len(texto.split("|")) - 1) / 2) * tam * 1.25, lin.strip(), _f(tam),
                      p["acento"] if k == len(linhas) - 1 else p["fig"])


QUADROS = {"ligacao": _ligacao, "chat": _chat, "relogio": _relogio, "andares": _andares, "mapa": _mapa,
           "regra": _regra, "porta": _porta, "olho_magico": _olho_magico, "silhueta": _silhueta, "texto": _texto}


# ---------------------------------------------------------------- quadros de ciência (canal E Se Fosse Real?)
OCEANO, TERRA_COR = (38, 112, 206), (72, 170, 96)


def _globo(d, cx, cy, r, t, gira=1.0):
    from . import globo
    if globo.tem_mapa():                                # Terra com os continentes de verdade (começa no Brasil)
        tr = globo.terra(r, lon=-0.9 - t * 0.35 * gira, nuvens=t * 0.25, inclina=0.3)
        d._image.paste(tr, (int(cx - tr.width / 2), int(cy - tr.height / 2)), tr)
        return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=OCEANO)
    for k in range(5):                                  # continentes simples andando com a rotação
        rnd = random.Random(k * 7)
        lat = (rnd.random() - 0.5) * 1.4
        lon = (rnd.random() * 2 * math.pi + t * 0.6 * gira) % (2 * math.pi)
        if math.cos(lon) < 0:
            continue
        x = cx + r * math.sin(lon) * math.cos(lat)
        y = cy - r * math.sin(lat)
        tam = r * (0.18 + rnd.random() * 0.14) * (0.4 + 0.6 * math.cos(lon))
        d.ellipse((x - tam, y - tam * 0.7, x + tam, y + tam * 0.7), fill=TERRA_COR)
    for k in range(1, 4):                               # paralelos
        yy = cy - r + k * r / 2
        meia = math.sqrt(max(0, r * r - (yy - cy) ** 2))
        d.line((cx - meia, yy, cx + meia, yy), fill=(255, 255, 255, 60), width=2)


def _planeta(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(90):                                 # estrelas
        rnd = random.Random(k)
        x, y = rnd.random() * W, rnd.random() * H
        b = 120 + int(120 * abs(math.sin(t * 2 + k)))
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(b, b, b))
    cx, cy, r = W / 2, H * 0.45, 330
    gira = 1.0
    if cena.get("para"):                                # a rotação freia até parar
        gira = max(0.0, 1 - t / max(0.1, dur * 0.6))
    _globo(d, cx, cy, r, t if not cena.get("para") else min(t, dur * 0.6) * 0.5, gira)
    if cena.get("lua", True) is not False and not cena.get("sem_terra_lua"):
        a = t * 0.5
        lx, ly = cx + math.cos(a) * 470, cy + math.sin(a) * 160
        alfa = 255
        if cena.get("some_lua"):
            alfa = int(255 * max(0.0, 1 - t / max(0.1, dur * 0.6)))
        if alfa > 5:
            d.ellipse((lx - 60, ly - 60, lx + 60, ly + 60), fill=(220, 220, 228, alfa))
    if cena.get("balanca") or cena.get("eixo"):         # eixo da Terra; "balanca": true faz ele bambolear
        ang = math.radians(23.5 + (math.sin(t * 2.2) * 18 if cena.get("balanca") else 0))
        dx, dy = math.sin(ang) * r * 1.35, math.cos(ang) * r * 1.35
        d.line((cx - dx, cy + dy, cx + dx, cy - dy), fill=p["acento"], width=10)
    if cena.get("vento"):                               # linhas de vento varrendo para leste
        for k in range(10):
            y = cy - r * 0.8 + k * r * 0.18
            x = (t * 900 + k * 170) % (W + 400) - 200
            d.line((x, y, x + 160, y), fill=p["acento2"], width=8)
    if cena.get("ponto"):                               # um ponto pulsando: "todo mundo aqui"
        px_, py_ = cx - r * 0.28, cy - r * 0.32
        pul = 1 + 0.25 * math.sin(t * 6)
        d.ellipse((px_ - 16, py_ - 16, px_ + 16, py_ + 16), fill=p["acento"])
        for k in range(2):
            rr = (40 + k * 30) * pul
            d.ellipse((px_ - rr, py_ - rr, px_ + rr, py_ + rr), outline=p["acento"][:3] + (200 - k * 80,), width=6)
    if cena.get("seta"):                                # seta empurrando a Terra para baixo (quase nada)
        y0 = cy - r - 230 + math.sin(t * 5) * 14
        d.rectangle((cx - 22, y0, cx + 22, y0 + 120), fill=p["acento"])
        d.polygon([(cx - 60, y0 + 115), (cx + 60, y0 + 115), (cx, y0 + 190)], fill=p["acento"])
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * (0.7 if cena.get("seta") else 0.16), str(cena["rotulo"]).upper(),
                      _fit(d, str(cena["rotulo"]).upper(), 60), p["acento"])


def _terra_corte(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    cx, cy, r = W / 2, H * 0.46, 470
    camadas = [(1.0, (150, 96, 60)), (0.97, (205, 90, 40)), (0.55, (240, 150, 40)), (0.19, (255, 230, 120))]
    for f, cor in camadas:
        d.ellipse((cx - r * f, cy - r * f, cx + r * f, cy + r * f), fill=cor)
    if cena.get("buraco", True):
        d.rectangle((cx - 22, cy - r - 30, cx + 22, cy + r + 30), fill=(10, 10, 14))
        prog = cena.get("de", 0.0) + (cena.get("ate", 1.0) - cena.get("de", 0.0)) * _suave(t / max(0.1, dur * 0.9))
        y = cy - r + prog * 2 * r
        cena["_alvo"] = (cx / W, y / H)                  # para a câmera seguir quem cai ("seguir": true)
        d.ellipse((cx - 18, y - 18, cx + 18, y + 18), fill=p["fig"])
        d.ellipse((cx - 7, y - 30, cx + 7, y - 16), fill=p["fig"])
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * 0.83, str(cena["rotulo"]).upper(), _f(64), p["acento"])


def _espaco(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    for k in range(120):
        rnd = random.Random(k)
        x, y = rnd.random() * W, rnd.random() * H
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(200, 205, 220))
    _globo(d, W * 0.8, H * 0.95, 520, t * 0.3)
    ax, ay = W / 2 + math.sin(t * 0.8) * 40, H * 0.44 + math.cos(t * 0.6) * 30
    branco, cinza, sombra = (240, 243, 250), (190, 198, 214), (150, 158, 178)
    braco = math.sin(t * 1.4) * 18
    d.rounded_rectangle((ax - 150, ay - 40, ax - 70, ay + 150), radius=30, fill=cinza)          # mochila
    d.rounded_rectangle((ax - 110, ay - 30, ax + 110, ay + 210), radius=70, fill=branco)        # corpo
    d.rounded_rectangle((ax - 60, ay + 40, ax + 60, ay + 110), radius=14, fill=sombra)           # painel
    for k, cor in enumerate(((232, 44, 56), (86, 214, 255), (255, 196, 36))):
        d.ellipse((ax - 40 + k * 30, ay + 62, ax - 22 + k * 30, ay + 80), fill=cor)
    d.rounded_rectangle((ax - 175, ay - 10 + braco, ax - 95, ay + 150 + braco), radius=40, fill=branco)  # braços
    d.rounded_rectangle((ax + 95, ay - 10 - braco, ax + 175, ay + 150 - braco), radius=40, fill=branco)
    d.rounded_rectangle((ax - 95, ay + 180, ax - 15, ay + 330), radius=40, fill=branco)         # pernas
    d.rounded_rectangle((ax + 15, ay + 180, ax + 95, ay + 330), radius=40, fill=branco)
    d.rounded_rectangle((ax - 100, ay + 300, ax - 10, ay + 345), radius=20, fill=cinza)
    d.rounded_rectangle((ax + 10, ay + 300, ax + 100, ay + 345), radius=20, fill=cinza)
    hx, hy, hr = ax, ay - 120, 125
    if cena.get("sem_capacete"):                                                                # rosto à mostra
        d.ellipse((hx - hr * 0.78, hy - hr * 0.8, hx + hr * 0.78, hy + hr * 0.8), fill=(240, 200, 170))
        d.pieslice((hx - hr * 0.82, hy - hr * 0.88, hx + hr * 0.82, hy + hr * 0.5), 180, 360, fill=(70, 45, 30))
        for s_ in (-1, 1):
            d.ellipse((hx + s_ * 32 - 14, hy - 4, hx + s_ * 32 + 14, hy + 30), fill=(255, 255, 255))
            d.ellipse((hx + s_ * 32 - 7, hy + 6, hx + s_ * 32 + 7, hy + 22), fill=(20, 20, 30))
        d.ellipse((hx - 22, hy + 48, hx + 22, hy + 80), fill=(120, 40, 40))                       # boca aberta
    else:
        d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=branco)
        d.rounded_rectangle((hx - hr * 0.72, hy - hr * 0.5, hx + hr * 0.72, hy + hr * 0.5), radius=60, fill=p["fundo2"])
        d.ellipse((hx - hr * 0.5, hy - hr * 0.35, hx - hr * 0.2, hy - hr * 0.1), fill=p["acento2"])
    if cena.get("segundos"):
        resto = max(0, int(cena["segundos"]) - int(t * 3))
        _centro_texto(d, W / 2, H * 0.2, f"{resto:02d}s", _f(130, True), p["acento"])


def _numero(img, cena, t, dur, n, p):
    if cena.get("atras"):                                  # o cenário do vídeo atrás, escurecido, para o número saltar
        atras = dict(cena["atras"])
        QUADROS.get(atras.get("quadro", "texto"), _texto)(img, atras, t, dur, n, p)
        dd = ImageDraw.Draw(img, "RGBA")
        dd.rectangle((0, 0, W, H), fill=(6, 12, 32, 150))
        dd.rounded_rectangle((W * 0.12, H * 0.25, W * 0.88, H * 0.55), radius=60, fill=(8, 18, 46, 170))
    d = ImageDraw.Draw(img)
    de, ate = float(cena.get("de", 0)), float(cena.get("ate", 100))
    v = de + (ate - de) * _suave(t / max(0.1, dur * 0.7))
    inteiro = float(ate).is_integer() and float(de).is_integer()
    txt = f"{v:.0f}" if cena.get("ano") else f"{v:,.0f}".replace(",", ".") if inteiro else f"{v:,.1f}".replace(",", "#").replace(".", ",").replace("#", ".")
    if cena.get("antes"):                                  # palavra pequena antes do número ("QUASE", "MAIS DE")
        _centro_texto(d, W / 2, H * 0.3, str(cena["antes"]).upper(), _f(64), p["acento2"])
    _centro_texto(d, W / 2, H * 0.38, txt, _f(230, True), p["acento"])
    if cena.get("unidade"):
        _centro_texto(d, W / 2, H * 0.49, str(cena["unidade"]).upper(), _f(70), p["fig"])
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * 0.58, str(cena["rotulo"]).upper(), _f(48), p["acento2"])


def _comparar(img, cena, t, dur, n, p):
    d = ImageDraw.Draw(img)
    itens = cena.get("itens") or []
    if not itens:
        return
    maior = max(float(v) for _, v in itens)
    x0, larg = W * 0.12, W * 0.76
    y = H * 0.3
    for k, (nome, v) in enumerate(itens):
        cresce = _suave((t - k * 0.35) / max(0.2, dur * 0.5))
        w = larg * float(v) / maior * cresce
        cor = p["acento"] if k == len(itens) - 1 else p["apagado"]
        d.text((x0, y), str(nome).upper(), font=_f(46), fill=p["fig"])
        d.rounded_rectangle((x0, y + 70, x0 + max(20, w), y + 160), radius=20, fill=cor)
        if cena.get("numeros", True):                     # "numeros": false quando a narração não fala os valores
            num = f"{float(v) * cresce:,.0f}".replace(",", ".") + " " + str(cena.get("unidade", ""))
            d.text((x0 + 10, y + 175), num, font=_f(44, True), fill=cor)
        y += 330


def _carro(d, x, y, w, cor, freio=False):
    h = w * 0.42
    d.rounded_rectangle((x - w / 2, y - h, x + w / 2, y), radius=int(w * 0.12), fill=cor)
    d.rounded_rectangle((x - w * 0.32, y - h * 1.55, x + w * 0.3, y - h * 0.9), radius=int(w * 0.1), fill=cor)
    d.rounded_rectangle((x - w * 0.26, y - h * 1.42, x + w * 0.24, y - h * 1.0), radius=int(w * 0.06), fill=(30, 50, 90))
    for s_ in (-1, 1):
        d.ellipse((x + s_ * w * 0.3 - w * 0.1, y - w * 0.1, x + s_ * w * 0.3 + w * 0.1, y + w * 0.1), fill=(20, 20, 26))
    if freio:                                                      # luz de freio acesa
        d.rectangle((x - w / 2, y - h * 0.75, x - w / 2 + w * 0.08, y - h * 0.45), fill=(255, 40, 40))
        d.rectangle((x + w / 2 - w * 0.08, y - h * 0.75, x + w / 2, y - h * 0.45), fill=(255, 40, 40))


def _multidao(img, cena, t, dur, n, p):
    """Multidão em fileiras (do fundo, pequenas, à frente, grandes), cada pessoa de uma cor. "pulando" (padrão: sim),
    "ondas": o som do pulo se espalhando; "celulares": todo mundo com o celular aceso e "SEM SINAL";
    "andando": a multidão se arrastando para o lado; "transito": estrada lotada de carros parados; "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    if cena.get("transito"):
        hz = H * 0.3
        d.rectangle((0, hz, W, H), fill=(40, 70, 50))
        d.polygon([(W * 0.44, hz), (W * 0.56, hz), (W * 1.25, H), (-W * 0.25, H)], fill=(52, 56, 66))
        for k in range(14):                                        # fileiras de carros até o horizonte
            f_ = (k / 14) ** 1.6
            y = H - f_ * (H - hz) - 40
            esc = 1 - f_ * 0.92
            larg_pista = (W * 1.5) * esc
            for faixa in range(-2, 3):
                x = W / 2 + faixa * larg_pista / 5 + math.sin(k * 3 + faixa) * 8 * esc
                rnd = random.Random(k * 10 + faixa)
                cor = [p["acento"], p["acento2"], (235, 235, 240), (200, 60, 60), (90, 120, 200)][rnd.randrange(5)]
                _carro(d, x, y, 150 * esc, cor, freio=(math.sin(t * 4 + k + faixa) > 0))
        if cena.get("rotulo"):
            _centro_texto(d, W / 2, H * 0.17, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 62), p["acento"])
        return
    chao = H * 0.72
    d.rectangle((0, chao, W, H), fill=tuple(int(c * 0.6) for c in p["fundo2"]))
    cores = [p["acento"], p["acento2"], p["fig"], (232, 90, 80), (150, 220, 140), (200, 160, 255)]
    pulando = cena.get("pulando", True)
    desloca = (t * 40) if cena.get("andando") else 0
    filas = 7
    for linha in range(filas):                                     # do fundo para a frente
        prof = linha / (filas - 1)                                 # 0 = fundo, 1 = frente
        alt = 90 + 170 * prof
        y_base = H * 0.5 + (chao - H * 0.5) * prof
        passo = alt * 0.62
        qtd = int(W / passo) + 3
        for k in range(qtd):
            rnd = random.Random(linha * 100 + k)
            x = (k * passo + (linha % 2) * passo / 2 + desloca * (0.5 + prof) - passo) % (W + passo * 2) - passo
            fase = rnd.random() * 0.25
            pulo = max(0.0, math.sin((t - fase) * 3.2)) * alt * 0.45 if pulando else 0
            cor = cores[rnd.randrange(len(cores))]
            cor = tuple(int(c * (0.55 + 0.45 * prof)) for c in cor)
            hx, hy, r = _pessoa(d, x, y_base - pulo, alt, cor, t, "andando" if cena.get("andando") else "parado",
                                False, p["fundo"], olhos=prof > 0.6)
            if cena.get("celulares"):                              # celular aceso na frente do rosto
                cw, ch = r * 0.9, r * 1.5
                d.rounded_rectangle((hx - cw / 2, hy + r * 0.2, hx + cw / 2, hy + r * 0.2 + ch), radius=int(cw * 0.2),
                                    fill=(20, 20, 30), outline=(120, 200, 255), width=max(2, int(r * 0.08)))
                d.rectangle((hx - cw * 0.35, hy + r * 0.35, hx + cw * 0.35, hy + r * 0.05 + ch), fill=(120, 200, 255, 200))
    if cena.get("ondas"):                                          # o barulho se espalhando
        for k in range(4):
            f_ = ((t * 0.7 + k / 4) % 1)
            rr = 80 + f_ * 700
            yc = H * 0.47
            d.arc((W / 2 - rr, yc - rr * 0.7, W / 2 + rr, yc + rr * 0.7), 195, 345,
                  fill=p["acento"][:3] + (int(255 * (1 - f_)),), width=14)
    if cena.get("celulares") and cena.get("sem_sinal"):           # ícone de sinal riscado
        cx, cy = W / 2, H * 0.3
        for k in range(4):
            hh = 40 + k * 40
            d.rounded_rectangle((cx - 110 + k * 60, cy + 80 - hh, cx - 70 + k * 60, cy + 80), radius=8, fill=p["apagado"])
        if (t % 0.8) < 0.55:
            d.line((cx - 140, cy - 110, cx + 140, cy + 110), fill=(232, 44, 56), width=18)
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * (0.42 if cena.get("sem_sinal") else 0.3), str(cena["rotulo"]).upper(),
                      _fit(d, str(cena["rotulo"]).upper(), 70), p["acento"])


def _estrelas(d, t, n=110):
    for k in range(n):
        rnd = random.Random(k)
        x, y = rnd.random() * W, rnd.random() * H
        b = 120 + int(120 * abs(math.sin(t * 2 + k)))
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(b, b, b))


def _sol(img, cena, t, dur, n, p):
    """O Sol no meio e a Terra em órbita. "apaga": o Sol se apaga; "apagado": já começa apagado;
    "onda": a última luz sai do Sol e chega à Terra; "tangente": a Terra sai pela tangente, em linha reta;
    "so_terra": só a Terra, grande; "congela": a Terra vai ficando branca de gelo; "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    _estrelas(d, t)
    cx, cy, ro = W / 2, H * 0.47, 370
    if cena.get("so_terra"):
        r = 300
        _globo(d, cx, cy, r, t * 0.6)
        if cena.get("congela"):
            gelo = _suave(t / max(0.1, dur * 0.8))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(235, 245, 255, int(215 * gelo)))
            for k in range(14):                            # rachaduras de gelo aparecendo
                rnd = random.Random(k * 3)
                if rnd.random() > gelo:
                    continue
                a0, l0 = rnd.random() * 2 * math.pi, rnd.random() * r * 0.8
                x1, y1 = cx + math.cos(a0) * l0, cy + math.sin(a0) * l0
                a1 = a0 + (rnd.random() - 0.5) * 2
                d.line((x1, y1, x1 + math.cos(a1) * 90, y1 + math.sin(a1) * 90), fill=(150, 190, 230, 255), width=5)
    else:
        luz = 1.0
        if cena.get("apagado"):
            luz = 0.0
        elif cena.get("apaga"):
            luz = 1 - _suave((t - dur * 0.4) / max(0.1, dur * 0.3))   # brilha um pouco antes de apagar
        rs = 120
        if luz > 0.02:                                     # brilho em camadas
            for k in range(6, 0, -1):
                rr = rs * (1 + k * 0.22)
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=p["acento"][:3] + (int(30 * luz),))
        base = tuple(int(40 + (c - 40) * luz) for c in p["acento"])
        d.ellipse((cx - rs, cy - rs, cx + rs, cy + rs), fill=base,
                  outline=(90, 100, 130) if luz < 0.5 else None, width=4)
        a0 = cena.get("angulo", math.pi / 2 if cena.get("tangente") else -0.6)
        for k in range(0, 360, 6):                         # a órbita, tracejada
            d.arc((cx - ro, cy - ro, cx + ro, cy + ro), k, k + 3, fill=(120, 140, 190, 150), width=3)
        if cena.get("onda"):                               # a última luz viajando até a Terra
            rw = rs + (ro - rs) * min(1.0, t / max(0.1, dur * 0.75))
            d.ellipse((cx - rw, cy - rw, cx + rw, cy + rw), outline=p["acento"][:3] + (230,), width=10)
        if cena.get("tangente"):                           # sai em linha reta, para onde estava indo
            ex, ey = cx + math.cos(a0) * ro, cy + math.sin(a0) * ro
            tx, ty = -math.sin(a0), math.cos(a0)
            s_ = t * 90
            for k in range(0, int(s_), 30):
                d.ellipse((ex + tx * k - 4, ey + ty * k - 4, ex + tx * k + 4, ey + ty * k + 4), fill=p["acento2"])
            ex, ey = ex + tx * s_, ey + ty * s_
        else:
            a = a0 + t * 0.35
            ex, ey = cx + math.cos(a) * ro, cy + math.sin(a) * ro
        _globo(d, ex, ey, 62, t)
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * 0.17, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 64), p["acento"])


def _fit(d, txt, px):
    """Fonte que cabe na largura da tela (com margem)."""
    while px > 30 and d.textlength(txt, font=_f(px)) > W * 0.86:
        px -= 4
    return _f(px)


def _mergulho(img, cena, t, dur, n, p):
    """Submarino descendo no mar. "de"/"ate": profundidade em metros (aparece no medidor); "luz": farol aceso;
    "peixe": um peixe pálido passa no farol; "pressao": setas apertando o casco; "fonte": fonte de calor no fundo;
    "escala": o mar em corte com o Everest dentro; "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    if cena.get("escala"):
        sup, fundo = H * 0.22, H * 0.86
        d.rectangle((0, 0, W, sup), fill=(140, 200, 255))
        for y in range(int(sup), int(fundo), 6):           # água escurecendo com a fundura
            f_ = (y - sup) / (fundo - sup)
            c = tuple(int(a + (b - a) * min(1, f_ * 2.2)) for a, b in zip((40, 120, 210), (3, 6, 18)))
            d.rectangle((0, y, W, y + 6), fill=c)
        d.rectangle((0, fundo, W, H), fill=(40, 34, 30))
        sobe = 1.0 if cena.get("rotulo") else _suave(t / max(0.1, dur * 0.6))
        topo = fundo - (fundo - sup) * (8.8 / 10.9) * sobe   # Everest ~8,8 km na fossa de ~10,9 km
        d.polygon([(W * 0.18, fundo), (W * 0.5, topo), (W * 0.82, fundo)], fill=(150, 150, 160))
        d.polygon([(W * 0.5, topo), (W * 0.44, topo + 90 * sobe), (W * 0.56, topo + 90 * sobe)], fill=(250, 250, 255))
        if sobe > 0.95:
            for k in range(0, int(topo - sup), 26):         # régua da água que sobra em cima
                d.line((W * 0.5 + 60, sup + k, W * 0.5 + 60, sup + k + 14), fill=p["acento"], width=6)
        if cena.get("rotulo"):
            _centro_texto(d, W / 2, sup + (topo - sup) / 2, str(cena["rotulo"]).upper(),
                          _fit(d, str(cena["rotulo"]).upper(), 58), p["acento"])
        return
    de, ate = float(cena.get("de", 0)), float(cena.get("ate", 0))
    prof = de + (ate - de) * _suave(t / max(0.1, dur * 0.8))
    esc = min(1.0, prof / 1000)
    c = tuple(int(a + (b - a) * esc) for a, b in zip((40, 120, 210), (2, 5, 14)))
    d.rectangle((0, 0, W, H), fill=c)
    vel = 1.0 if ate > de else 0.25
    for k in range(70):                                    # neve marinha subindo: dá a sensação de descer
        rnd = random.Random(k * 11)
        x = rnd.random() * W
        y = (rnd.random() * H - t * (260 * vel + rnd.random() * 80)) % H
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(200, 220, 240, 110))
    sx, sy = W / 2 + math.sin(t * 1.1) * 12, H * 0.44 + math.sin(t * 1.7) * 14
    if cena.get("pressao"):
        sx += math.sin(t * 40) * 5
    if cena.get("fonte"):                                  # chaminé no fundo soltando fumaça quente
        bx, by = W * 0.7, H * 0.9
        d.polygon([(bx - 90, H), (bx - 30, by - 180), (bx + 30, by - 180), (bx + 90, H)], fill=(60, 50, 44))
        for k in range(9):
            f_ = ((t * 0.5 + k / 9) % 1)
            rr = 30 + f_ * 90
            d.ellipse((bx - rr + math.sin(k + t) * 30, by - 200 - f_ * 600 - rr, bx + rr + math.sin(k + t) * 30,
                       by - 200 - f_ * 600 + rr), fill=(255, 140, 60, int(120 * (1 - f_))))
        d.rectangle((0, H * 0.94, W, H), fill=(40, 34, 30))
    if cena.get("luz", prof > 400):                        # farol: cone de luz para baixo
        d.polygon([(sx - 30, sy + 70), (sx + 30, sy + 70), (sx + 260, sy + 640), (sx - 260, sy + 640)],
                  fill=(255, 240, 170, 66))
    if cena.get("peixe"):
        fx = W + 160 - ((t * 220) % (W + 400))
        fy = sy + 380 + math.sin(t * 3) * 20
        d.ellipse((fx - 90, fy - 34, fx + 60, fy + 34), fill=(236, 214, 220))
        d.polygon([(fx + 50, fy), (fx + 120, fy - 40 + math.sin(t * 9) * 10), (fx + 120, fy + 40 + math.sin(t * 9) * 10)],
                  fill=(236, 214, 220))
        d.ellipse((fx - 70, fy - 12, fx - 52, fy + 6), fill=(20, 20, 30))
    _submarino(d, sx, sy, p, t, luz=False)                 # submarino com volume (o farol já foi desenhado)
    for k in range(0 if cena.get("rotulo") or cena.get("pressao") else 6):       # bolhas (sem rótulo, para não brigar com ele)
        f_ = ((t * 0.9 + k / 6) % 1)
        bx_ = sx - 60 + math.sin(k * 2 + t * 3) * 40
        d.ellipse((bx_ - 12, sy - 160 - f_ * 160 - 12, bx_ + 12, sy - 160 - f_ * 160 + 12), outline=(220, 240, 255, 180), width=4)
    if cena.get("pressao"):                                # setas apertando de todos os lados
        aperta = 30 * abs(math.sin(t * 3))
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            r1, r2 = 420 - aperta, 330 - aperta
            x1, y1 = sx + math.cos(a) * r1, sy + math.sin(a) * r1 * 0.75
            x2, y2 = sx + math.cos(a) * r2, sy + math.sin(a) * r2 * 0.75
            d.line((x1, y1, x2, y2), fill=(232, 44, 56), width=14)
            px_, py_ = -math.sin(a) * 26, math.cos(a) * 26 * 0.75
            d.polygon([(x2 - math.cos(a) * 10, y2 - math.sin(a) * 10), (x2 + math.cos(a) * 40 + px_, y2 + math.sin(a) * 30 + py_),
                       (x2 + math.cos(a) * 40 - px_, y2 + math.sin(a) * 30 - py_)], fill=(232, 44, 56))
    if cena.get("medidor", True):                          # "medidor": false esconde a fundura
        _centro_texto(d, W / 2, H * 0.2, f"{prof:,.0f} m".replace(",", "."), _f(150, True), p["fig"])
        _centro_texto(d, W / 2, H * 0.27, "DE PROFUNDIDADE", _f(44), p["acento2"])
    if cena.get("rotulo"):
        if cena.get("medidor", True):
            _centro_texto(d, W / 2, H * 0.32, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 60), p["acento"])
        else:
            _rotulo_caixa(d, H * 0.16, str(cena["rotulo"]).upper(), p)


def _astro_sprite(alt, t, cor, visor, medo=False):
    """Astronauta de pé (cabeça para cima), desenhado em 4x e reduzido: capacete com viseira e reflexo,
    mochila, painel no peito, braços e pernas articulados se debatendo, luvas e botas, contorno escuro."""
    k = 4
    u = alt * k / 100.0
    cw, ch = int(80 * u), int(104 * u)
    sp = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    ox = cw / 2 - 50 * u                                       # x em unidades 0..100, centro em 50
    oy = 2 * u

    def P(x, y):
        return ox + x * u, oy + y * u

    branco = tuple(cor[:3])
    sombra = tuple(int(c * 0.78) for c in branco)
    cinza = tuple(int(c * 0.58) for c in branco)
    linha = (14, 18, 36)
    vis = tuple(visor[:3])
    vidro = tuple(int(10 + c * 0.22) for c in vis)
    laranja = (255, 168, 72)

    def membro(a, b, c_, larg, o, cor_):
        pts = [P(*a), P(*b), P(*c_)]
        w_ = (larg + 2 * o) * u
        d.line(pts, fill=cor_, width=int(w_), joint="curve")
        for q in pts:
            r_ = w_ / 2
            d.ellipse((q[0] - r_, q[1] - r_, q[0] + r_, q[1] + r_), fill=cor_)

    def bola(x, y, r, o, cor_):
        x, y = P(x, y)
        r = (r + o) * u
        d.ellipse((x - r, y - r, x + r, y + r), fill=cor_)

    def caixa(x0, y0, x1, y1, rr, o, cor_):
        a, b = P(x0 - o, y0 - o)
        c_, e = P(x1 + o, y1 + o)
        d.rounded_rectangle((a, b, c_, e), radius=int((rr + o) * u), fill=cor_)

    def ang(x, y, graus, comp):
        r_ = math.radians(graus)
        return (x + math.cos(r_) * comp, y + math.sin(r_) * comp)

    s1, s2 = math.sin(t * 2.3), math.sin(t * 1.7 + 1.1)
    # braços se debatendo (graus com y para baixo: 180 = esquerda, 270 = para cima)
    omb_e, omb_d = (37, 43), (63, 43)
    cot_e = ang(*omb_e, 200 + 22 * s1, 15)
    mao_e = ang(*cot_e, 245 + 25 * s1, 13)
    cot_d = ang(*omb_d, 340 - 22 * s2, 15)
    mao_d = ang(*cot_d, 295 - 25 * s2, 13)
    # pernas pedalando de leve
    qua_e, qua_d = (44, 66), (56, 66)
    joe_e = ang(*qua_e, 100 + 10 * s2, 15)
    pe_e = ang(*joe_e, 80 + 8 * s2, 14)
    joe_d = ang(*qua_d, 75 - 10 * s1, 15)
    pe_d = ang(*joe_d, 95 - 8 * s1, 14)

    for o, fase in ((1.8, "linha"), (0.0, "cor")):
        c = (lambda x: linha) if fase == "linha" else (lambda x: x)
        caixa(27, 36, 57, 64, 6, o, c(cinza))                           # mochila (aparece de lado)
        membro(qua_e, joe_e, pe_e, 11, o, c(branco))
        membro(qua_d, joe_d, pe_d, 11, o, c(branco))
        for pe in (pe_e, pe_d):                                         # botas
            bola(pe[0], pe[1] + 1, 6.5, o, c(cinza))
        caixa(34, 37, 66, 69, 10, o, c(branco))                         # tronco
        membro(omb_e, cot_e, mao_e, 9.5, o, c(branco))
        membro(omb_d, cot_d, mao_d, 9.5, o, c(branco))
        for m in (mao_e, mao_d):                                        # luvas
            bola(m[0], m[1], 5.8, o, c(cinza))
        bola(50, 22, 19, o, c(branco))                                  # capacete
        bola(31.5, 23, 3.4, o, c(cinza))
        bola(68.5, 23, 3.4, o, c(cinza))
    # detalhes por cima
    caixa(59, 40, 66, 67, 6, 0, sombra)                                 # sombra no lado do tronco
    caixa(34, 63, 66, 66.5, 1.5, 0, cinza)                              # cinto
    for m, cot in ((mao_e, cot_e), (mao_d, cot_d)):                     # faixa laranja no antebraço
        mx, my = cot[0] + (m[0] - cot[0]) * 0.45, cot[1] + (m[1] - cot[1]) * 0.45
        bola(mx, my, 4.9, 0, laranja)
    caixa(42, 46, 58, 56, 2.5, 0, cinza)                                # painel do peito
    for i, cc in enumerate(((232, 44, 56), vis, (255, 196, 36))):
        bola(45.5 + i * 4.5, 51, 1.6, 0, cc)
    # viseira: vidro escuro com borda da cor do visor, reflexo laranja do disco e brilho branco
    a, b = P(36, 12)
    c_, e = P(66, 33)
    d.ellipse((a - 1.2 * u, b - 1.2 * u, c_ + 1.2 * u, e + 1.2 * u), fill=vis)
    d.ellipse((a, b, c_, e), fill=vidro)
    d.arc((a + 1.5 * u, b + 1.5 * u, c_ - 1.5 * u, e - 1.5 * u), -20, 40, fill=laranja, width=int(2.2 * u))   # reflexo do disco na borda
    if medo:                                                            # rosto apavorado atrás da viseira (thumb)
        for ex in (45.5, 56):
            x_, y_ = P(ex, 21)
            d.ellipse((x_ - 4.2 * u, y_ - 4.8 * u, x_ + 4.2 * u, y_ + 4.8 * u), fill=(255, 255, 255))
            d.ellipse((x_ - 1.5 * u, y_ - 1.2 * u, x_ + 1.5 * u, y_ + 1.8 * u), fill=(10, 12, 24))
            d.line((x_ - 4 * u, y_ - 7.5 * u, x_ + 3 * u, y_ - 6 * u if ex < 50 else y_ - 8.5 * u), fill=(10, 12, 24), width=int(1.3 * u))
        x_, y_ = P(51, 29)
        d.ellipse((x_ - 2.6 * u, y_ - 2.4 * u, x_ + 2.6 * u, y_ + 2.6 * u), fill=(60, 14, 24))
    hx, hy = P(43, 16.5)
    d.ellipse((hx - 3.6 * u, hy - 2.2 * u, hx + 3.6 * u, hy + 2.2 * u), fill=(255, 255, 255))
    hx, hy = P(48.5, 15)
    d.ellipse((hx - 1.3 * u, hy - 1.0 * u, hx + 1.3 * u, hy + 1.0 * u), fill=(255, 255, 255))
    pe_y = oy + (max(pe_e[1], pe_d[1]) + 7.5) * u                       # ponto dos pés (pivô)
    return sp, k, pe_y


def _astro_mini(img, x, y, ang, tam, estica=1.0, cor=(240, 243, 250, 255), visor=(86, 214, 255, 255), t=0.0, centro=False, medo=False):
    """Astronauta visto de longe, com os pés em (x, y) e a cabeça na direção "ang" (para fora do buraco).
    "estica" > 1 alonga e afina o corpo (espaguetificação); "centro": (x, y) é o meio do corpo, não os pés."""
    alt = tam * 1.75
    sp, k, pe_y = _astro_sprite(alt, t, cor, visor, medo)
    lw = max(4, int(sp.width / k / math.sqrt(estica)))
    lh = max(6, int(sp.height / k * estica))
    sy = lh / sp.height
    sp = sp.resize((lw, lh), Image.LANCZOS)
    if cor[3] < 255:
        a = sp.getchannel("A").point(lambda v: v * cor[3] // 255)
        sp.putalpha(a)
    piv_y = (sp.height / 2) if centro else pe_y * sy                    # pivô no corte já reduzido
    dx, dy = 0.0, piv_y - sp.height / 2                                 # do centro até o pivô
    teta = -90 - math.degrees(ang) + math.sin(t * 1.1) * 6              # gira o "para cima" até "ang", balançando
    rot = sp.rotate(teta, resample=Image.BICUBIC, expand=True)
    r_ = math.radians(teta)
    rx = dx * math.cos(r_) + dy * math.sin(r_)
    ry = -dx * math.sin(r_) + dy * math.cos(r_)
    px = x - (rot.width / 2 + rx)
    py = y - (rot.height / 2 + ry)
    img.paste(rot, (int(px), int(py)), rot)


def _buraco_negro(img, cena, t, dur, n, p):
    """Buraco negro com o disco de gás. "de"/"ate" (0 longe, 1 na borda): um astronauta caindo;
    "congela": quem cai parece parar na beirada, ficando vermelho e apagando; "atravessa": passa a borda e some;
    "dentro": visão de dentro, o céu virando um círculo cada vez menor; "estica": o astronauta esticando feito macarrão
    (com "pequeno": true, um buraco negro pequeno que estica antes da borda); "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    if cena.get("dentro"):
        d.rectangle((0, 0, W, H), fill=(0, 0, 0))
        fecha = _suave(t / max(0.1, dur * 0.9))
        rr = 640 - 420 * fecha
        cx, cy = W / 2, H * 0.3
        for k in range(5, 0, -1):                                  # brilho do disco visto de dentro, em volta do furo
            r2 = rr * (1 + k * 0.05)
            d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=(255, 150, 50, 26))
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=p["fundo2"])
        for k in range(80):                                        # estrelas só dentro do círculo do céu
            rnd = random.Random(k)
            a, r_ = rnd.random() * 2 * math.pi, math.sqrt(rnd.random()) * rr * 0.92
            x, y = cx + math.cos(a) * r_, cy + math.sin(a) * r_
            b = 150 + int(100 * abs(math.sin(t * 2 + k)))
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(b, b, b))
        if cena.get("rotulo"):
            _centro_texto(d, W / 2, H * 0.66, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 60), p["acento"])
        return
    _estrelas(d, t)
    pequeno = cena.get("pequeno")
    cx, cy = W / 2, H * 0.47
    R = 62 if pequeno else 140
    from .buraco_negro import desenhar
    desenhar(img, cx, cy, R, t, 1.25 if pequeno else 1.0)
    d = ImageDraw.Draw(img, "RGBA")
    ang = math.radians(-58)                                        # o astronauta vem do alto, à direita
    if cena.get("estica") and not pequeno:                         # close: o corpo esticando
        f_ = _suave(t / max(0.1, dur * 0.85))
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(200 * min(1, f_ * 2))))
        for k in range(18):                                        # riscos de velocidade
            rnd = random.Random(k * 5)
            x = rnd.random() * W
            y = (rnd.random() * H + t * 1400) % (H + 300) - 300
            d.line((x, y, x, y + 220), fill=(255, 170, 70, 120), width=5)
        _astro_mini(img, W / 2, H * 0.48, -math.pi / 2, 150, 1 + 2.2 * f_, t=t, centro=True)
        d = ImageDraw.Draw(img, "RGBA")
    elif "de" in cena or cena.get("congela") or cena.get("atravessa"):
        longe = 3.9 if not pequeno else 7.0
        if cena.get("congela"):                                    # quase parando: aproxima cada vez mais devagar
            prog = 0.88 + 0.1 * (1 - math.exp(-t * 0.9))
        elif cena.get("atravessa"):
            prog = 0.92 + 0.28 * _suave(t / max(0.1, dur * 0.8))
        else:
            de, ate = float(cena.get("de", 0)), float(cena.get("ate", 1))
            prog = de + (ate - de) * _suave(t / max(0.1, dur * 0.9))
        dist = R * (longe - (longe - 1.0) * prog)
        x, y = cx + math.cos(ang) * dist, cy + math.sin(ang) * dist
        tam = 95 * (0.6 + 0.4 * (dist / (R * longe)))
        estica = 1.0
        if pequeno and cena.get("estica"):                         # no pequeno, estica bem antes da borda
            estica = 1 + 3.2 * _suave(prog / 0.7)
        cor, visor = (240, 243, 250, 255), (86, 214, 255, 255)
        if cena.get("congela"):                                    # vai ficando vermelho e apagado
            f_ = _suave(t / max(0.1, dur * 0.9))
            a_ = int(255 * (1 - 0.8 * f_))
            cor = (240, int(243 - 170 * f_), int(250 - 210 * f_), a_)
            visor = (120, 60, 60, a_)
        if dist < R * 1.02:                                        # passou da borda: some no escuro
            a_ = int(255 * max(0.0, (dist - R * 0.8) / (R * 0.22)))
            cor, visor = cor[:3] + (a_,), visor[:3] + (a_,)
        _astro_mini(img, x, y, ang, tam, estica, cor, visor, t=t)
        d = ImageDraw.Draw(img, "RGBA")
    if cena.get("rotulo"):                                         # embaixo do disco, longe de quem cai (que vem do alto)
        _centro_texto(d, W / 2, H * (0.17 if cena.get("estica") and not pequeno else 0.62), str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 62), p["acento"])


def _anel_pontos(d, cx, cy, rx, ry, t, metade, alfa=255, espalha=1.0, a0=0.0, faixas=5):
    """Partículas do anel em perspectiva. "espalha" (0 a 1): o quanto o anel já se fechou a partir do ângulo a0."""
    for j in range(faixas):
        for k in range(150):
            rnd = random.Random(j * 1000 + k)
            frac = rnd.random()
            a = a0 + (frac - 0.5) * 2 * math.pi * espalha + t * 0.25
            if (math.sin(a) < 0) != (metade == "tras"):
                continue
            f_r = 1 + j * 0.06 + rnd.random() * 0.04
            x, y = cx + math.cos(a) * rx * f_r, cy + math.sin(a) * ry * f_r
            tom = 190 + int(50 * rnd.random())
            s = 3 + rnd.random() * 4
            d.ellipse((x - s, y - s, x + s, y + s), fill=(tom, tom - 15, tom - 45, alfa))


def _aneis(img, cena, t, dur, n, p):
    """A Terra com um anel. "asteroide": uma rocha chegando perto; "quebra": a rocha se despedaçando;
    "forma": o anel se fechando a partir dos pedaços; "faixa": a faixa de 30° do equador com crateras aparecendo
    ("crateras": 21); "cai": pedaços caindo do anel no equador; "sombra": o Sol de lado e a sombra do anel na Terra;
    "gelo": a Terra esfriando; "some": o anel se apagando; "ceu": visto do chão, um arco cruzando o céu; "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    if cena.get("ceu"):
        chao = H * 0.72
        for y in range(0, int(chao), 8):                           # céu do fim de tarde
            f_ = y / chao
            c = tuple(int(a + (b - a) * f_) for a, b in zip((14, 30, 80), (90, 140, 200)))
            d.rectangle((0, y, W, y + 8), fill=c)
        _estrelas(d, t, 40)
        sobe = _suave(t / max(0.1, dur * 0.7))
        topo = chao - (chao - H * 0.2) * sobe                      # o arco vai subindo do horizonte
        for j in range(7):                                         # faixas do anel em arco
            rx = W * 0.75 - j * 18
            ry = (chao - topo) - j * 14
            if ry <= 10:
                continue
            tom = 215 - j * 12
            d.arc((W / 2 - rx, chao - ry, W / 2 + rx, chao + ry), 180, 360, fill=(tom, tom - 10, tom - 40, 230), width=14)
        for k in range(30):                                        # brilho correndo no anel
            a = math.radians(180 + ((k * 6 + t * 12) % 180))
            x, y = W / 2 + math.cos(a) * (W * 0.7), chao + math.sin(a) * (chao - topo - 40)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 250, 230, 200))
        d.rectangle((0, chao, W, H), fill=(20, 40, 30))
        _pessoa(d, W / 2, chao + 6, 260, (10, 18, 14), t, "parado", olhos=False)
        if cena.get("rotulo"):
            _centro_texto(d, W / 2, H * 0.13, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 60), p["acento"])
        return
    _estrelas(d, t)
    cx, cy, r = W / 2, H * 0.46, 235
    rx, ry = r * 1.75, r * 0.4                                     # o anel cabe na largura da tela
    tem_anel = not (cena.get("asteroide") or cena.get("quebra")) or cena.get("forma")
    alfa = 255
    if cena.get("some"):
        alfa = int(255 * max(0.0, 1 - t / max(0.1, dur * 0.8)))
    espalha = _suave(t / max(0.1, dur * 0.85)) if cena.get("forma") else 1.0
    a0 = -1.15                                                     # onde a rocha se quebrou (atrás, à direita)
    if cena.get("sombra"):                                         # Sol à esquerda
        for k in range(6, 0, -1):
            rr = 90 * (1 + k * 0.3)
            d.ellipse((30 - rr, cy - 530 - rr, 30 + rr, cy - 530 + rr), fill=p["acento"][:3] + (34,))
        d.ellipse((-60, cy - 620, 120, cy - 440), fill=p["acento"])
    if tem_anel:
        _anel_pontos(d, cx, cy, rx, ry, t, "tras", alfa, espalha, a0)
    _globo(d, cx, cy, r, t)
    if cena.get("sombra"):                                         # a sombra do anel cai em faixa sobre um hemisfério
        f_ = _suave(t / max(0.1, dur * 0.6))
        for k in range(3):
            yy = cy + r * (0.32 + k * 0.1)
            meia = math.sqrt(max(0, r * r - (yy - cy) ** 2))
            d.line((cx - meia, yy, cx + meia, yy), fill=(0, 0, 20, int(200 * f_)), width=30)
    if cena.get("gelo"):
        g = _suave(t / max(0.1, dur * 0.8))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(235, 245, 255, int(170 * g)))
        h_ = r * (0.3 + 0.45 * g)                                  # calotas de gelo crescendo dos polos
        for yy in range(int(cy - r), int(cy + r), 3):
            if abs(yy - cy) < r - h_:
                continue
            meia = math.sqrt(max(0, r * r - (yy - cy) ** 2))
            d.line((cx - meia, yy, cx + meia, yy), fill=(250, 252, 255, 235), width=3)
    if cena.get("faixa") or cena.get("cai"):                       # faixa de 30° para cada lado do equador
        meia_f = r * math.sin(math.radians(30))
        for yy in (cy - meia_f, cy + meia_f):
            meia = math.sqrt(max(0, r * r - (yy - cy) ** 2))
            d.line((cx - meia, yy, cx + meia, yy), fill=p["acento"], width=6)
    if cena.get("faixa"):
        total = int(cena.get("crateras", 21))
        mostra = int(total * _suave(t / max(0.1, dur * 0.8)) + 0.5)
        for k in range(mostra):
            rnd = random.Random(k * 13)
            lat = (rnd.random() - 0.5) * 2 * math.radians(28)
            yy = cy - r * math.sin(lat)
            meia = math.sqrt(max(0, r * r - (yy - cy) ** 2))
            xx = cx + (rnd.random() - 0.5) * 2 * meia * 0.85
            d.ellipse((xx - 11, yy - 11, xx + 11, yy + 11), fill=(232, 44, 56), outline=(255, 230, 220), width=3)
    if tem_anel:
        _anel_pontos(d, cx, cy, rx, ry, t, "frente", alfa, espalha, a0)
    if cena.get("cai"):                                            # pedaços descendo até o equador, com clarão
        for k in range(8):
            f_ = ((t * 0.6 + k / 8) % 1)
            rnd = random.Random(k * 7)
            sx_ = cx + (rnd.random() - 0.5) * rx * 1.6
            sy_ = cy + ry * (0.4 if k % 2 else -0.4)
            ex_ = cx + (rnd.random() - 0.5) * r * 1.2
            ey_ = cy + (rnd.random() - 0.5) * r * 0.6
            x, y = sx_ + (ex_ - sx_) * f_, sy_ + (ey_ - sy_) * f_
            d.line((x, y, x - (ex_ - sx_) * 0.08, y - (ey_ - sy_) * 0.08), fill=(255, 170, 70, 200), width=6)
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 220, 160))
            if f_ > 0.9:
                d.ellipse((ex_ - 26, ey_ - 26, ex_ + 26, ey_ + 26), fill=(255, 200, 90, 180))
    if cena.get("asteroide") or cena.get("quebra"):
        px_, py_ = cx + math.cos(a0) * rx, cy + math.sin(a0) * ry
        if cena.get("asteroide") and not cena.get("quebra"):
            f_ = _suave(t / max(0.1, dur * 0.85))
            x, y = W * 0.86 + (px_ - W * 0.86) * f_, H * 0.24 + (py_ - H * 0.24) * f_
            for k in range(6):                                     # rastro
                d.ellipse((x + k * 18 - 6, y - k * 30 - 6, x + k * 18 + 6, y - k * 30 + 6), fill=(255, 196, 36, 150 - k * 22))
            d.polygon([(x - 44, y - 10), (x - 18, y - 42), (x + 30, y - 36), (x + 46, y + 6), (x + 14, y + 40), (x - 34, y + 30)],
                      fill=(150, 130, 112))
            d.ellipse((x - 10, y - 14, x + 8, y + 2), fill=(110, 94, 80))
        else:
            f_ = _suave(t / max(0.1, dur * 0.8))
            for k in range(14):                                    # pedaços se afastando ao longo da órbita
                rnd = random.Random(k * 3)
                aa = a0 + (rnd.random() - 0.5) * 1.4 * f_
                x, y = cx + math.cos(aa) * rx * (1 + (rnd.random() - 0.5) * 0.12), cy + math.sin(aa) * ry
                s = 22 * (1 - 0.6 * f_) + rnd.random() * 10
                d.polygon([(x - s, y), (x, y - s * 0.8), (x + s, y - s * 0.2), (x + s * 0.4, y + s * 0.8)], fill=(150, 130, 112))
            if f_ < 0.35:
                d.ellipse((px_ - 70, py_ - 70, px_ + 70, py_ + 70), outline=(255, 220, 150, int(255 * (1 - f_ / 0.35))), width=8)
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * 0.17, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 62), p["acento"])


def _astro(img, cena, t, dur, n, p):
    """Qualquer planeta no visual novo (src/planetas.py). "nome"; "com": outro planeta ao lado (ex.: "terra"),
    "zoom": [z0, z1]; "nave": nave chegando; "brilho": brilho de calor em volta; "rotulo"."""
    from .planetas import planeta
    d = ImageDraw.Draw(img, "RGBA")
    _estrelas(d, t)
    z0, z1 = cena.get("zoom", [1.0, 1.15])
    z = z0 + (z1 - z0) * _suave(t / max(0.1, dur))
    cx, cy = W / 2, H * 0.47
    R = int(330 * z)
    if cena.get("com"):                                 # um em cima do outro, para comparar
        cy, R = H * 0.33, int(230 * z)
        outro = planeta(cena["com"], int(R * cena.get("proporcao", 1.0)), t)
        img.paste(outro, (int(W / 2 - outro.width / 2), int(H * 0.66 - outro.height / 2)), outro)
    if cena.get("brilho"):
        for k in range(10, 0, -1):
            rr = R * (1.05 + k * 0.05) * (1 + 0.02 * math.sin(t * 4))
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 120, 30, 14))
    sp = planeta(cena["nome"], R, t)
    img.paste(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)), sp)
    d = ImageDraw.Draw(img, "RGBA")
    if cena.get("nave"):
        f = _suave(t / max(0.1, dur * 0.9))
        x, y = W * 0.1 + (cx - R * 0.8 - W * 0.1) * f, H * 0.2 + (cy - R * 0.6 - H * 0.2) * f
        for k in range(8):
            d.ellipse((x - 40 - k * 20, y - 30 - k * 16, x - 22 - k * 20, y - 12 - k * 16), fill=p["acento"][:3] + (150 - k * 17,))
        d.polygon([(x + 50, y + 40), (x - 40, y - 10), (x - 50, y + 20), (x - 20, y + 60)], fill=p["fig"])
    if cena.get("rotulo"):
        _centro_texto(d, W / 2, H * 0.16, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 64), p["acento"])


def _pouso(img, cena, t, dur, n, p):
    """O você no chão de um planeta (o mesmo do vídeo longo), recortado na vertical. "nome", "efeitos", "traje", "pose"."""
    from .longo import _q_superficie, W as LW, H as LH
    grande = Image.new("RGB", (LW, LH))
    _q_superficie(grande, dict(cena, medidor=None), t, dur)
    larg = LH * W / H
    x0 = LW * 0.42 - larg / 2
    corte = grande.crop((int(x0), 0, int(x0 + larg), LH)).resize((W, H), Image.BICUBIC)
    img.paste(corte)
    if cena.get("rotulo"):
        d = ImageDraw.Draw(img)
        _centro_texto(d, W / 2, H * 0.16, str(cena["rotulo"]).upper(), _fit(d, str(cena["rotulo"]).upper(), 64), p["acento"])


QUADROS.update({"astro": _astro, "pouso": _pouso})
QUADROS.update({"planeta": _planeta, "terra_corte": _terra_corte, "espaco": _espaco, "numero": _numero,
                "comparar": _comparar, "multidao": _multidao, "sol": _sol, "mergulho": _mergulho,
                "buraco_negro": _buraco_negro, "aneis": _aneis})


# ---------------------------------------------------------------- perfuração (buraco mais fundo já cavado)
ROCHA_TOPO, ROCHA_FUNDO = (128, 96, 70), (70, 34, 28)


def _perfuracao(img, cena, t, dur, n, p):
    """Poço de sondagem em corte: torre na superfície, rocha em camadas e a broca descendo.
    "de"/"ate": metros (0 a "escala", padrão 12262); "medidor": false esconde a fundura; "termometro": [de, ate] °C;
    "calor": rocha brilhando no fundo; "treme": a broca sacode; "fosseis": plâncton fóssil brilhando em volta da broca;
    "agua": gotas presas na rocha; "lama": bolhas subindo pelo poço; "rotulo".
    Modos: "boca": a tampa de metal enferrujada vista de cima ("medida": régua com o rótulo);
           "perfil": você de pé ao lado da boca do poço (o poço é mais estreito que você);
           "planeta": a Terra em corte com a marca minúscula do poço no alto."""
    d = ImageDraw.Draw(img, "RGBA")
    rot = str(cena.get("rotulo", "")).upper()
    if cena.get("boca"):
        d.rectangle((0, 0, W, H), fill=(92, 94, 98))
        for k in range(260):                                # concreto granulado
            rnd = random.Random(k * 3)
            x, y = rnd.random() * W, rnd.random() * H
            c = 70 + int(rnd.random() * 50)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(c, c, c + 4))
        d.line((W * 0.1, H * 0.15, W * 0.35, H * 0.3, W * 0.3, H * 0.42), fill=(60, 60, 64), width=5)
        d.line((W * 0.75, H * 0.7, W * 0.9, H * 0.62), fill=(60, 60, 64), width=5)
        cx, cy, r = W / 2, H * 0.45, 300 + 12 * math.sin(t * 0.8)
        d.ellipse((cx - r - 40, cy - r - 40, cx + r + 40, cy + r + 40), fill=(64, 64, 68))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 76, 36))
        for k in range(40):                                 # manchas de ferrugem
            rnd = random.Random(k * 17)
            a, rr = rnd.random() * 6.283, rnd.random() * r * 0.9
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            tam = 14 + rnd.random() * 40
            d.ellipse((x - tam, y - tam * 0.7, x + tam, y + tam * 0.7), fill=(110 + int(rnd.random() * 60), 50, 24, 180))
        for k in range(12):                                 # parafusos
            a = k / 12 * 6.283
            x, y = cx + math.cos(a) * (r - 34), cy + math.sin(a) * (r - 34)
            d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=(70, 50, 40), outline=(40, 30, 26), width=4)
        d.ellipse((cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35), outline=(96, 46, 24), width=10)
        if cena.get("medida"):
            ab = _suave(t / max(0.1, dur * 0.5))
            meia = r * 0.35 * ab
            y = cy + r + 110
            d.line((cx - meia, y, cx + meia, y), fill=p["acento"], width=10)
            for s_ in (-1, 1):
                d.line((cx + s_ * meia, y - 30, cx + s_ * meia, y + 30), fill=p["acento"], width=10)
        if rot:
            _centro_texto(d, W / 2, H * 0.16, rot, _fit(d, rot, 64), p["acento"])
        return
    if cena.get("planeta"):
        _estrelas(d, t)
        cx, cy, r = W / 2, H * 0.5, 430
        for f_, cor in [(1.0, (150, 96, 60)), (0.97, (205, 90, 40)), (0.55, (240, 150, 40)), (0.19, (255, 230, 120))]:
            d.ellipse((cx - r * f_, cy - r * f_, cx + r * f_, cy + r * f_), fill=cor)
        d.line((cx, cy - r, cx, cy), fill=(255, 255, 255, 70), width=3)        # caminho até o centro
        d.line((cx, cy - r, cx, cy - r + 4), fill=(10, 10, 14), width=10)      # o poço: quase nada
        pul = 40 + 25 * abs(math.sin(t * 3))
        d.ellipse((cx - pul, cy - r - pul, cx + pul, cy - r + pul), outline=p["acento"], width=8)
        d.line((cx + 70, cy - r - 170, cx + 22, cy - r - 40), fill=p["acento"], width=10)
        d.polygon([(cx + 14, cy - r - 22), (cx + 2, cy - r - 70), (cx + 46, cy - r - 54)], fill=p["acento"])
        if rot:
            _centro_texto(d, W / 2, H * 0.16, rot, _fit(d, rot, 64), p["acento"])
        return
    sup = H * 0.30
    if cena.get("perfil"):                                  # você ao lado da boca do poço, em escala
        d.rectangle((0, 0, W, H * 0.62), fill=(150, 190, 225))
        chao = H * 0.62
        for y in range(int(chao), H, 8):
            f_ = (y - chao) / (H - chao)
            d.rectangle((0, y, W, y + 8), fill=tuple(int(a + (b - a) * f_) for a, b in zip(ROCHA_TOPO, ROCHA_FUNDO)))
        alt = 620                                           # você (~1,70 m); o poço tem ~23 cm
        poco = alt * 0.23 / 1.7
        px_ = W * 0.62
        d.rectangle((px_ - poco / 2, chao, px_ + poco / 2, H), fill=(14, 10, 10))
        d.rectangle((px_ - poco / 2 - 22, chao - 26, px_ + poco / 2 + 22, chao), fill=(150, 76, 36))
        _pessoa(d, W * 0.36, chao, alt, (30, 40, 70), t, "parado", fundo=(150, 190, 225))
        seta = 20 * abs(math.sin(t * 3))
        d.line((px_, chao - 220 - seta, px_, chao - 60 - seta), fill=p["acento"], width=12)
        d.polygon([(px_ - 30, chao - 80 - seta), (px_ + 30, chao - 80 - seta), (px_, chao - 40 - seta)], fill=p["acento"])
        if rot:
            _centro_texto(d, W / 2, H * 0.2, rot, _fit(d, rot, 64), p["acento"])
        return
    fim = H * 0.75                                          # a legenda fica embaixo disso
    escala = float(cena.get("escala", 12262))
    d.rectangle((0, 0, W, sup), fill=(20, 40, 80))
    for y in range(int(sup), H, 6):                         # rocha escurecendo e avermelhando com a fundura
        f_ = min(1.0, (y - sup) / (fim - sup))
        d.rectangle((0, y, W, y + 6), fill=tuple(int(a + (b - a) * f_) for a, b in zip(ROCHA_TOPO, ROCHA_FUNDO)))
    for k in range(9):                                      # estratos
        rnd = random.Random(k * 5)
        y = sup + (k + 0.5) * (H - sup) / 9
        pts = [(x, y + math.sin(x / 140 + k) * 16 + rnd.random() * 6) for x in range(0, W + 60, 60)]
        d.line(pts, fill=(40, 20, 16, 90), width=4)
    de, ate = float(cena.get("de", 0)), float(cena.get("ate", 0))
    prof = de + (ate - de) * _suave(t / max(0.1, dur * 0.85))
    by = sup + (fim - sup) * min(1.0, prof / escala)
    calor = cena.get("calor") or cena.get("termometro")
    if calor:
        for k in range(12, 0, -1):                          # rocha brilhando em volta da ponta
            rr = 60 + k * 34
            a_ = int(10 + 8 * math.sin(t * 3 + k))
            d.ellipse((W / 2 - rr * 1.6, by - rr, W / 2 + rr * 1.6, by + rr), fill=(255, 110, 30, a_))
    cx = W / 2
    treme = math.sin(t * 50) * 6 if cena.get("treme") else 0
    d.rectangle((cx - 9, sup, cx + 9, by), fill=(12, 8, 8))                     # o poço
    d.polygon([(cx - 120, sup), (cx - 26, sup - 190), (cx + 26, sup - 190), (cx + 120, sup)], outline=p["fig"], width=8)
    for k in range(1, 4):                                   # torre de sondagem
        yy = sup - k * 47
        meia = 120 - (120 - 26) * k / 4
        d.line((cx - meia, yy, cx + meia, yy), fill=p["fig"], width=5)
    d.rectangle((cx - 160, sup - 10, cx + 160, sup + 6), fill=p["apagado"])
    giro = (t * 8) % 1
    bx = cx + treme
    d.polygon([(bx - 24, by - 46), (bx + 24, by - 46), (bx, by + 8)], fill=p["acento"])  # broca
    for k in range(3):
        yy = by - 40 + ((giro + k / 3) % 1) * 44
        meia = 24 * (1 - (yy - (by - 46)) / 54)
        d.line((bx - meia, yy, bx + meia, yy), fill=(150, 110, 20), width=4)
    if cena.get("fosseis"):
        for k in range(9):
            rnd = random.Random(k * 13)
            x = cx + (rnd.random() - 0.5) * 760
            y = by + (rnd.random() - 0.5) * 360
            if abs(x - cx) < 80:
                x += 160 * (1 if x >= cx else -1)
            ap = _suave((t - k * 0.25) / 0.6)
            if ap <= 0:
                continue
            rr = (22 + rnd.random() * 18) * ap * (1 + 0.08 * math.sin(t * 4 + k))
            d.ellipse((x - rr * 2.2, y - rr * 2.2, x + rr * 2.2, y + rr * 2.2), fill=p["acento2"][:3] + (40,))
            d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=p["acento2"], width=5)
            for j in range(8):
                a = j / 8 * 6.283 + t * 0.6
                d.line((x + math.cos(a) * rr, y + math.sin(a) * rr, x + math.cos(a) * rr * 1.5, y + math.sin(a) * rr * 1.5),
                       fill=p["acento2"], width=3)
    if cena.get("agua"):
        for k in range(16):
            rnd = random.Random(k * 29)
            x = cx + (rnd.random() - 0.5) * 820
            y = by - 260 + rnd.random() * 420
            if abs(x - cx) < 60:
                continue
            br = 0.6 + 0.4 * math.sin(t * 3 + k)
            d.polygon([(x, y - 26), (x - 15, y + 4), (x + 15, y + 4)], fill=(90, 180, 255, int(220 * br)))
            d.ellipse((x - 15, y - 10, x + 15, y + 18), fill=(90, 180, 255, int(220 * br)))
    if cena.get("lama"):
        for k in range(14):
            f_ = ((t * 0.7 + k / 14) % 1)
            y = by - f_ * (by - sup)
            x = cx + math.sin(k * 1.7 + t * 5) * 6
            rr = 7 + (k % 3) * 3
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(200, 230, 255, 200))
        for k in range(7):                                  # espuma saindo na boca
            f_ = ((t * 0.9 + k / 7) % 1)
            x = cx + (k - 3) * 30 * f_
            y = sup - 20 - f_ * 120
            rr = 12 + f_ * 20
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(150, 120, 100, int(200 * (1 - f_))))
    if cena.get("termometro"):
        t0, t1 = cena["termometro"]
        temp = t0 + (t1 - t0) * _suave(t / max(0.1, dur * 0.75))
        tx, ty0, ty1 = W * 0.84, H * 0.40, H * 0.66
        d.rounded_rectangle((tx - 26, ty0, tx + 26, ty1), radius=26, fill=(240, 240, 245), outline=(40, 40, 50), width=5)
        d.ellipse((tx - 50, ty1 - 30, tx + 50, ty1 + 70), fill=(232, 44, 56), outline=(40, 40, 50), width=5)
        nivel = ty1 - (ty1 - ty0 - 20) * min(1.0, temp / 200)
        d.rounded_rectangle((tx - 13, nivel, tx + 13, ty1 + 10), radius=12, fill=(232, 44, 56))
        _centro_texto(d, tx - 20, ty0 - 60, f"{temp:.0f} °C", _f(64, True), p["acento"])
    if cena.get("medidor", True):
        _centro_texto(d, W / 2, H * 0.085, f"{prof:,.0f} m".replace(",", "."), _f(120, True), p["fig"])
    if rot:
        _centro_texto(d, W / 2, H * 0.175 if cena.get("medidor", True) else H * 0.12, rot, _fit(d, rot, 58), p["acento"])


# ---------------------------------------------------------------- impacto (o asteroide dos dinossauros)
def _dino(d, x, chao, s, cor, t, vira=1):
    """Saurópode genérico (pescoço longo) em silhueta, andando devagar."""
    bal = math.sin(t * 2 + x) * s * 0.02
    corpo = (x - s * 0.5, chao - s * 0.75 + bal, x + s * 0.5, chao - s * 0.3 + bal)
    for k, dx in enumerate((-0.36, -0.2, 0.2, 0.36)):        # pernas
        pa = math.sin(t * 2 + k * 1.6) * s * 0.03
        d.rounded_rectangle((x + dx * s - s * 0.06 + pa, chao - s * 0.45, x + dx * s + s * 0.06 + pa, chao), radius=int(s * 0.05), fill=cor)
    d.ellipse(corpo, fill=cor)
    pes = [(x + vira * s * 0.35, chao - s * 0.62 + bal), (x + vira * s * 0.62, chao - s * 1.05), (x + vira * s * 0.78, chao - s * 1.32),
           (x + vira * s * 0.86, chao - s * 1.3), (x + vira * s * 0.72, chao - s * 1.0), (x + vira * s * 0.45, chao - s * 0.45 + bal)]
    d.polygon(pes, fill=cor)
    hx, hy = x + vira * s * 0.86, chao - s * 1.34
    d.ellipse((hx - s * 0.09, hy - s * 0.06, hx + s * 0.09, hy + s * 0.06), fill=cor)
    cauda = math.sin(t * 1.5) * s * 0.05
    d.polygon([(x - vira * s * 0.42, chao - s * 0.66 + bal), (x - vira * s * 1.05, chao - s * 0.36 + cauda),
               (x - vira * s * 0.42, chao - s * 0.42 + bal)], fill=cor)


def _palmeira(d, x, chao, s, cor, t, vento=0.0):
    curva = vento * s * 0.4 + math.sin(t * 1.3 + x) * s * 0.02
    d.line((x, chao, x + curva * 0.5, chao - s * 0.5, x + curva, chao - s), fill=cor, width=max(4, int(s * 0.06)))
    for k in range(6):
        a = math.pi + k * math.pi / 5 + vento * 0.6
        d.line((x + curva, chao - s, x + curva + math.cos(a) * s * 0.4 + vento * s * 0.25, chao - s + math.sin(a) * s * 0.25 + s * 0.12),
               fill=cor, width=max(4, int(s * 0.05)))


def _ave(d, x, y, s, cor, t):
    asa = math.sin(t * 9) * s * 0.5
    d.line((x - s, y - asa, x, y, x + s, y - asa), fill=cor, width=max(4, int(s * 0.18)), joint="curve")


def _rotulo_caixa(d, y, txt, p):
    """Rótulo com caixa escura atrás (para ler em céu claro). Nunca sobe até o selo "E SE..." do canto."""
    y = max(y, H * 0.125)
    fonte = _fit(d, txt, 64)
    b = d.textbbox((0, 0), txt, font=fonte)
    w_, h_ = b[2] - b[0], b[3] - b[1]
    d.rounded_rectangle((W / 2 - w_ / 2 - 30, y - h_ / 2 - 22, W / 2 + w_ / 2 + 30, y + h_ / 2 + 22), radius=24, fill=(8, 18, 46, 200))
    _centro_texto(d, W / 2, y, txt, fonte, p["acento"])


def _impacto(img, cena, t, dur, n, p):
    """O asteroide dos dinossauros. Modo "espaco": a Terra e o asteroide chegando ("de"/"ate" de 0 a 1; com "impacto",
    clarão no ponto de impacto). Sem "espaco": paisagem com dinossauros e você no morro. Opções: "bola" (risco de
    fogo no céu), "plumas" (rocha derretida subindo do horizonte), "vento" (tudo envergando, poeira), "tsunami" (o mar
    com a onda gigante subindo), "fogo" (incêndio), "escuro" (poeira tapando o Sol), "frio" (céu cinza e flocos caindo),
    "vazio" (sem dinossauros), "ave" (aves voando), "voce": false (sem você), "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    rot = str(cena.get("rotulo", "")).upper()
    if cena.get("espaco"):
        _estrelas(d, t)
        cx, cy, r = W / 2, H * 0.6, 340
        _globo(d, cx, cy, r, t * 0.4)
        d = ImageDraw.Draw(img, "RGBA")
        de, ate = cena.get("de", 0.0), cena.get("ate", 0.85)
        f_ = de + (ate - de) * _suave(t / max(0.1, dur * 0.9))
        ix, iy = cx - r * 0.25, cy - r * 0.92                 # ponto de impacto
        ox, oy = W * 1.05, -H * 0.05
        ax, ay = ox + (ix - ox) * f_, oy + (iy - oy) * f_
        ux, uy = (ox - ix), (oy - iy)
        L = math.hypot(ux, uy)
        ux, uy = ux / L, uy / L
        tam = 26 + 18 * f_
        for k in range(14, 0, -1):                            # rastro de fogo
            rr = tam * (1 - k / 16)
            x, y = ax + ux * k * 26, ay + uy * k * 26
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 140 + k * 6, 40, 200 - k * 12))
        d.ellipse((ax - tam, ay - tam, ax + tam, ay + tam), fill=(90, 80, 74), outline=(255, 200, 90), width=5)
        if cena.get("impacto"):
            g = _suave((t - dur * 0.15) / max(0.1, dur * 0.6))
            for k in range(8, 0, -1):
                rr = 30 + g * 260 * k / 8
                d.ellipse((ix - rr, iy - rr * 0.6, ix + rr, iy + rr * 0.6), fill=(255, 230, 160, int(40 * (1 - k / 9))))
            rr = 40 + g * 320
            d.ellipse((ix - rr, iy - rr * 0.6, ix + rr, iy + rr * 0.6), outline=(255, 250, 220, int(255 * (1 - g))), width=10)
        if rot:
            _centro_texto(d, W / 2, H * 0.2, rot, _fit(d, rot, 64), p["acento"])
        return
    escuro = _suave(t / max(0.1, dur * 0.8)) if cena.get("escuro") else 0.0
    ceu1, ceu2 = (96, 160, 220), (190, 220, 240)
    if cena.get("fogo"):
        ceu1, ceu2 = (120, 40, 26), (230, 110, 40)
    if cena.get("frio"):
        ceu1, ceu2 = (70, 76, 86), (120, 126, 134)
        escuro = 0.3
    horiz = H * 0.55
    for y in range(0, int(horiz), 8):
        f_ = y / horiz
        c = [a + (b - a) * f_ for a, b in zip(ceu1, ceu2)]
        c = [v * (1 - escuro) + q * escuro for v, q in zip(c, (40, 34, 30))]
        d.rectangle((0, y, W, y + 8), fill=tuple(int(v) for v in c))
    sx, sy = W * 0.8, H * 0.3                                     # o Sol (longe do rótulo)
    sol_a = int(255 * (1 - escuro * 0.85))
    d.ellipse((sx - 70, sy - 70, sx + 70, sy + 70), fill=(255, 240, 180, sol_a))
    vento = (0.9 + 0.2 * math.sin(t * 7)) if cena.get("vento") else 0.0
    if cena.get("plumas"):                                         # rocha derretida subindo no horizonte
        for k in range(26):
            rnd = random.Random(k * 7)
            f_ = ((t * 0.35 + rnd.random()) % 1)
            x = W * 0.5 + (rnd.random() - 0.5) * 300 * (0.3 + f_)
            y = horiz - f_ * horiz * 0.9
            rr = 14 + rnd.random() * 18
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 120 + int(rnd.random() * 80), 30, int(230 * (1 - f_ * 0.6))))
        g = 0.6 + 0.4 * math.sin(t * 5)
        d.ellipse((W * 0.5 - 260, horiz - 120, W * 0.5 + 260, horiz + 120), fill=(255, 200, 90, int(160 * g)))
    if cena.get("tsunami"):
        d.rectangle((0, horiz, W, H), fill=(26, 80, 140))
        sobe = _suave(t / max(0.1, dur * 0.8))
        topo = horiz - sobe * horiz * 0.75
        pts = [(0, horiz + 20)]
        for x in range(0, W + 40, 40):
            pts.append((x, topo + math.sin(x / 120 + t * 3) * 26 + (x / W) * 60))
        pts.append((W, horiz + 20))
        d.polygon(pts, fill=(22, 70, 126))
        for x in range(0, W + 40, 40):
            y = topo + math.sin(x / 120 + t * 3) * 26 + (x / W) * 60
            d.ellipse((x - 26, y - 18, x + 26, y + 18), fill=(235, 245, 255, 220))
        d.rectangle((0, H * 0.72, W, H), fill=(170, 150, 110))  # praia onde você está
        if cena.get("voce", True):
            _pessoa(d, W * 0.5, H * 0.72, 230, (30, 30, 40), t, "tremendo", fundo=(170, 150, 110))
        if rot:
            _rotulo_caixa(d, H * 0.16, rot, p)
        return
    for k in range(3):                                             # morros
        rnd = random.Random(k * 31)
        x = W * (0.15 + k * 0.4)
        d.ellipse((x - 520, horiz - 80 - rnd.random() * 60, x + 520, horiz + 600), fill=(60 + k * 12, 100 + k * 10, 58))
    d.rectangle((0, horiz + 60, W, H), fill=(70, 112, 62))
    mato = (24, 44, 30) if not cena.get("fogo") else (30, 20, 16)
    for k, (x, s) in enumerate(((W * 0.08, 300), (W * 0.9, 340), (W * 0.62, 220))):
        _palmeira(d, x, horiz + 70 + k * 30, s, mato, t, vento)
    if not cena.get("vazio"):
        cor_dino = (30, 40, 36) if not cena.get("fogo") else (24, 16, 14)
        recua = math.sin(t * 20) * 8 if vento else 0
        _dino(d, W * 0.38 + recua, horiz + 150, 330, cor_dino, t, vira=1)
        _dino(d, W * 0.78 + recua, horiz + 110, 200, cor_dino, t + 1, vira=-1)
    if cena.get("voce", True):
        _pessoa(d, W * 0.12, horiz + 220, 170, (20, 26, 40), t, "tremendo" if (vento or cena.get("fogo")) else "parado",
                fundo=(70, 112, 62))
    if cena.get("bola"):                                           # risco de fogo cruzando o céu
        f_ = _suave(t / max(0.1, dur * 0.95))
        ax, ay = W * 0.95 - f_ * W * 0.55, H * 0.05 + f_ * H * 0.42
        for k in range(16, 0, -1):
            rr = 34 * (1 - k / 18)
            x, y = ax + k * 22, ay - k * 17
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 160 + k * 5, 60, 230 - k * 13))
        d.ellipse((ax - 30, ay - 30, ax + 30, ay + 30), fill=(255, 250, 220))
    if vento:                                                      # poeira varrendo
        for k in range(40):
            rnd = random.Random(k * 9)
            y = rnd.random() * H * 0.9
            x = ((rnd.random() * W + t * (900 + rnd.random() * 500)) % (W + 300)) - 150
            d.line((x, y, x + 120, y), fill=(200, 170, 130, 120), width=6)
    if cena.get("fogo"):
        for k in range(22):
            rnd = random.Random(k * 3)
            x = rnd.random() * W
            base = horiz + 40 + rnd.random() * (H * 0.2)
            alt = (90 + rnd.random() * 160) * (0.8 + 0.3 * math.sin(t * 8 + k))
            d.polygon([(x - 45, base), (x + math.sin(t * 6 + k) * 20, base - alt), (x + 45, base)], fill=(255, 120, 20, 210))
            d.polygon([(x - 22, base), (x + math.sin(t * 6 + k) * 12, base - alt * 0.6), (x + 22, base)], fill=(255, 220, 80, 230))
    if cena.get("escuro") or cena.get("frio"):
        dens = 40 if cena.get("frio") else int(40 * escuro)
        for k in range(dens):
            rnd = random.Random(k * 41)
            x = (rnd.random() * W + math.sin(t + k) * 30) % W
            y = (rnd.random() * H + t * (60 + rnd.random() * 60)) % H
            cor = (235, 240, 250, 200) if cena.get("frio") else (90, 80, 70, 170)
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=cor)
    if cena.get("ave"):
        for k in range(3):
            x = ((t * 160 + k * 260) % (W + 300)) - 150
            _ave(d, x, H * (0.26 + k * 0.06), 74 - k * 12, (30, 30, 40), t + k)
    if escuro or cena.get("frio"):                                 # a paisagem inteira escurece/esfria, não só o céu
        cor = (200, 214, 230, 70) if cena.get("frio") else (30, 24, 20, int(150 * escuro))
        d.rectangle((0, 0, W, H), fill=cor)
    if rot:
        _rotulo_caixa(d, H * 0.16, rot, p)


QUADROS.update({"perfuracao": _perfuracao, "impacto": _impacto})


def _hud(img, cena, t, p):
    d = ImageDraw.Draw(img)
    h0 = cena.get("_hora")
    if h0:
        hh, mm = (int(x) for x in h0.split(":"))
        seg = int(cena.get("_t0", 0) + t)
        m = mm + seg // 60
        d.text((70, 110), f"{(hh + m // 60) % 24:02d}:{m % 60:02d} AM", font=_f(44, True), fill=p["fig"])
    if cena.get("_parte"):
        b = d.textbbox((0, 0), cena["_parte"], font=_f(38))
        d.rounded_rectangle((W - 110 - (b[2] - b[0]), 104, W - 70, 166), radius=12, fill=p["acento"])
        d.text((W - 90 - (b[2] - b[0]), 108), cena["_parte"], font=_f(38), fill=p["fundo"])
    if cena.get("texto_topo"):
        _centro_texto(d, W / 2, H * 0.1, str(cena["texto_topo"]).upper(), _f(52), p["acento2"])
    if cena.get("alerta") and (t % 0.8) < 0.45:
        d.rectangle((0, 0, W - 1, H - 1), outline=p["acento"], width=22)


def _acabamento(img: Image.Image) -> Image.Image:
    """Profundidade no canal de ciência: brilho suave nas partes claras (bloom) e vinheta nas bordas."""
    k = "vinheta"
    if k not in _cache:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dd = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.6)) ** 2)
        _cache[k] = (1 - 0.38 * np.clip(dd - 0.55, 0, 1) ** 1.4)[..., None].astype(np.float32)
    peq = img.resize((W // 6, H // 6), Image.BILINEAR)
    a = np.asarray(peq).astype(np.float32)
    claro = np.clip((a.max(axis=2, keepdims=True) - 170) / 85, 0, 1) * a
    glow = Image.fromarray(claro.astype(np.uint8)).filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BILINEAR)
    b = np.asarray(img).astype(np.float32) + np.asarray(glow).astype(np.float32) * 0.55
    b *= _cache[k]
    return Image.fromarray(b.clip(0, 255).astype(np.uint8))


def _conversa(img, cena, t, dur, n, p):
    from .astros_falam import q_conversa      # formato "Os astros conversam" (ESFR)
    q_conversa(img, cena, t, dur, n, p)


QUADROS["conversa"] = _conversa


def quadro(cena: dict, t: float, dur: float, n: int) -> Image.Image:
    p = PALETAS.get(cena.get("_paleta", "noite"), PALETAS["noite"])
    tipo = cena.get("quadro", "texto")
    if tipo == "preto":
        return Image.new("RGB", (W, H), (0, 0, 0))
    ciencia = cena.get("_paleta") == "ciencia"
    _ESTILO["astro"] = ciencia
    _ESTILO["personagem"] = cena.get("_personagem") or "astronauta"   # "explorador" nos temas da Terra
    _ESTILO["_n"] = 0                                                  # conta as pessoas deste quadro (elenco)
    _ESTILO["protagonista"] = cena.get("_protagonista")
    _ESTILO["elenco"] = cena.get("elenco")
    img = _fundo(p).copy()
    QUADROS.get(tipo, _texto)(img, cena, t, dur, n, p)
    if ciencia:
        img = _acabamento(img)
    _hud(img, cena, t, p)
    z = 1.02 + 0.06 * _suave(t / max(1.0, dur))          # sempre aproximando devagar: o quadro nunca fica parado
    cx_, cy_ = 0.5, 0.5
    if ciencia:
        cena_i = n // 10000
        if cena_i == 0:                                    # gancho: a 1ª cena entra num soco de zoom
            z = 1.04 + 0.22 * (1 - _suave(t / 0.5)) + 0.05 * _suave(t / max(1.0, dur))
        lado = 1 if cena_i % 2 else -1                     # cada cena desliza para um lado
        cx_ = 0.5 + lado * 0.018 * (_suave(t / max(1.0, dur)) - 0.5)
    if cena.get("seguir") and cena.get("_alvo"):        # close acompanhando o alvo (ex.: quem cai no buraco)
        z = 2.2
        cx_, cy_ = cena["_alvo"]
    elif cena.get("foco"):
        cx_, cy_, z = cena["foco"]
    sx = sy = 0.0
    if cena.get("susto"):
        rnd = random.Random(n)
        sx, sy = (rnd.random() - 0.5) * 16, (rnd.random() - 0.5) * 16
    cw, ch = W / z, H / z
    x0 = min(max(0.0, cx_ * W - cw / 2 + sx), W - cw)
    y0 = min(max(0.0, cy_ * H - ch / 2 + sy), H - ch)
    img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, min(W, x0 + cw), min(H, y0 + ch)))
    a = np.asarray(img).astype(np.float32)
    a += np.random.default_rng(n).normal(0, 5, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)   # grão
    borda = min(t, dur - t)
    if borda < 0.08 and not ciencia:                      # ESFR: corte seco com soco de zoom (o escurecer de 0,08 s nas
        a *= max(0.0, borda) / 0.08                        # pontas virava um quadro preto piscando em todo corte; 19/12)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def renderizar_cena_voce(cena: dict, voz: dict, destino: Path, pausa: float, indice: int) -> float:
    dur = voz["duracao"] + pausa
    frames = math.ceil(dur * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", str(voz["arquivo"]),
                           "-filter_complex", "[1:a]aresample=44100,apad[a]", "-map", "0:v", "-map", "[a]",
                           "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(destino)], stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for k in range(frames):
            ff.stdin.write(quadro(cena, k / FPS, dur, indice * 10000 + k).tobytes())
    finally:
        ff.stdin.close()
        erro = ff.stderr.read().decode(errors="ignore")
        ff.wait()
    if ff.returncode != 0:
        raise RuntimeError(erro[-800:])
    return dur


# ---------------------------------------------------------------- Apophis (asteroide que passa raspando em 2029)
def _rocha(d, x, y, r, ang=0.0, aperta=1.0, cor=(128, 116, 104)):
    """Asteroide em forma de amendoim (dois lóbulos irregulares), com luz de lado e crateras."""
    def lobulo(ox, rr, seed, c, enc=1.0):
        pts = []
        for k in range(24):
            a = k / 24 * 2 * math.pi
            rad = r * rr * enc * (1 + 0.11 * math.sin(a * 3 + seed) + 0.07 * math.cos(a * 5 + seed * 2))
            px_, py_ = ox * r * aperta + math.cos(a) * rad * aperta, math.sin(a) * rad / aperta
            pts.append((x + px_ * math.cos(ang) - py_ * math.sin(ang), y + px_ * math.sin(ang) + py_ * math.cos(ang)))
        d.polygon(pts, fill=c)
    escuro = tuple(int(v * 0.55) for v in cor)
    lobulo(-0.42, 0.72, 1, escuro)
    lobulo(0.5, 0.6, 4, escuro)
    claro = tuple(min(255, int(v * 1.08)) for v in cor)
    lobulo(-0.47, 0.6, 1, claro)                     # parte iluminada (deslocada para cima e à esquerda)
    lobulo(0.44, 0.5, 4, claro)
    for k in range(7):
        rnd = random.Random(k * 13)
        cx_ = (rnd.random() - 0.5) * 1.5 * r * aperta
        cy_ = (rnd.random() - 0.5) * 0.6 * r / aperta
        cr = r * (0.06 + rnd.random() * 0.08)
        xx, yy = x + cx_ * math.cos(ang) - cy_ * math.sin(ang), y + cx_ * math.sin(ang) + cy_ * math.cos(ang)
        d.ellipse((xx - cr, yy - cr, xx + cr, yy + cr), fill=escuro)


def _torre(d, x, chao, alt, cor):
    """Torre de treliça genérica (silhueta), para comparar tamanhos."""
    base = alt * 0.42
    for k in range(4):                                  # quatro trechos, cada um mais fino
        y0, y1 = chao - alt * (k / 4) ** 0.8, chao - alt * ((k + 1) / 4) ** 0.8
        w0 = base * (1 - (k / 4) ** 0.55) / 2 + 6
        w1 = base * (1 - ((k + 1) / 4) ** 0.55) / 2 + 6
        d.line((x - w0, y0, x - w1, y1), fill=cor, width=10)
        d.line((x + w0, y0, x + w1, y1), fill=cor, width=10)
        d.line((x - w0, y0, x + w1, y1), fill=cor, width=4)
        d.line((x + w0, y0, x - w1, y1), fill=cor, width=4)
        d.line((x - w1, y1, x + w1, y1), fill=cor, width=8)
    d.arc((x - base * 0.32, chao - alt * 0.16, x + base * 0.32, chao + alt * 0.1), 180, 360, fill=cor, width=8)
    d.line((x, chao - alt, x, chao - alt - alt * 0.06), fill=cor, width=6)


def _ceu_noite(d, t, horiz):
    for y in range(0, int(horiz), 8):
        f_ = y / horiz
        c = tuple(int(a + (b - a) * f_) for a, b in zip((6, 10, 30), (30, 46, 92)))
        d.rectangle((0, y, W, y + 8), fill=c)
    for k in range(150):
        rnd = random.Random(k + 500)
        x, y = rnd.random() * W, rnd.random() * horiz * 0.95
        b = 140 + int(110 * abs(math.sin(t * 1.5 + k)))
        rr = 1.5 + rnd.random() * 1.8
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(b, b, min(255, b + 20)))


def _morro_gente(d, t, horiz, n=5, cor=(10, 14, 28)):
    d.polygon([(0, H), (0, horiz + 60), (W * 0.3, horiz - 10), (W * 0.62, horiz + 30), (W, horiz - 30), (W, H)], fill=cor)
    for k in range(n):
        x = W * (0.16 + k * 0.17)
        chao = horiz + 90 + (k % 2) * 20
        alt = 240 + (k % 3) * 20
        _pessoa(d, x, chao, alt, cor, t + k, olhos=False)
        if k % 2 == 0:                                   # braço apontando para o céu
            d.line((x + alt * 0.12, chao - alt * 0.62, x + alt * 0.4, chao - alt * 1.05), fill=cor, width=18)


def _apophis(img, cena, t, dur, n, p):
    """O asteroide Apophis. Sem modo: a Terra (em escala), o anel dos satélites geoestacionários e o asteroide
    passando por dentro dele ("de"/"ate" de 0 a 1 no caminho; "orbita": o caminho entorta depois da passagem;
    "espreme": o asteroide sendo apertado, com pedras soltando). Modos: "data" (calendário virando para sexta 13 de
    abril de 2029), "tamanho" (o asteroide ao lado de uma torre), "risco" (medidor da chance de bater; "de"/"ate" em %,
    "recorde": escala de perigo acendendo até o nível mais alto já dado), "ceu" (de noite, gente no morro e um pontinho
    andando entre as estrelas; "gente": quantas pessoas), "mapa" (a Terra virada para o Atlântico, com os lugares que veem
    a passagem), "perto" (close fora de escala: a Terra embaixo, os satélites e o asteroide grande passando), "medida"
    (régua da Terra ao asteroide), "mira" (a rota parecendo apontar para a Terra), "valor" (texto fixo no medidor), "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    rot = str(cena.get("rotulo", "")).upper()
    prog = _suave(t / max(0.1, dur * 0.9))
    if cena.get("data"):
        _estrelas(d, t)
        cx, cy, cw, ch = W / 2, H * 0.5, 820, 900
        d.rounded_rectangle((cx - cw / 2 + 14, cy - ch / 2 + 18, cx + cw / 2 + 14, cy + ch / 2 + 18), radius=40, fill=(0, 0, 0, 120))
        d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), radius=40, fill=(246, 246, 250))
        d.rounded_rectangle((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy - ch / 2 + 190), radius=40, fill=p["acento"])
        d.rectangle((cx - cw / 2, cy - ch / 2 + 140, cx + cw / 2, cy - ch / 2 + 190), fill=p["acento"])
        _centro_texto(d, cx, cy - ch / 2 + 95, "ABRIL 2029", _f(92), p["fundo"])
        sem = "DSTQQSS"
        x0, y0, cel = cx - cw / 2 + 50, cy - ch / 2 + 250, (cw - 100) / 7
        for k, s_ in enumerate(sem):
            _centro_texto(d, x0 + cel * (k + 0.5), y0, s_, _f(46), (120, 130, 150))
        mostrar = int(1 + _suave(t / max(0.1, dur * 0.55)) * 12.5)   # os dias vão aparecendo até o 13
        for dia in range(1, 31):
            col, lin = (dia - 1) % 7, (dia - 1) // 7      # 1º de abril de 2029 é domingo
            x, y = x0 + cel * (col + 0.5), y0 + 100 + lin * 115
            cor = (40, 48, 70) if dia <= mostrar else (210, 214, 224)
            if dia == 13 and mostrar >= 13:
                pulsa = 1 + 0.08 * math.sin(t * 8)
                rr = 56 * pulsa
                d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(232, 44, 56), width=10)
                cor = (232, 44, 56)
            _centro_texto(d, x, y, str(dia), _f(54), cor)
        if mostrar >= 13:
            _rotulo_caixa(d, H * 0.18, rot or "SEXTA-FEIRA 13", p)
        return
    if cena.get("tamanho"):
        horiz = H * 0.74
        for y in range(0, int(horiz), 8):
            f_ = y / horiz
            d.rectangle((0, y, W, y + 8), fill=tuple(int(a + (b - a) * f_) for a, b in zip((18, 30, 70), (70, 110, 170))))
        d.rectangle((0, horiz, W, H), fill=(24, 30, 44))
        alt = 820
        _torre(d, W * 0.3, horiz, alt, (16, 20, 34))
        s_ = _suave(t / max(0.1, dur * 0.35))
        ax, ay = W * 0.72 + (1 - s_) * 500, horiz - alt / 2
        _rocha(d, ax, ay, alt * 0.36, ang=1.45 + t * 0.15)
        if s_ > 0.95:                                    # régua: as duas alturas iguais
            d.line((W * 0.08, horiz - alt, W * 0.94, horiz - alt), fill=p["acento"] + (200,), width=5)
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    if cena.get("risco"):
        _estrelas(d, t, 70)
        de, ate = float(cena.get("de", 0)), float(cena.get("ate", 2.7))
        v = de + (ate - de) * _suave(t / max(0.1, dur * 0.35))
        if cena.get("recorde"):                          # escala de perigo de 0 a 10, acende até o nível 4
            nivel = int(prog * 4.99)
            x0, y0, bw = W * 0.08, H * 0.42, W * 0.84 / 11
            cores = [(240, 240, 245)] + [(80, 200, 110)] + [(250, 220, 60)] * 3 + [(255, 150, 40)] * 3 + [(232, 44, 56)] * 3
            for k in range(11):
                a_ = 255 if k <= nivel else 60
                h_ = 160 + k * 26
                d.rounded_rectangle((x0 + k * bw + 6, y0 + 300 - h_, x0 + (k + 1) * bw - 6, y0 + 300), radius=10,
                                    fill=cores[k] + (a_,))
            if nivel >= 4:
                x = x0 + 4.5 * bw
                yy = y0 + 300 - (160 + 4 * 26) - 60 + math.sin(t * 6) * 10
                d.polygon([(x - 30, yy - 40), (x + 30, yy - 40), (x, yy)], fill=p["acento"])
            _centro_texto(d, W / 2, y0 + 380, "ESCALA DE PERIGO", _f(56), p["acento2"])
            _rotulo_caixa(d, H * 0.2, rot or "RECORDE", p)
            return
        cx, cy, R = W / 2, H * 0.55, 360                 # medidor de ponteiro
        d.arc((cx - R, cy - R, cx + R, cy + R), 180, 360, fill=(60, 80, 120), width=60)
        fr = min(1.0, v / 3.0)
        cor = (232, 44, 56) if v > 0.5 else (80, 200, 110)
        if fr > 0.002:
            d.arc((cx - R, cy - R, cx + R, cy + R), 180, 180 + 180 * fr, fill=cor, width=60)
        a = math.pi + math.pi * fr
        d.line((cx, cy, cx + math.cos(a) * (R - 70), cy + math.sin(a) * (R - 70)), fill=p["fig"], width=16)
        d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=p["fig"])
        if v < 0.05:
            txt = "ZERO"
        elif cena.get("valor"):
            txt = str(cena["valor"])
        elif ate < de:                                   # descendo: sem número no caminho, só o ponteiro (nada que a narração não diga)
            txt = "..."
        else:
            txt = f"{v:.1f}%".replace(".", ",")
        _centro_texto(d, cx, cy + 150, txt, _fit(d, txt, 150), cor)
        _centro_texto(d, cx, cy + 270, "CHANCE DE BATER", _f(50), p["acento2"])
        _rocha(d, W * 0.78, H * 0.22, 80, ang=t * 0.6)
        if rot:
            _centro_texto(d, W / 2, H * 0.3, rot, _fit(d, rot, 60), p["acento"])
        return
    if cena.get("ceu"):
        horiz = H * 0.7
        _ceu_noite(d, t, horiz)
        x = W * 0.12 + (W * 0.76) * (0.15 + 0.7 * (t / max(0.1, dur)))
        y = H * 0.32 - math.sin((x / W) * math.pi) * 140
        for k in range(18, 0, -1):                       # rastro fraco
            xx = x - k * 9
            yy = H * 0.32 - math.sin((xx / W) * math.pi) * 140
            d.ellipse((xx - 3, yy - 3, xx + 3, yy + 3), fill=(255, 240, 200, 120 - k * 6))
        brilho = 7 + 2 * math.sin(t * 5)
        d.ellipse((x - brilho * 3, y - brilho * 3, x + brilho * 3, y + brilho * 3), fill=(255, 230, 160, 50))
        d.ellipse((x - brilho, y - brilho, x + brilho, y + brilho), fill=(255, 250, 230))
        if cena.get("seta", True):
            d.ellipse((x - 60, y - 60, x + 60, y + 60), outline=p["acento"] + (170,), width=5)
        _morro_gente(d, t, horiz, n=int(cena.get("gente", 5)))
        if rot:
            _rotulo_caixa(d, H * 0.12, rot, p)
        return
    if cena.get("mapa"):
        _estrelas(d, t)
        from . import globo
        cx, cy, R = W / 2, H * 0.55, 400
        lon_c, inc = -0.30, 0.3
        if globo.tem_mapa():
            tr = globo.terra(R, lon=lon_c, nuvens=t * 0.25, inclina=inc)
            img.paste(tr, (int(cx - tr.width / 2), int(cy - tr.height / 2)), tr)
            d = ImageDraw.Draw(img, "RGBA")
        else:
            _globo(d, cx, cy, R, 0, 0)
        # leste da América do Sul, norte da África e Europa (Live Science, mapas da passagem)
        for k, (la, lo) in enumerate([(-10, -40), (-20, -44), (-5, -36), (15, 5), (25, 15), (10, 20), (30, -5),
                                      (45, 5), (48, 15), (40, -4)]):
            la_, lo_ = math.radians(la), math.radians(lo) - lon_c
            X, yw, zw = math.cos(la_) * math.sin(lo_), math.sin(la_), math.cos(la_) * math.cos(lo_)
            Y = -yw * math.cos(inc) + zw * math.sin(inc)
            Z = yw * math.sin(inc) + zw * math.cos(inc)
            if Z <= 0.05:
                continue
            px_, py_ = cx + X * R, cy + Y * R
            f_ = _suave((t - k * 0.12) / 0.5)
            pul = (t * 1.2 + k * 0.3) % 1
            d.ellipse((px_ - 12 * f_, py_ - 12 * f_, px_ + 12 * f_, py_ + 12 * f_), fill=p["acento"] + (int(255 * f_),))
            rr = 12 + pul * 40
            d.ellipse((px_ - rr, py_ - rr, px_ + rr, py_ + rr), outline=p["acento"] + (int(200 * (1 - pul) * f_),), width=4)
        ax = W * 1.1 - (W * 1.3) * prog
        ay = cy - R - 160 + prog * 60
        for k in range(10, 0, -1):
            d.ellipse((ax + k * 14 - 4, ay - k * 2 - 4, ax + k * 14 + 4, ay - k * 2 + 4), fill=(255, 240, 200, 150 - k * 13))
        _rocha(d, ax, ay, 42, ang=t)
        if rot:
            _rotulo_caixa(d, H * 0.15, rot, p)
        return
    if cena.get("perto"):                                # close (fora de escala): a Terra embaixo, satélites e o asteroide passando
        _estrelas(d, t)
        cx, cy, re = W / 2, H * 1.12, 700
        _globo(d, cx, cy, re, t * 0.2)
        d = ImageDraw.Draw(img, "RGBA")
        rs = re * 1.9
        d.arc((cx - rs, cy - rs, cx + rs, cy + rs), 200, 340, fill=(86, 214, 255, 150), width=4)
        for k in range(9):
            a = math.radians(205 + k * 16.5 + t * 2)
            sx, sy = cx + math.cos(a) * rs, cy + math.sin(a) * rs
            d.rectangle((sx - 9, sy - 9, sx + 9, sy + 9), fill=(230, 236, 250))
            d.rectangle((sx - 34, sy - 4, sx - 11, sy + 4), fill=(86, 160, 255))
            d.rectangle((sx + 11, sy - 4, sx + 34, sy + 4), fill=(86, 160, 255))
        de, ate = float(cena.get("de", 0.0)), float(cena.get("ate", 1.0))
        u = de + (ate - de) * prog
        ax = W * 1.15 - u * W * 1.3
        ay = H * 0.64 - (1 - 4 * (u - 0.5) ** 2) * 60
        for k in range(16, 0, -1):
            d.ellipse((ax + k * 22 - 14, ay - k * 4 - 14, ax + k * 22 + 14, ay - k * 4 + 14), fill=(255, 220, 160, 110 - k * 6))
        _rocha(d, ax, ay, 95, ang=t * 0.5)
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    # visão de cima, em escala: Terra, anel geoestacionário (~6,6 raios do centro) e a passagem (~5,7 raios)
    _estrelas(d, t)
    cx, cy, re = W / 2, H * 0.56, 72
    _globo(d, cx, cy, re, t * 0.5)
    d = ImageDraw.Draw(img, "RGBA")
    rg = re * 6.6
    for k in range(72):                                  # anel tracejado
        a0, a1 = k * 5, k * 5 + 3
        d.arc((cx - rg, cy - rg, cx + rg, cy + rg), a0, a1, fill=(86, 214, 255, 150), width=4)
    for k in range(14):                                  # satélites
        a = k / 14 * 2 * math.pi + t * 0.15
        sx, sy = cx + math.cos(a) * rg, cy + math.sin(a) * rg
        d.rectangle((sx - 6, sy - 6, sx + 6, sy + 6), fill=(230, 236, 250))
        d.rectangle((sx - 22, sy - 3, sx - 8, sy + 3), fill=(86, 160, 255))
        d.rectangle((sx + 8, sy - 3, sx + 22, sy + 3), fill=(86, 160, 255))
    dmin = re * 5.7
    de, ate = float(cena.get("de", 0.0)), float(cena.get("ate", 1.0))
    s_ = de + (ate - de) * prog

    def caminho(u, curva):
        # u de 0 a 1: entra pela direita, passa por cima da Terra a dmin do centro (u = 0,5) e sai pela esquerda;
        # "curva" entorta a saída (a órbita muda depois da passagem)
        k = (u - 0.5) * 2
        return cx - k * 640, cy - dmin - k * k * 420 + curva * 520 * max(0.0, k) ** 1.6
    if cena.get("orbita"):
        pts0 = [caminho(u / 40, 0) for u in range(41)]
        for k in range(0, 40, 2):
            d.line(pts0[k] + pts0[k + 1], fill=(200, 205, 220, 120), width=4)
        curva = _suave(t / max(0.1, dur * 0.7))
        pts = [caminho(u / 40, curva) for u in range(41)]
        d.line(pts, fill=p["acento"] + (230,), width=7)
    else:
        pts = [caminho(u / 40 * s_, 0) for u in range(41)]
        if len(pts) > 1:
            d.line(pts, fill=p["acento"] + (180,), width=5)
    ax, ay = caminho(s_, 1.0 if cena.get("orbita") else 0)
    if cena.get("orbita"):
        ax, ay = caminho(0.5 + 0.5 * _suave(t / max(0.1, dur)), _suave(t / max(0.1, dur * 0.7)))
    aperta = 1.0
    if cena.get("espreme"):
        aperta = 1.0 + 0.22 * abs(math.sin(t * 3))
        for k in range(10):                              # pedrinhas soltando
            rnd = random.Random(k * 3)
            f_ = (t * 0.6 + rnd.random()) % 1
            a = rnd.random() * 2 * math.pi
            px_, py_ = ax + math.cos(a) * (50 + f_ * 120), ay + math.sin(a) * (50 + f_ * 120)
            d.ellipse((px_ - 5, py_ - 5, px_ + 5, py_ + 5), fill=(170, 160, 150, int(255 * (1 - f_))))
        for k in range(3):                               # linhas da gravidade puxando para a Terra
            f_ = (t * 0.8 + k / 3) % 1
            x1, y1 = ax + (cx - ax) * f_ * 0.7, ay + (cy - ay) * f_ * 0.7
            d.line((x1, y1, x1 + (cx - ax) * 0.08, y1 + (cy - ay) * 0.08), fill=(86, 214, 255, int(220 * (1 - f_))), width=6)
    d.ellipse((ax - 80, ay - 80, ax + 80, ay + 80), outline=p["acento"] + (150,), width=5)
    _rocha(d, ax, ay, 56 if cena.get("espreme") else 46, ang=t * 0.8, aperta=aperta)
    if cena.get("medida"):                               # régua da Terra até o asteroide
        d.line((cx, cy - re, ax, ay + 50), fill=(255, 255, 255, 200), width=5)
    if cena.get("mira"):                                 # a rota que parecia apontar para a Terra
        for k in range(0, 20, 2):
            f0, f1 = k / 20, (k + 1) / 20
            d.line((ax + (cx - ax) * f0, ay + (cy - ay) * f0, ax + (cx - ax) * f1, ay + (cy - ay) * f1), fill=(232, 44, 56, 220), width=7)
        rr = re + 20 + 12 * math.sin(t * 6)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(232, 44, 56), width=8)
    if rot:
        _rotulo_caixa(d, H * 0.13, rot, p)


QUADROS.update({"apophis": _apophis})


# ---------------------------------------------------------------- Betelgeuse (a estrela que vai virar supernova)
ORION = {"betelgeuse": (0.30, 0.30), "bellatrix": (0.70, 0.33), "alnitak": (0.42, 0.52), "alnilam": (0.50, 0.505),
         "mintaka": (0.58, 0.49), "saiph": (0.35, 0.72), "rigel": (0.71, 0.70)}
ORION_LINHAS = [("betelgeuse", "bellatrix"), ("betelgeuse", "alnitak"), ("bellatrix", "mintaka"), ("alnitak", "alnilam"),
                ("alnilam", "mintaka"), ("alnitak", "saiph"), ("mintaka", "rigel"), ("saiph", "rigel")]


def _brilho_estrela(d, x, y, r, cor, t, raios=True):
    for k in range(9, 0, -1):
        rr = r * (1 + k * 0.6)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=cor + (int(26 * (1 - k / 10)),))
    if raios:
        L = r * 5 * (1 + 0.06 * math.sin(t * 5))
        for a in (0, 90):
            ra = math.radians(a + 10)
            d.line((x - math.cos(ra) * L, y - math.sin(ra) * L, x + math.cos(ra) * L, y + math.sin(ra) * L),
                   fill=cor + (150,), width=max(2, int(r * 0.18)))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))


def _estrela(img, cena, t, dur, n, p):
    """Betelgeuse. Sem modo: o céu com Órion ("linhas": as linhas da constelação se desenhando; "destaca": círculo
    na Betelgeuse; "explode": ela vira supernova; "brilha": já explodida; "apaga": explodida e sumindo até deixar o
    ombro vazio; "lua": meia-lua no canto para comparar). Modos: "tamanho" (o Sol, um pontinho, ao lado da gigante
    vermelha), "neutrinos" (partículas atravessando a Terra antes da luz), "supernova" (close da explosão), "dia"
    (céu azul com o ponto brilhando de dia), "sombra" (você de noite com sombra no chão), "longe" (a Terra com a zona de
    perigo e a estrela muito longe), "meses" (12 meses; "ate": quantos acesos fortes), "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    rot = str(cena.get("rotulo", "")).upper()
    vermelho = (255, 110, 60)
    if cena.get("tamanho"):
        _estrelas(d, t, 60)
        cresce = _suave(t / max(0.1, dur * 0.6))
        R = 300 + 1000 * cresce                          # a borda da gigante subindo pela tela
        cx, cy = W / 2, H * 0.98 + R * 0.55
        for k in range(8, 0, -1):
            rr = R * (1 + k * 0.025)
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 90, 40, 20))
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(214, 70, 40))
        for k in range(30):                              # manchas de convecção
            rnd = random.Random(k)
            a = math.pi + rnd.random() * math.pi
            rr = R * (0.6 + rnd.random() * 0.38)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            m = R * (0.05 + rnd.random() * 0.05)
            d.ellipse((x - m, y - m, x + m, y + m), fill=(250, 120 + int(30 * math.sin(t * 2 + k)), 60, 120))
        sx, sy = W * 0.5, H * 0.3                        # o Sol: um pontinho
        d.ellipse((sx - 4, sy - 4, sx + 4, sy + 4), fill=(255, 230, 120))
        d.ellipse((sx - 40, sy - 40, sx + 40, sy + 40), outline=p["acento"], width=5)
        d.line((sx + 30, sy - 30, sx + 140, sy - 140), fill=p["acento"], width=6)
        d.text((sx + 150, sy - 210), "SOL", font=_f(70), fill=p["acento"])
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    if cena.get("neutrinos"):
        _estrelas(d, t, 70)
        cx, cy, R = W / 2, H * 0.56, 300
        _globo(d, cx, cy, R, t * 0.4)
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(46):                              # passam direto, por fora e por dentro da Terra
            rnd = random.Random(k * 5)
            y = cy - 620 + rnd.random() * 1240
            x = ((t * 900 + rnd.random() * 2000) % 2000) - 400
            d.line((x - 130, y + 40, x, y), fill=(86, 214, 255, 200), width=4)
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(200, 245, 255))
        pisca = (t % 0.6) < 0.3
        bx, by = cx, H * 0.24                          # detector no alto (embaixo fica a legenda)
        d.rounded_rectangle((bx - 220, by - 60, bx + 220, by + 60), radius=20, fill=(10, 20, 40, 230), outline=p["acento2"], width=4)
        d.ellipse((bx - 190, by - 18, bx - 154, by + 18), fill=(80, 230, 120) if pisca else (30, 60, 40))
        d.text((bx - 130, by - 30), "DETECTOR", font=_f(50), fill=p["fig"])
        if rot:
            _rotulo_caixa(d, H * 0.13 if by > H * 0.4 else H * 0.33, rot, p)
        return
    if cena.get("supernova"):
        _estrelas(d, t, 90)
        cx, cy = W / 2, H * 0.5
        f_ = t / max(0.1, dur)
        if f_ < 0.25:                                    # a gigante encolhe (o miolo desaba)
            r = 260 * (1 - _suave(f_ / 0.25) * 0.8)
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 70, 40))
        else:
            g = _suave((f_ - 0.25) / 0.6)
            for k in range(6, 0, -1):                    # casca de gás se espalhando
                rr = 60 + g * 520 * k / 6
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 160 - k * 10, 90, int(170 * (1 - g * 0.5))), width=14)
            _brilho_estrela(d, cx, cy, 50 + 60 * g, (190, 220, 255), t)
            flash = max(0.0, 1 - (f_ - 0.25) / 0.2)
            if flash > 0:
                d.rectangle((0, 0, W, H), fill=(255, 255, 255, int(200 * flash)))
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    if cena.get("dia") or cena.get("sombra"):
        horiz = H * 0.66
        dia = bool(cena.get("dia"))
        c1, c2 = ((60, 130, 220), (170, 210, 245)) if dia else ((8, 12, 34), (26, 40, 84))
        for y in range(0, int(horiz), 8):
            f_ = y / horiz
            d.rectangle((0, y, W, y + 8), fill=tuple(int(a + (b - a) * f_) for a, b in zip(c1, c2)))
        if not dia:
            _ceu_noite(d, t, horiz)
        sx, sy = W * 0.28, H * 0.24
        _brilho_estrela(d, sx, sy, 16, (200, 225, 255) if dia else (210, 230, 255), t)
        if dia:
            d.ellipse((W * 0.78 - 70, H * 0.26 - 70, W * 0.78 + 70, H * 0.26 + 70), fill=(255, 245, 200))
            chao_c = (60, 90, 70)
        else:
            chao_c = (30, 36, 52)
        d.rectangle((0, horiz, W, H), fill=chao_c)
        for k in range(9):                               # prédios e árvores no horizonte
            rnd = random.Random(k * 9)
            x = k * W / 8 - 40
            h_ = 90 + rnd.random() * 220
            d.rectangle((x, horiz - h_, x + 80 + rnd.random() * 40, horiz), fill=(40, 60, 90) if dia else (12, 16, 30))
        if cena.get("sombra"):
            px_, chao = W * 0.66, H * 0.72
            # a sombra cai do lado oposto à estrela
            dx, dy = (px_ - sx), (chao - sy)
            L = math.hypot(dx, dy)
            ux, uy = dx / L, dy / L
            comp = 420 * _suave(t / max(0.1, dur * 0.4))
            d.polygon([(px_ - 40, chao), (px_ + 40, chao), (px_ + 40 + ux * comp, chao + uy * comp * 0.35),
                       (px_ - 40 + ux * comp, chao + uy * comp * 0.35)], fill=(0, 0, 0, 150))
            _pessoa(d, px_, chao, 300, (210, 220, 240), t)
        if rot:
            _rotulo_caixa(d, H * 0.82 if dia else H * 0.12, rot, p)
        return
    if cena.get("longe"):
        _estrelas(d, t, 90)
        ex, ey, R = W * 0.68, H * 0.74, 70
        _globo(d, ex, ey, R, t * 0.4)
        d = ImageDraw.Draw(img, "RGBA")
        zr = 170 + 6 * math.sin(t * 3)
        d.ellipse((ex - zr, ey - zr, ex + zr, ey + zr), fill=(232, 44, 56, 40), outline=(232, 44, 56, 200), width=5)
        bx, by = W * 0.2, H * 0.26
        _brilho_estrela(d, bx, by, 14, vermelho, t)
        f_ = _suave(t / max(0.1, dur * 0.7))
        n_ = int(24 * f_)
        for k in range(n_):
            a0 = k / 24
            x1, y1 = bx + (ex - bx) * a0, by + (ey - by) * a0
            x2, y2 = bx + (ex - bx) * (a0 + 0.022), by + (ey - by) * (a0 + 0.022)
            d.line((x1, y1, x2, y2), fill=(255, 255, 255, 170), width=5)
        if rot:
            _rotulo_caixa(d, H * 0.5, rot, p)
        return
    if cena.get("meses"):
        _estrelas(d, t, 70)
        ate = int(cena.get("ate", 3))
        mostrar = _suave(t / max(0.1, dur * 0.7)) * 12
        nomes = "JFMAMJJASOND"
        x0, y0, cw, ch = W * 0.1, H * 0.5, W * 0.8 / 4, 200
        for k in range(12):
            col, lin = k % 4, k // 4
            x, y = x0 + col * cw, y0 + lin * (ch + 20)
            aceso = k < mostrar
            forte = k < ate
            cor = (255, 240, 200, 255) if (aceso and forte) else ((150, 170, 210, 200) if aceso else (60, 70, 100, 120))
            d.rounded_rectangle((x + 8, y, x + cw - 8, y + ch), radius=18, fill=cor[:3] + (60 if aceso else 30,), outline=cor, width=5)
            if aceso:
                rr = 26 if forte else 12
                d.ellipse((x + cw / 2 - rr, y + ch / 2 - rr, x + cw / 2 + rr, y + ch / 2 + rr), fill=cor)
        _brilho_estrela(d, W / 2, H * 0.3, 26, (200, 225, 255), t)
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    # céu com Órion
    for y in range(0, H, 8):
        f_ = y / H
        d.rectangle((0, y, W, y + 8), fill=tuple(int(a + (b - a) * f_) for a, b in zip((4, 8, 26), (20, 30, 70))))
    _estrelas(d, t, 90)
    pos = {k: (x * W, y * H) for k, (x, y) in ORION.items()}
    if cena.get("linhas"):
        f_ = _suave(t / max(0.1, dur * 0.8)) * len(ORION_LINHAS)
        for k, (a, b) in enumerate(ORION_LINHAS):
            q = min(1.0, max(0.0, f_ - k))
            if q <= 0:
                continue
            (x1, y1), (x2, y2) = pos[a], pos[b]
            d.line((x1, y1, x1 + (x2 - x1) * q, y1 + (y2 - y1) * q), fill=(140, 180, 255, 140), width=4)
    some = 0.0
    explode = 0.0
    if cena.get("explode"):
        explode = _suave((t - dur * 0.15) / max(0.1, dur * 0.4))
    if cena.get("brilha"):
        explode = 1.0
    if cena.get("apaga"):
        explode, some = 1.0, _suave(t / max(0.1, dur * 0.7))
    for nome, (x, y) in pos.items():
        if nome == "betelgeuse":
            continue
        r = 9 if nome in ("rigel",) else 7
        _brilho_estrela(d, x, y, r, (180, 210, 255), t, raios=False)
    bx, by = pos["betelgeuse"]
    if explode <= 0:
        r = 11 + 1.5 * math.sin(t * 3)
        _brilho_estrela(d, bx, by, r, vermelho, t, raios=False)
        d.ellipse((bx - r * 0.7, by - r * 0.7, bx + r * 0.7, by + r * 0.7), fill=(255, 170, 120))
    elif some < 1:
        r = (11 + 44 * explode) * (1 - some * 0.95)
        cor = tuple(int(a + (b - a) * explode) for a, b in zip(vermelho, (200, 225, 255)))
        _brilho_estrela(d, bx, by, r, cor, t)
    if some > 0.9 or cena.get("vazio"):
        for k in range(0, 360, 30):
            d.arc((bx - 50, by - 50, bx + 50, by + 50), k, k + 15, fill=(255, 255, 255, 160), width=4)
    if cena.get("destaca"):
        rr = 60 + 8 * math.sin(t * 4)
        d.ellipse((bx - rr, by - rr, bx + rr, by + rr), outline=p["acento"], width=6)
    if cena.get("lua"):
        lx, ly, lr = W * 0.75, H * 0.16, 70
        d.ellipse((lx - lr, ly - lr, lx + lr, ly + lr), fill=(60, 64, 80))
        d.pieslice((lx - lr, ly - lr, lx + lr, ly + lr), 90, 270, fill=(240, 236, 220))
    if rot:
        _rotulo_caixa(d, H * 0.13, rot, p)


QUADROS.update({"estrela": _estrela})


# ---------------------------------------------------------------- oceano em camadas (descida até a fossa)
ZONAS_MAR = [(0, 200, "ZONA DO SOL", (40, 130, 215)), (200, 1000, "CREPÚSCULO", (16, 58, 120)),
             (1000, 4000, "MEIA-NOITE", (5, 14, 40)), (4000, 6000, "ABISMO", (3, 8, 22)),
             (6000, 11000, "FOSSA", (2, 4, 12))]          # limites da NOAA (JetStream, "Layers of the Ocean")


def _cor_mar(prof):
    for a, b, _, c in ZONAS_MAR:
        if prof < b:
            prox = next((z[3] for z in ZONAS_MAR if z[0] == b), c)
            f_ = (prof - a) / (b - a)
            return tuple(int(x + (y - x) * f_ ** 2) for x, y in zip(c, prox))
    return ZONAS_MAR[-1][3]


def _submarino(d, sx, sy, p, t, luz=True, esc=1.0):
    """Submarino com volume: casco com sombra embaixo e brilho em cima, janelas com reflexo, hélice girando."""
    am = p["acento"]
    esc_ = lambda v: v * esc
    sombra = tuple(int(v * 0.62) for v in am)
    brilho = tuple(min(255, int(v * 1.12)) for v in am)
    if luz:
        d.polygon([(sx - esc_(200), sy + esc_(40)), (sx - esc_(250), sy + esc_(60)), (sx - esc_(560), sy + esc_(560)),
                   (sx + esc_(80), sy + esc_(560))], fill=(255, 240, 170, 60))
    d.rounded_rectangle((sx - esc_(230), sy - esc_(90), sx + esc_(230), sy + esc_(90)), radius=int(esc_(90)), fill=sombra)
    d.rounded_rectangle((sx - esc_(226), sy - esc_(90), sx + esc_(226), sy + esc_(56)), radius=int(esc_(80)), fill=am)
    d.rounded_rectangle((sx - esc_(170), sy - esc_(76), sx + esc_(150), sy - esc_(50)), radius=int(esc_(14)), fill=brilho)
    d.rounded_rectangle((sx - esc_(70), sy - esc_(150), sx + esc_(70), sy - esc_(70)), radius=int(esc_(30)), fill=am)
    d.rectangle((sx - esc_(52), sy - esc_(140), sx + esc_(40), sy - esc_(126)), fill=brilho)
    for k in range(-3, 4):                               # rebites
        d.ellipse((sx + k * esc_(60) - 5, sy + esc_(66) - 5, sx + k * esc_(60) + 5, sy + esc_(66) + 5), fill=sombra)
    for wx in (-105, 25):
        d.ellipse((sx + esc_(wx - 45), sy - esc_(45), sx + esc_(wx + 45), sy + esc_(45)), fill=(20, 30, 50), outline=(40, 48, 66), width=int(esc_(12)))
        d.ellipse((sx + esc_(wx - 30), sy - esc_(30), sx + esc_(wx + 30), sy + esc_(30)), fill=p["acento2"])
        d.ellipse((sx + esc_(wx - 20), sy - esc_(24), sx + esc_(wx - 4), sy - esc_(8)), fill=(240, 250, 255))
    d.polygon([(sx + esc_(225), sy), (sx + esc_(290), sy - esc_(70)), (sx + esc_(290), sy + esc_(70))], fill=sombra)
    h = math.sin(t * 14) * esc_(40)
    d.line((sx + esc_(300), sy - h, sx + esc_(300), sy + h), fill=(200, 200, 210), width=int(esc_(16)))
    d.ellipse((sx - esc_(250), sy + esc_(20), sx - esc_(214), sy + esc_(56)), fill=(255, 250, 220))   # farol


def _lula(d, x, y, s, cor, t):
    d.polygon([(x, y - s), (x - s * 0.35, y - s * 0.3), (x - s * 0.3, y + s * 0.4), (x + s * 0.3, y + s * 0.4),
               (x + s * 0.35, y - s * 0.3)], fill=cor)
    for k in range(6):
        ox = (k - 2.5) * s * 0.1
        bal = math.sin(t * 4 + k) * s * 0.12
        d.line((x + ox, y + s * 0.4, x + ox + bal, y + s * 1.1), fill=cor, width=max(3, int(s * 0.06)))


def _cachalote(d, x, y, s, cor):
    d.rounded_rectangle((x - s, y - s * 0.32, x + s * 0.3, y + s * 0.32), radius=int(s * 0.3), fill=cor)
    d.ellipse((x - s * 0.1, y - s * 0.26, x + s * 0.9, y + s * 0.26), fill=cor)
    d.polygon([(x + s * 0.8, y), (x + s * 1.25, y - s * 0.3), (x + s * 1.15, y), (x + s * 1.25, y + s * 0.3)], fill=cor)
    d.ellipse((x - s * 0.78, y - s * 0.12, x - s * 0.7, y - s * 0.04), fill=(10, 10, 16))


def _oceano(img, cena, t, dur, n, p):
    """Descida pelas camadas do mar. "de"/"ate": profundidade em metros (o fundo muda de cor com ela e aparece o
    nome da zona). Bichos de cada zona: "peixes" (cardume com raios de sol), "lulas" (lulas e krill), "brilho"
    (bichos que brilham no escuro), "cachalote", "paredes" (as paredes da fossa se fechando), "peixe_caracol"
    (peixe-caracol pálido na luz do farol), "fundo" (o chão da fossa). "zonas": o mar em corte com as cinco camadas
    e o submarino descendo por elas. "rotulo"; "nome_zona": false esconde o nome da zona."""
    d = ImageDraw.Draw(img, "RGBA")
    rot = str(cena.get("rotulo", "")).upper()
    de, ate = float(cena.get("de", 0)), float(cena.get("ate", 0))
    prog = _suave(t / max(0.1, dur * 0.85))
    prof = de + (ate - de) * prog
    if cena.get("zonas"):
        topo, base = H * 0.2, H * 0.96
        esc = lambda m: topo + (base - topo) * (math.log10(1 + m / 50) / math.log10(1 + 11000 / 50))
        d.rectangle((0, 0, W, topo), fill=(150, 205, 250))
        for y in range(int(topo), int(base), 4):
            lo, hi = 0.0, 11000.0                        # inverte a escala por busca simples
            for _ in range(20):
                mid = (lo + hi) / 2
                if esc(mid) < y:
                    lo = mid
                else:
                    hi = mid
            d.rectangle((0, y, W, y + 4), fill=_cor_mar(lo))
        d.rectangle((0, base, W, H), fill=(40, 34, 30))
        for a, b, nome, _ in ZONAS_MAR:
            y0, y1 = esc(a), esc(b)
            d.line((0, y0, W, y0), fill=(255, 255, 255, 60), width=3)
            d.text((W * 0.06, (y0 + y1) / 2 - 30), nome, font=_f(54), fill=(230, 240, 255, 235))
        sy = esc(prof)
        _submarino(d, W * 0.74, min(sy, H * 0.93), p, t, luz=prof > 300, esc=0.42)
        if rot:
            _rotulo_caixa(d, H * 0.1, rot, p)
        return
    d.rectangle((0, 0, W, H), fill=_cor_mar(prof))
    if prof < 220:                                       # raios de sol vindo de cima
        a_ = int(70 * (1 - prof / 220))
        for k in range(6):
            x = W * (0.1 + k * 0.17) + math.sin(t * 0.8 + k) * 30
            d.polygon([(x - 30, 0), (x + 30, 0), (x + 160, H), (x + 40, H)], fill=(255, 255, 220, a_))
    vel = 1.0 if ate > de else 0.25
    for k in range(70):                                  # neve marinha subindo: sensação de descer
        rnd = random.Random(k * 11)
        x = rnd.random() * W
        y = (rnd.random() * H - t * (240 * vel + rnd.random() * 80)) % H
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(200, 220, 240, 90 if prof > 200 else 50))
    sx, sy = W / 2 + math.sin(t * 1.1) * 12, H * 0.42 + math.sin(t * 1.7) * 14
    if cena.get("paredes"):                              # paredes da fossa se fechando
        f_ = 0.6 + 0.4 * prog
        for lado in (-1, 1):
            pts = [(W / 2 + lado * W * 0.5, -10)]
            for k in range(12):
                y = k * H / 11
                rnd = random.Random(k * 3 + (lado > 0))
                x = W / 2 + lado * (W * 0.5 - W * 0.16 * f_ - rnd.random() * 50 + ((t * 120 + y) % 60) * 0)
                pts.append((x, y))
            pts.append((W / 2 + lado * W * 0.6, H + 10))
            pts.append((W / 2 + lado * W * 0.6, -10))
            d.polygon(pts, fill=(28, 24, 26))
    if cena.get("peixes"):
        for k in range(16):
            rnd = random.Random(k)
            fx = (W + 200 - ((t * 160 + rnd.random() * W * 1.6) % (W + 400)))
            fy = H * 0.66 + rnd.random() * 380 + math.sin(t * 3 + k) * 14
            s = 26 + rnd.random() * 10
            d.ellipse((fx - s, fy - s * 0.4, fx + s, fy + s * 0.4), fill=(210, 232, 250))
            d.polygon([(fx + s * 0.8, fy), (fx + s * 1.5, fy - s * 0.5), (fx + s * 1.5, fy + s * 0.5)], fill=(210, 232, 250))
    if cena.get("lulas"):
        for k in range(4):
            rnd = random.Random(k * 7)
            x = W * (0.15 + 0.7 * rnd.random())
            y = (H * 0.65 + rnd.random() * 500 - t * 60 * (1 + k % 2)) % H + 300 * (k % 2)
            _lula(d, x, min(y, H * 0.92), 60 + k * 8, (190, 90, 110, 220), t + k)
        for k in range(60):                              # krill
            rnd = random.Random(k * 17)
            x = (rnd.random() * W + t * 30) % W
            y = H * 0.62 + rnd.random() * H * 0.36
            d.ellipse((x - 4, y - 2, x + 4, y + 2), fill=(240, 160, 140, 160))
    if cena.get("brilho") or cena.get("lulas"):
        for k in range(40 if cena.get("brilho") else 14):  # bioluminescência piscando
            rnd = random.Random(k * 29)
            x, y = rnd.random() * W, H * 0.55 + rnd.random() * H * 0.43
            if not cena.get("brilho"):
                y = rnd.random() * H
            a_ = abs(math.sin(t * (1.5 + rnd.random() * 2) + k))
            cor = (80, 240, 255) if k % 3 else (140, 255, 170)
            for rr, al in ((22, 40), (10, 120), (4, 255)):
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=cor + (int(al * a_),))
    if cena.get("cachalote"):
        cx_ = W + 520 - ((t * 200) % (W + 1100))
        _cachalote(d, cx_, H * 0.78, 300, (70, 76, 92))
    if cena.get("fundo"):
        d.polygon([(0, H * 0.84), (W * 0.3, H * 0.82), (W * 0.6, H * 0.85), (W, H * 0.83), (W, H), (0, H)], fill=(58, 50, 44))
        for k in range(7):                               # bolotas no chão (seres de uma célula só, xenofióforos)
            rnd = random.Random(k * 41)
            x = W * (0.08 + 0.85 * rnd.random())
            y = H * 0.86 + rnd.random() * 40
            r = 18 + rnd.random() * 16
            d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.5), fill=(150, 130, 110))
    if cena.get("peixe_caracol"):
        fx = W * 0.62 + math.sin(t * 0.7) * 120
        fy = H * 0.74 + math.sin(t * 1.3) * 16
        d.polygon([(sx - 120, sy + 40), (sx - 60, sy + 40), (fx + 260, fy + 140), (fx - 220, fy + 140)], fill=(255, 240, 170, 40))
        cor = (244, 214, 220)
        d.ellipse((fx - 110, fy - 46, fx + 40, fy + 46), fill=cor)
        d.polygon([(fx + 20, fy - 40), (fx + 200, fy - 8 + math.sin(t * 6) * 10), (fx + 200, fy + 12 + math.sin(t * 6) * 10),
                   (fx + 20, fy + 40)], fill=cor)
        d.ellipse((fx - 86, fy - 20, fx - 64, fy + 2), fill=(30, 30, 50))
    _submarino(d, sx, sy, p, t, luz=cena.get("luz", prof > 300))
    if cena.get("nome_zona", True) and not rot:
        nome = next((z[2] for z in ZONAS_MAR if prof < z[1]), ZONAS_MAR[-1][2])
        _rotulo_caixa(d, H * 0.13, nome, p)
    if rot:
        _rotulo_caixa(d, H * 0.13, rot, p)


QUADROS.update({"oceano": _oceano})


# ---------------------------------------------------------------- Paradoxo de Fermi (cadê todo mundo?)
def _galaxia_pts():
    """Pontos fixos de uma galáxia espiral de 2 braços (raio 0 a 1), com cor e brilho de cada estrela."""
    k = ("galaxia_pts",)
    if k not in _cache:
        rng = np.random.default_rng(11)
        n = 1500
        braco = rng.integers(0, 2, n)
        r = rng.random(n) ** 0.7
        ang = braco * math.pi + r * 4.2 + rng.normal(0, 0.28, n) * (1.2 - r)
        r = r + rng.normal(0, 0.03, n)
        nb = 350                                        # bojo no meio
        rb = np.abs(rng.normal(0, 0.12, nb))
        ab = rng.random(nb) * 2 * math.pi
        r = np.concatenate([r, rb])
        ang = np.concatenate([ang, ab])
        cor = np.where(r[:, None] < 0.25, np.array([255, 226, 170]), np.array([200, 226, 255]))
        bri = 0.45 + 0.55 * rng.random(len(r))
        _cache[k] = (r, ang, cor, bri, rng.random(len(r)))
    return _cache[k]


def _galaxia(img, cx, cy, R, t, inclina=0.55, giro=0.05, mostra=1.0, apaga=0.0):
    """Galáxia espiral girando devagar. "mostra" (0 a 1): quantas estrelas já acenderam; "apaga": escurece tudo."""
    r, ang, cor, bri, ordem = _galaxia_pts()
    kg = ("galaxia_brilho", int(R))
    if kg not in _cache:                                # brilho do miolo e névoa dos braços, feito uma vez
        g = Image.new("RGBA", (int(R * 2.6), int(R * 2.6)), (0, 0, 0, 0))
        dg = ImageDraw.Draw(g)
        c = g.width / 2
        dg.ellipse((c - R * 0.32, c - R * 0.32, c + R * 0.32, c + R * 0.32), fill=(255, 220, 160, 150))
        dg.ellipse((c - R * 0.9, c - R * 0.9, c + R * 0.9, c + R * 0.9), fill=(90, 120, 200, 40))
        _cache[kg] = g.filter(ImageFilter.GaussianBlur(R * 0.12))
    g = _cache[kg]
    gg = g.resize((g.width, max(2, int(g.height * inclina))))
    alfa = (1 - apaga) * min(1.0, mostra * 1.4)
    if alfa > 0.02:
        a = gg.getchannel("A").point(lambda v: int(v * alfa))
        gg.putalpha(a)
        img.paste(gg, (int(cx - gg.width / 2), int(cy - gg.height / 2)), gg)
    d = ImageDraw.Draw(img, "RGBA")
    a2 = ang + t * giro
    xs = cx + np.cos(a2) * r * R
    ys = cy + np.sin(a2) * r * R * inclina
    for i in range(len(r)):
        if ordem[i] > mostra:
            continue
        b = bri[i] * (1 - apaga) * (0.75 + 0.25 * math.sin(t * 3 + i))
        if b < 0.05:
            continue
        s = 2.4 if bri[i] > 0.9 else 1.6
        c_ = tuple(int(v) for v in cor[i]) + (int(255 * b),)
        d.ellipse((xs[i] - s, ys[i] - s, xs[i] + s, ys[i] + s), fill=c_)
    return xs, ys


def _olho(d, x, y, s, t, k, cor=(255, 214, 60)):
    """Par de olhos brilhando no escuro: amendoados e inclinados (bravos), com pupila de fenda; piscam de vez em quando."""
    fase = (t * 0.7 + k * 0.37) % 3.0
    aberto = 1.0 if fase > 0.18 else abs(fase - 0.09) / 0.09
    for lado in (-1, 1):
        ex = x + lado * s * 1.05
        h = s * 0.36 * max(0.08, aberto)
        pts_c, pts_b = [], []
        for i in range(13):                             # amêndoa: o canto de dentro mais baixo
            u = i / 12
            px = ex + (u - 0.5) * s * 1.4
            incl = (u - 0.5) * lado * s * 0.32
            pts_c.append((px, y - h * math.sin(math.pi * u) + incl))
            pts_b.append((px, y + h * 0.75 * math.sin(math.pi * u) + incl))
        forma = pts_c + pts_b[::-1]
        for g in range(3, 0, -1):                       # brilho em volta
            gg = g * s * 0.1
            d.ellipse((ex - s * 0.7 - gg, y - h - gg, ex + s * 0.7 + gg, y + h + gg), fill=cor + (18,))
        d.polygon(forma, fill=cor + (255,))
        if aberto > 0.4:
            d.ellipse((ex - s * 0.09, y - h * 0.8, ex + s * 0.09, y + h * 0.7), fill=(10, 8, 4, 255))


def _arvore(d, x, chao, alt, cor):
    """Pinheiro escuro em silhueta."""
    d.rectangle((x - alt * 0.03, chao - alt * 0.2, x + alt * 0.03, chao), fill=cor)
    for k in range(4):
        y0 = chao - alt * (0.15 + k * 0.22)
        larg = alt * (0.32 - k * 0.06)
        d.polygon([(x - larg, y0), (x + larg, y0), (x, y0 - alt * 0.34)], fill=cor)


def _ondas_radio(d, x, y, t, cor, n=4, vel=150, max_r=520, larg=6):
    for k in range(n):
        rr = ((t * vel + k * max_r / n) % max_r) + 10
        a = int(220 * (1 - rr / max_r))
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=cor + (a,), width=larg)


def _fermi(img, cena, t, dur, n, p):
    """Paradoxo de Fermi. Sem modo: a galáxia ("conta": as estrelas acendendo aos poucos; "planetas": alguns pontos
    ganham planetas girando em volta; "busca": um radar varre a galáxia e só acha silêncio, com "?"; "onda": colônias
    se espalhando de um ponto até cobrir a galáxia). Modos: "almoco" (mesa de almoço de três cientistas genéricos e o
    balão "CADÊ TODO MUNDO?"), "tempo" (régua da idade da galáxia e o fiozinho vermelho do tempo para ocupá-la),
    "primeiros" (a Terra sozinha com luz em cima, a galáxia escura em volta), "filtro" (muralha brilhante; os pontos
    batem e somem, quase nenhum passa; "frente": a Terra embaixo, indo na direção dela), "floresta" (árvores escuras
    com olhos brilhando; "grita": a Terra no meio soltando ondas de rádio e os olhos se virando), "votar" (cartões
    1, 2 e 3). "rotulo" em qualquer um."""
    d = ImageDraw.Draw(img, "RGBA")
    rot = str(cena.get("rotulo", "")).upper()
    f_ = t / max(0.1, dur)
    if cena.get("almoco"):
        _estrelas(d, t, 40)
        d.rectangle((0, H * 0.18, W, H * 0.5), fill=(30, 60, 120))          # janela com o deserto lá fora
        d.polygon([(0, H * 0.44), (W * 0.25, H * 0.36), (W * 0.5, H * 0.42), (W * 0.78, H * 0.33), (W, H * 0.4),
                   (W, H * 0.5), (0, H * 0.5)], fill=(150, 96, 70))
        d.ellipse((W * 0.72, H * 0.21, W * 0.82, H * 0.21 + W * 0.1), fill=(255, 220, 120))
        for x in (W * 0.33, W * 0.66):
            d.rectangle((x - 8, H * 0.18, x + 8, H * 0.5), fill=(20, 26, 48))
        d.rectangle((0, H * 0.17, W, H * 0.19), fill=(20, 26, 48))
        d.rectangle((0, H * 0.5, W, H * 0.52), fill=(20, 26, 48))
        chao = H * 0.7
        for k, x in enumerate((W * 0.2, W * 0.5, W * 0.8)):
            fala = k == 1
            _pessoa(d, x, chao, 360, (236, 240, 250) if fala else (150, 170, 210), t, "parado", fundo=(22, 50, 104))
        d.rounded_rectangle((W * 0.04, H * 0.62, W * 0.96, H * 0.655), radius=10, fill=(150, 104, 70))   # mesa
        d.rectangle((W * 0.1, H * 0.655, W * 0.13, H * 0.72), fill=(110, 76, 50))
        d.rectangle((W * 0.87, H * 0.655, W * 0.9, H * 0.72), fill=(110, 76, 50))
        for x in (W * 0.2, W * 0.5, W * 0.8):                                 # bandejas e xícaras
            d.rounded_rectangle((x - 90, H * 0.605, x + 90, H * 0.623), radius=6, fill=(200, 205, 215))
            d.rounded_rectangle((x + 40, H * 0.58, x + 76, H * 0.607), radius=6, fill=(250, 250, 250))
            for k in range(2):                                                 # vapor
                vy = H * 0.57 - ((t * 60 + k * 40) % 80)
                d.ellipse((x + 52 + math.sin(t * 3 + k) * 8, vy - 8, x + 64 + math.sin(t * 3 + k) * 8, vy + 8),
                          fill=(255, 255, 255, 90))
        txt = "CADÊ TODO MUNDO?"
        mostra = txt[:int(len(txt) * min(1.0, max(0.0, (f_ - 0.15) / 0.45)))]
        if f_ > 0.12:
            bx, by = W / 2, H * 0.36
            d.rounded_rectangle((W * 0.05, by - 80, W * 0.95, by + 80), radius=40, fill=(255, 255, 255, 245), outline=p["acento"], width=6)
            d.polygon([(W * 0.47, by + 78), (W * 0.53, by + 78), (W * 0.5, by + 150)], fill=(255, 255, 255, 245))
            _centro_texto(d, bx, by, mostra or " ", _fit(d, txt, 78), (14, 24, 54))
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    if cena.get("tempo"):
        _estrelas(d, t, 60)
        x0, x1, y = W * 0.08, W * 0.92, H * 0.42
        cresce = _suave(f_ / 0.45)
        d.rounded_rectangle((x0, y - 50, x1, y + 50), radius=50, outline=p["apagado"], width=6)
        d.rounded_rectangle((x0, y - 50, x0 + (x1 - x0) * cresce, y + 50), radius=50, fill=p["acento2"])
        _centro_texto(d, W / 2, y - 120, "IDADE DA GALÁXIA", _f(62), p["acento2"])
        if f_ > 0.5:                                    # o fio vermelho: o tempo para ocupar tudo
            g = _suave((f_ - 0.5) / 0.2)
            xs_ = x1 - 10
            d.rectangle((xs_ - 3, y - 50, xs_ + 3, y + 50), fill=(232, 60, 60, int(255 * g)))
            d.line((xs_, y + 60, xs_ - 140, y + 230), fill=(232, 60, 60, int(255 * g)), width=8)
            d.ellipse((xs_ - 70, y - 70, xs_ + 40, y + 70), outline=(232, 60, 60, int(255 * g)), width=6)
            ft = _f(60)
            d.text((W * 0.16, y + 250), "TEMPO PARA", font=ft, fill=(255, 110, 100, int(255 * g)))
            d.text((W * 0.16, y + 320), "OCUPAR TUDO", font=ft, fill=(255, 110, 100, int(255 * g)))
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    if cena.get("primeiros"):
        _estrelas(d, t, 50)
        _galaxia(img, W / 2, H * 0.47, 520, t, apaga=0.75)
        d = ImageDraw.Draw(img, "RGBA")
        cx, cy = W / 2, H * 0.47
        luz = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # cone de luz de cima até a Terra
        ImageDraw.Draw(luz).polygon([(cx - 60, 0), (cx + 60, 0), (cx + 300, cy + 40), (cx - 300, cy + 40)], fill=(255, 240, 190, 60))
        luz = luz.filter(ImageFilter.GaussianBlur(30))
        img.paste(luz, (0, 0), luz)
        d = ImageDraw.Draw(img, "RGBA")
        R = 150 + 20 * _suave(f_)
        _globo(d, cx, cy, R, t * 0.6)
        d = ImageDraw.Draw(img, "RGBA")
        pulso = 1 + 0.06 * math.sin(t * 4)
        d.ellipse((cx - R * 1.3 * pulso, cy - R * 1.3 * pulso, cx + R * 1.3 * pulso, cy + R * 1.3 * pulso), outline=p["acento"], width=5)
        if rot:
            _rotulo_caixa(d, H * 0.15, rot, p)
        return
    if cena.get("filtro"):
        _estrelas(d, t, 60)
        wy = H * 0.34                                   # a muralha brilhante atravessando a tela
        for k in range(6, 0, -1):
            d.rectangle((0, wy - 30 - k * 14, W, wy + 30 + k * 14), fill=(255, 80, 70, 14))
        d.rectangle((0, wy - 30, W, wy + 30), fill=(255, 96, 80))
        for k in range(0, W, 90):                       # tijolos
            d.line((k + (wy % 2) * 45, wy - 30, k, wy + 30), fill=(170, 40, 40), width=4)
        d.line((0, wy, W, wy), fill=(170, 40, 40), width=4)
        frente = cena.get("frente")
        for k in range(24 if not frente else 10):       # pontos (civilizações) subindo e batendo na muralha
            rnd = random.Random(k * 13)
            x = W * (0.06 + rnd.random() * 0.88)
            vel = 220 + rnd.random() * 160
            ciclo = (H * 0.75 - wy) / vel + 1.0
            tt = (t + rnd.random() * ciclo) % ciclo
            y = H * 0.72 - tt * vel
            passa = k == 7 and not frente
            if y < wy + 40 and not passa:
                g = min(1.0, (wy + 40 - y) / 60)
                r = 12 + 30 * g
                d.ellipse((x - r, wy + 40 - r, x + r, wy + 40 + r), outline=(255, 200, 120, int(200 * (1 - g))), width=4)
                continue
            d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=p["acento2"] + (230,))
            d.line((x, y + 14, x, y + 60), fill=p["acento2"] + (90,), width=6)
        if not frente:
            rnd = random.Random(7 * 13)
            x = W * (0.06 + rnd.random() * 0.88)
            d.ellipse((x - 14, wy - 130 - 14, x + 14, wy - 130 + 14), fill=(120, 255, 140))   # o único que passou
        if frente:                                      # a Terra embaixo, chegando mais perto
            cy = H * 0.64 - 80 * _suave(f_)
            _globo(d, W / 2, cy, 140, t * 0.5)
            d = ImageDraw.Draw(img, "RGBA")
            for k in range(3):
                yy = cy - 190 - k * 60 - (t * 80 % 60)
                d.polygon([(W / 2 - 40, yy + 30), (W / 2 + 40, yy + 30), (W / 2, yy - 10)], fill=p["acento"] + (200 - k * 60,))
        _centro_texto(d, W / 2, wy - 110 if frente else wy + 120, "GRANDE FILTRO", _f(74), (255, 236, 220))
        if rot:
            _rotulo_caixa(d, H * 0.12, rot, p)
        return
    if cena.get("floresta"):
        d.rectangle((0, 0, W, H), fill=(4, 8, 20, 170))
        _estrelas(d, t, 60)
        grita = cena.get("grita")
        cx, cy = W / 2, H * 0.4
        if not grita:                                   # fileira de trás, um pouco mais clara
            for k in range(8):
                rnd = random.Random(k * 5 + 2)
                _arvore(d, W * (k / 7) + (rnd.random() - 0.5) * 80, H * 0.7, 760 + rnd.random() * 200, (14, 26, 52))
        if grita:
            _ondas_radio(d, cx, cy, t, p["acento2"], n=5, vel=220, max_r=640, larg=7)
            _globo(d, cx, cy, 130, t * 0.6)
            d = ImageDraw.Draw(img, "RGBA")
        for k in range(18):                             # olhos no escuro
            rnd = random.Random(k * 29)
            if grita:                                   # em roda, olhando para a Terra
                ang = rnd.random() * 2 * math.pi
                dist = 330 + rnd.random() * 200
                x, y = cx + math.cos(ang) * dist, cy + math.sin(ang) * dist * 0.9
            else:
                x, y = W * (0.08 + rnd.random() * 0.84), H * (0.3 + rnd.random() * 0.34)
            aparece = min(1.0, max(0.0, (f_ * 1.6 - rnd.random() * 0.6) / 0.3))
            if aparece <= 0 or y > H * 0.68 or y < H * 0.14:
                continue
            s = 20 + rnd.random() * 14
            cor = rnd.choice([(255, 214, 60), (255, 90, 70), (120, 255, 160)])
            _olho(d, x, y, s * aparece, t, k, cor)
        for k in range(11):                             # árvores da frente, baixas
            rnd = random.Random(k * 3 + 1)
            x = W * (k / 10) + (rnd.random() - 0.5) * 60
            _arvore(d, x, H * 0.8 + rnd.random() * 40, 330 + rnd.random() * 160, (4, 9, 20))
        d.rectangle((0, H * 0.8, W, H), fill=(4, 9, 20))
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    if cena.get("votar"):
        _estrelas(d, t, 60)
        icones = ("primeiros", "filtro", "floresta")
        nomes = ("SOMOS OS|PRIMEIROS", "GRANDE|FILTRO", "FLORESTA|ESCURA")
        for k in range(3):
            aparece = _suave((f_ - k * 0.12) / 0.2)
            if aparece <= 0:
                continue
            y = H * (0.2 + k * 0.19)
            pul = 1 + 0.03 * math.sin(t * 4 + k * 2)
            x0, x1 = W * 0.08, W * 0.92
            h = 150 * pul
            off = (1 - aparece) * W
            d.rounded_rectangle((x0 + off, y - h / 2 * 1.1, x1 + off, y + h / 2 * 1.1), radius=30, fill=(14, 30, 70, 235),
                                outline=p["acento"] if (int(t * 1.5) % 3) == k else p["acento2"], width=6)
            d.ellipse((x0 + 30 + off, y - 60, x0 + 150 + off, y + 60), fill=p["acento"])
            _centro_texto(d, x0 + 90 + off, y, str(k + 1), _f(90), p["fundo"])
            l1, l2 = nomes[k].split("|")
            d.text((x0 + 190 + off, y - 70), l1, font=_f(56), fill=p["fig"])
            d.text((x0 + 190 + off, y - 6), l2, font=_f(56), fill=p["acento2"])
            ix = x1 - 110 + off
            if icones[k] == "primeiros":
                _globo(d, ix, y, 50, t * 0.6)
                d = ImageDraw.Draw(img, "RGBA")
            elif icones[k] == "filtro":
                d.rectangle((ix - 70, y - 14, ix + 70, y + 14), fill=(255, 96, 80))
                d.ellipse((ix - 12, y + 30, ix + 12, y + 54), fill=p["acento2"])
            else:
                _olho(d, ix, y, 26, t, k, (255, 214, 60))
        if rot:
            _rotulo_caixa(d, H * 0.13, rot, p)
        return
    # ---- a galáxia
    _estrelas(d, t, 50)
    cx, cy, R = W / 2, H * 0.46, 500
    mostra = _suave(f_ / 0.7) if cena.get("conta") else 1.0
    xs, ys = _galaxia(img, cx, cy, R, t, mostra=mostra, apaga=0.35 if cena.get("onda") else 0.0)
    d = ImageDraw.Draw(img, "RGBA")
    if cena.get("planetas"):                            # alguns pontos com planetas girando
        for k in range(7):
            rnd = random.Random(k * 17)
            i = rnd.randrange(0, 1500)
            if not (0 < xs[i] < W and H * 0.2 < ys[i] < H * 0.7):
                continue
            ap = _suave((f_ - k * 0.08) / 0.2)
            if ap <= 0:
                continue
            rr = 40 * ap
            d.ellipse((xs[i] - rr, ys[i] - rr * 0.6, xs[i] + rr, ys[i] + rr * 0.6), outline=p["acento2"] + (160,), width=3)
            a = t * 2 + k
            px, py = xs[i] + math.cos(a) * rr, ys[i] + math.sin(a) * rr * 0.6
            d.ellipse((px - 8, py - 8, px + 8, py + 8), fill=(90, 200, 120))
            d.ellipse((xs[i] - 6, ys[i] - 6, xs[i] + 6, ys[i] + 6), fill=(255, 236, 170))
    if cena.get("busca"):                               # radar varrendo e nada respondendo
        a = t * 1.6
        d.pieslice((cx - R * 1.05, cy - R * 0.6, cx + R * 1.05, cy + R * 0.6), math.degrees(a) - 40, math.degrees(a),
                   fill=(86, 214, 255, 50))
        d.line((cx, cy, cx + math.cos(a) * R * 1.05, cy + math.sin(a) * R * 0.6), fill=p["acento2"] + (200,), width=5)
        if f_ > 0.35:
            g = _suave((f_ - 0.35) / 0.2)
            fq = _f(int(320 * (0.7 + 0.3 * g)))
            _centro_texto(d, cx, cy - 20, "?", fq, p["acento"])
    if cena.get("onda"):                                # colônias se espalhando a partir de um ponto
        ox, oy = cx + R * 0.55, cy + R * 0.12
        prog = _suave(f_ / 0.85) * 1.25
        for i in range(0, len(xs), 3):
            dd = math.hypot((xs[i] - ox) / R, (ys[i] - oy) / (R * 0.55))
            if dd < prog * 1.6:
                d.ellipse((xs[i] - 4, ys[i] - 4, xs[i] + 4, ys[i] + 4), fill=(120, 255, 150, 220))
        rr = prog * 1.6 * R
        d.ellipse((ox - rr, oy - rr * 0.55, ox + rr, oy + rr * 0.55), outline=(120, 255, 150, 120), width=4)
        d.ellipse((ox - 12, oy - 12, ox + 12, oy + 12), fill=(255, 255, 255))
    if rot:
        _rotulo_caixa(d, H * 0.15, rot, p)


QUADROS.update({"fermi": _fermi})


# ---------------------------------------------------------------- tempestade solar (Carrington, 1859)
AURORA_V, AURORA_R = (90, 255, 160), (255, 96, 186)


def _faisca(d, x, y, t, k, tam=60, cor=(255, 240, 150)):
    """Faísca em zigue-zague que pisca (k muda o desenho)."""
    rnd = random.Random(int(t * 12) * 31 + k)
    if rnd.random() < 0.35:
        return
    a = rnd.random() * 2 * math.pi
    pts = [(x, y)]
    for _ in range(4):
        a += (rnd.random() - 0.5) * 1.6
        x, y = x + math.cos(a) * tam / 4, y + math.sin(a) * tam / 4
        pts.append((x, y))
    d.line(pts, fill=cor + (255,), width=6)
    d.line(pts, fill=(255, 255, 255, 255), width=2)
    d.ellipse((pts[0][0] - 10, pts[0][1] - 10, pts[0][0] + 10, pts[0][1] + 10), fill=cor + (160,))


def _cortina_aurora(d, t, topo, base, forca=1.0):
    """Cortinas de aurora ondulando: verde embaixo e rosa no alto."""
    for faixa in range(3):
        y0 = topo + faixa * 70
        for x in range(0, W, 6):
            onda = math.sin(x * 0.006 + t * 0.9 + faixa * 2.1) * 90 + math.sin(x * 0.017 - t * 1.7 + faixa) * 35
            alto = y0 + onda
            baixo = base - faixa * 40 + math.sin(x * 0.01 + t * 1.3) * 40
            luz = 0.55 + 0.45 * math.sin(x * 0.05 + t * 3 + faixa * 4)
            a = int((22 + 40 * luz) * forca)
            meio = alto + (baixo - alto) * 0.3
            d.line((x, alto, x, meio), fill=AURORA_R + (int(a * 0.7),), width=6)
            d.line((x, meio, x, baixo - (baixo - meio) * 0.35), fill=AURORA_V + (a,), width=6)
            d.line((x, baixo - (baixo - meio) * 0.35, x, baixo), fill=AURORA_V + (a // 2,), width=6)
            if (x // 6 + faixa) % 7 == 0:                    # raios verticais mais fortes
                d.line((x, meio, x, baixo), fill=(170, 255, 200, int(a * 1.4)), width=4)


def _jornal(d, x, y, s, t):
    d.polygon([(x - s, y - s * 0.7), (x + s, y - s * 0.75), (x + s * 1.02, y + s * 0.7), (x - s * 0.98, y + s * 0.72)],
              fill=(236, 236, 224), outline=(60, 60, 60))
    d.rectangle((x - s * 0.85, y - s * 0.6, x + s * 0.85, y - s * 0.38), fill=(40, 40, 40))
    for k in range(6):
        yy = y - s * 0.25 + k * s * 0.15
        d.line((x - s * 0.85, yy, x - s * 0.08, yy), fill=(110, 110, 110), width=5)
        d.line((x + s * 0.08, yy, x + s * 0.85, yy), fill=(110, 110, 110), width=5)
    d.line((x, y - s * 0.72, x, y + s * 0.7), fill=(170, 170, 160), width=3)


def _predios(n=11):
    k = ("predios", n)
    if k not in _cache:
        rnd = random.Random(77)
        lista, x = [], -20
        while x < W + 20:
            w_ = rnd.randint(110, 190)
            h_ = rnd.randint(260, 640)
            lista.append((x, w_, h_, rnd.random()))
            x += w_ + rnd.randint(6, 22)
        _cache[k] = lista
    return _cache[k]


def _solar(img, cena, t, dur, n, p):
    """Tempestade solar. Sem modo: o Sol no alto solta uma nuvem de partículas que desce até a Terra ("de"/"ate" de 0 a 1;
    com "choque" ela bate no escudo magnético, que se espreme, e acendem as auroras nos polos).
    Modos: "telegrafo" (aparelho de telégrafo com a fita de papel; "faiscas", "fogo" (a fita pega fogo), "choque" (o
    operador leva choque), "sem_bateria" (a bateria desligada e o aparelho ainda batendo), "janela" (aurora pela janela));
    "aurora" (céu com cortinas de aurora sobre casas antigas; "jornal": você lendo jornal com a luz do céu);
    "cidade" (prédios à noite; "apaga": as janelas apagam em onda; "apagado"; "transformador": o poste solta faíscas e
    fumaça; "sem_internet": sinal de wi-fi cortado no alto; "aurora": aurora no céu); "gps" (celular com o mapa e o ponto
    azul pulando, o círculo de erro crescendo). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    rot_y = H * 0.14
    if modo == "telegrafo":
        d.rectangle((0, 0, W, H), fill=(26, 20, 18))
        for k in range(0, W, 90):                            # parede de tábuas
            d.line((k, 0, k, H * 0.6), fill=(40, 30, 26), width=4)
        jx0, jy0, jx1, jy1 = W * 0.56, H * 0.2, W * 0.92, H * 0.4      # janela
        d.rectangle((jx0, jy0, jx1, jy1), fill=(8, 12, 30))
        if cena.get("janela", True):
            for x in range(int(jx0), int(jx1), 5):
                onda = math.sin(x * 0.02 + t * 1.2) * 40
                a = int(110 + 60 * math.sin(x * 0.07 + t * 3))
                d.line((x, jy0 + 40 + onda, x, jy1 - 20), fill=AURORA_V + (a,), width=5)
        d.rectangle((jx0, jy0, jx1, jy1), outline=(70, 52, 40), width=14)
        d.line(((jx0 + jx1) / 2, jy0, (jx0 + jx1) / 2, jy1), fill=(70, 52, 40), width=10)
        mesa = H * 0.6
        d.rectangle((0, mesa, W, H), fill=(92, 58, 34))
        d.rectangle((0, mesa, W, mesa + 26), fill=(120, 78, 46))
        # chave de telégrafo
        kx, ky = W * 0.38, mesa - 10
        d.rounded_rectangle((kx - 170, ky - 50, kx + 170, ky), radius=10, fill=(70, 44, 26), outline=(30, 20, 12), width=4)
        bate = (t * 5) % 1 < 0.35 if (cena.get("faiscas") or cena.get("sem_bateria") or cena.get("bate", True)) else False
        ang = -0.16 if not bate else -0.04
        px_, py_ = kx - 120, ky - 70
        ex, ey = px_ + math.cos(ang) * 260, py_ + math.sin(ang) * 260
        d.line((px_, py_, ex, ey), fill=(196, 160, 80), width=18)
        d.ellipse((px_ - 22, py_ - 22, px_ + 22, py_ + 22), fill=(150, 120, 60))
        d.ellipse((ex - 34, ey - 22, ex + 34, ey + 18), fill=(20, 20, 20))
        d.rectangle((kx + 60, ky - 66, kx + 80, ky - 50), fill=(196, 160, 80))
        # fios subindo pela parede
        d.line((kx - 160, ky - 30, W * 0.08, ky - 30, W * 0.08, H * 0.12), fill=(30, 30, 30), width=8)
        d.line((kx + 160, ky - 30, W * 0.5, ky - 30), fill=(30, 30, 30), width=8)
        # registrador com a fita de papel
        rx, ry = W * 0.7, mesa - 10
        d.rounded_rectangle((rx - 110, ry - 150, rx + 110, ry), radius=14, fill=(60, 64, 70), outline=(20, 20, 20), width=4)
        d.ellipse((rx - 60, ry - 250, rx + 60, ry - 130), fill=(230, 226, 210), outline=(120, 110, 90), width=4)
        d.ellipse((rx - 16, ry - 206, rx + 16, ry - 174), fill=(120, 110, 90))
        fy = ry - 70
        d.rectangle((rx + 110, fy - 22, W + 10, fy + 22), fill=(236, 232, 214))
        corre = (t * 120) % 80
        for k in range(12):
            x = rx + 130 + k * 80 - corre
            traco = random.Random(k + int((t * 120) // 80)).random() < 0.5
            d.rectangle((x, fy - 6, x + (42 if traco else 12), fy + 6), fill=(30, 30, 30))
        if cena.get("sem_bateria"):                         # bateria com o fio solto, e o aparelho ainda batendo
            bx, by = W * 0.12, mesa - 82
            d.line((bx - 35, by - 90, bx - 35, by - 150, W * 0.04, by - 150, W * 0.04, H * 0.12), fill=(30, 30, 30), width=8)
            d.rounded_rectangle((bx - 90, by - 70, bx + 90, by + 70), radius=12, fill=(40, 40, 46), outline=(200, 200, 200), width=5)
            d.rectangle((bx - 50, by - 90, bx - 20, by - 70), fill=(200, 200, 200))
            d.rectangle((bx + 20, by - 90, bx + 50, by - 70), fill=(200, 200, 200))
            _centro_texto(d, bx, by, "BATERIA", _f(34), (230, 230, 230))
            d.line((bx + 35, by - 90, bx + 110, by - 190), fill=(30, 30, 30), width=8)      # fio solto
            cx_, cy_ = bx + 150, by - 260
            d.line((cx_ - 45, cy_ - 45, cx_ + 45, cy_ + 45), fill=(232, 44, 56), width=16)
            d.line((cx_ - 45, cy_ + 45, cx_ + 45, cy_ - 45), fill=(232, 44, 56), width=16)
            if bate:
                for k in range(3):
                    _faisca(d, ex, ey + 10, t, k + 40, 50, (150, 220, 255))
        if cena.get("faiscas") or cena.get("choque"):
            for k in range(6):
                _faisca(d, ex + (k - 3) * 10, ey + 20, t, k, 110)
            for k in range(4):
                _faisca(d, W * 0.08, H * 0.2 + k * 140, t, k + 10, 90)
        if cena.get("choque"):                              # o operador leva choque e dá um pulo para trás
            pula = abs(math.sin(t * 20)) * 14
            ox, oc = W * 0.13, mesa + 10
            cor_op = (176, 150, 128)
            d.line((ox + 40, oc - 260 - pula, ex - 20, ey), fill=cor_op, width=26)
            _pessoa(d, ox + math.sin(t * 40) * 8, oc - pula, 420, cor_op, t, acao="tremendo", fundo=(26, 20, 18))
            for k in range(3):
                _faisca(d, (ox + ex) / 2, (oc - 260 + ey) / 2, t, k + 20, 90, (150, 220, 255))
        if cena.get("fogo"):                                # a fita de papel pegando fogo
            for k in range(9):
                fx = rx + 150 + k * 50
                alt = 60 + 50 * abs(math.sin(t * 9 + k * 1.7))
                d.polygon([(fx - 26, fy), (fx + 26, fy), (fx + math.sin(t * 13 + k) * 10, fy - alt)], fill=(255, 140, 30, 230))
                d.polygon([(fx - 12, fy), (fx + 12, fy), (fx, fy - alt * 0.55)], fill=(255, 230, 90, 255))
    elif modo == "aurora":
        horiz = H * 0.6
        _ceu_noite(d, t, horiz)
        _cortina_aurora(d, t, H * 0.2, horiz - 40)
        d.polygon([(0, H), (0, horiz + 40), (W * 0.35, horiz - 20), (W * 0.7, horiz + 20), (W, horiz - 10), (W, H)], fill=(10, 22, 20))
        for k, (x, w_) in enumerate(((W * 0.06, 150), (W * 0.74, 190))):   # casas antigas com telhado
            b = horiz + 30 + k * 10
            d.rectangle((x, b - 150, x + w_, b + 40), fill=(8, 14, 14))
            d.polygon([(x - 20, b - 150), (x + w_ + 20, b - 150), (x + w_ / 2, b - 250)], fill=(8, 14, 14))
            d.rectangle((x + w_ * 0.38, b - 100, x + w_ * 0.62, b - 50), fill=(255, 196, 90, 200))
        if cena.get("jornal"):                              # você lendo jornal só com a luz do céu
            chao = H * 0.73
            for dx_ in (-6, 6):                             # contorno verde da luz da aurora
                _pessoa(d, W * 0.5 + dx_, chao, 446, (90, 200, 150), t, olhos=False)
            _pessoa(d, W * 0.5, chao, 440, (14, 30, 26), t, olhos=False)
            _jornal(d, W * 0.5, chao - 270, 120 + math.sin(t * 2) * 2, t)
            d.ellipse((W * 0.5 - 260, chao - 420, W * 0.5 + 260, chao - 120), fill=AURORA_V + (28,))
    elif modo == "cidade":
        horiz = H * 0.7
        _ceu_noite(d, t, horiz)
        if cena.get("aurora"):
            _cortina_aurora(d, t, H * 0.16, H * 0.42, 0.8)
        frente = -1.0
        if cena.get("apagado"):
            frente = W * 2
        elif cena.get("apaga"):
            frente = -100 + (W + 200) * _suave((t - dur * 0.15) / max(0.1, dur * 0.6))
        pisca = cena.get("transformador") and (t % 0.5) < 0.12
        for (x, w_, h_, s) in _predios():
            topo = horiz - h_
            d.rectangle((x, topo, x + w_, horiz), fill=(14, 20, 40))
            d.rectangle((x, topo, x + w_, topo + 8), fill=(30, 40, 70))
            for jy in range(int(topo + 30), int(horiz - 30), 46):
                for jx in range(int(x + 16), int(x + w_ - 26), 36):
                    r_ = random.Random(jx * 7 + jy)
                    if r_.random() < 0.35:
                        continue
                    acesa = jx > frente and not pisca
                    cor = (255, 206, 96) if acesa else (24, 30, 52)
                    d.rectangle((jx, jy, jx + 20, jy + 26), fill=cor)
        d.rectangle((0, horiz, W, H), fill=(10, 12, 22))
        if cena.get("transformador"):                       # poste com o transformador queimando
            px_, base = W * 0.8, horiz + 90
            d.rectangle((px_ - 14, H * 0.3, px_ + 14, base), fill=(40, 36, 34))
            d.rectangle((px_ - 120, H * 0.33, px_ + 120, H * 0.33 + 14), fill=(40, 36, 34))
            d.line((-10, H * 0.33 + 40, px_ - 110, H * 0.33), fill=(20, 20, 20), width=5)
            tx, ty = px_ - 70, H * 0.4
            d.rounded_rectangle((tx - 50, ty - 80, tx + 50, ty + 80), radius=20, fill=(110, 116, 124), outline=(50, 54, 60), width=5)
            for k in range(3):
                d.line((tx - 40, ty - 50 + k * 50, tx + 40, ty - 50 + k * 50), fill=(70, 74, 80), width=5)
            for k in range(6):                              # fumaça subindo
                fy_ = ty - 100 - ((t * 80 + k * 70) % 420)
                rr = 30 + ((t * 80 + k * 70) % 420) * 0.15
                d.ellipse((tx - rr + math.sin(t + k) * 20, fy_ - rr, tx + rr + math.sin(t + k) * 20, fy_ + rr), fill=(90, 90, 96, 90))
            for k in range(5):
                _faisca(d, tx + (k - 2) * 20, ty - 80, t, k, 120)
            if pisca:
                d.rectangle((0, 0, W, H), fill=(200, 230, 255, 40))
        if cena.get("sem_internet"):                        # wi-fi cortado
            cx_, cy_ = W / 2, H * 0.3
            cor = (230, 236, 248, 255)
            for k in range(3):
                rr = 60 + k * 55
                d.arc((cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), 225, 315, fill=cor, width=22)
            d.ellipse((cx_ - 20, cy_ - 20, cx_ + 20, cy_ + 20), fill=cor)
            if (t % 1.0) < 0.75 or t > dur * 0.5:
                d.line((cx_ - 140, cy_ - 220, cx_ + 140, cy_ + 40), fill=(232, 44, 56, 255), width=24)
    elif modo == "gps":
        _estrelas(d, t, 60)
        cx_, cy_, w_, h_ = W / 2, H * 0.44, 600, 1000
        x0, y0 = cx_ - w_ / 2, cy_ - h_ / 2
        d.rounded_rectangle((x0, y0, x0 + w_, y0 + h_), radius=70, fill=(20, 22, 30), outline=(200, 206, 220), width=10)
        sx0, sy0, sx1, sy1 = x0 + 30, y0 + 90, x0 + w_ - 30, y0 + h_ - 60
        d.rectangle((sx0, sy0, sx1, sy1), fill=(222, 230, 222))
        for k in range(8):                                  # quarteirões
            for j in range(10):
                bx = sx0 + 20 + k * 70
                by = sy0 + 20 + j * 82
                if bx + 50 < sx1 and by + 62 < sy1:
                    d.rounded_rectangle((bx, by, bx + 50, by + 62), radius=6, fill=(196, 206, 196))
        d.line((sx0, sy0 + 430, sx1, sy0 + 430), fill=(255, 210, 110), width=26)
        d.line((sx0 + 300, sy0, sx0 + 300, sy1), fill=(255, 255, 255), width=22)
        d.rectangle((sx0, sy0, sx1, sy0 + 60), fill=(40, 46, 60))
        _centro_texto(d, cx_, sy0 + 30, "GPS", _f(38), (255, 255, 255))
        erro = _suave(t / max(0.1, dur * 0.7)) if cena.get("erro", True) else 0.0
        rnd = random.Random(int(t * 3))
        jx = (rnd.random() - 0.5) * 300 * erro
        jy = (rnd.random() - 0.5) * 360 * erro
        mx, my = sx0 + 300 + jx, sy0 + 430 + jy
        rr = 40 + 200 * erro
        d.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(66, 133, 244, 60), outline=(66, 133, 244, 160), width=4)
        d.ellipse((mx - 26, my - 26, mx + 26, my + 26), fill=(255, 255, 255))
        d.ellipse((mx - 19, my - 19, mx + 19, my + 19), fill=(66, 133, 244))
        d.ellipse((sx0 + 300 - 12, sy0 + 430 - 12, sx0 + 300 + 12, sy0 + 430 + 12), outline=(232, 44, 56), width=6)
    else:                                                   # o Sol soltando a nuvem até a Terra
        _estrelas(d, t)
        sx, sy, rs = W / 2, -80, 400
        for k in range(7, 0, -1):
            rr = rs * (1 + k * 0.08)
            d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(255, 170, 40, 26))
        d.ellipse((sx - rs, sy - rs, sx + rs, sy + rs), fill=(255, 186, 46))
        for k in range(26):                                 # manchas e granulação
            rnd = random.Random(k)
            a = rnd.random() * math.pi
            l = rnd.random() * rs * 0.9
            x, y = sx + math.cos(a) * l, sy + math.sin(a) * l
            rr = 10 + rnd.random() * 26
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 220, 110, int(80 + 60 * math.sin(t * 2 + k))))
        for k in range(3):                                  # laços de plasma na borda
            a = math.pi * (0.25 + k * 0.25) + math.sin(t + k) * 0.05
            bx, by = sx + math.cos(a) * rs, sy + math.sin(a) * rs
            rr = 60 + 20 * math.sin(t * 2 + k)
            d.arc((bx - rr, by - rr, bx + rr, by + rr), 0, 360, fill=(255, 120, 40, 200), width=10)
        ex, ey, re = W / 2, H * 0.6, 120
        prog = cena.get("de", 0.0) + (cena.get("ate", 1.0) - cena.get("de", 0.0)) * _suave(t / max(0.1, dur * 0.85))
        choque = cena.get("choque") or prog >= 0.99
        espreme = 0.4 if choque else 0.0
        for L in (1.7, 2.4, 3.2):                            # escudo magnético (linhas de campo)
            for lado in (-1, 1):
                pts = []
                for i in range(41):
                    lat = -math.pi / 2 + math.pi * i / 40
                    r_ = L * re * math.cos(lat) ** 2
                    x, y = ex + lado * r_ * math.cos(lat), ey - r_ * math.sin(lat)
                    if y < ey:
                        y = ey - (ey - y) * (1 - espreme * (0.6 + 0.4 * math.sin(t * 8)) * 0.6)
                    pts.append((x, y))
                al = 170 if not choque else int(170 + 80 * abs(math.sin(t * 6)))
                d.line(pts, fill=(86, 214, 255, al), width=4)
        if choque:                                          # auroras nos polos
            for s in (-1, 1):
                d.ellipse((ex - 70, ey + s * re * 0.92 - 18, ex + 70, ey + s * re * 0.92 + 18), outline=AURORA_V + (230,), width=10)
        _globo(d, ex, ey, re, t)
        cy0, cy1 = sy + rs, ey - re * 2.0
        cy = cy0 + (cy1 - cy0) * min(1.0, prog)
        larg = 120 + 380 * min(1.0, prog)
        for k in range(260):                                # a nuvem de partículas
            rnd = random.Random(k * 13)
            ang = (rnd.random() - 0.5) * 1.4
            dist = rnd.random()
            x = W / 2 + math.sin(ang) * larg * dist + math.sin(t * 3 + k) * 6
            y = cy - (1 - dist) * 140 + math.cos(ang) * 60 * dist + rnd.random() * 30
            rr = 3 + rnd.random() * 6
            cor = (255, 150 + int(rnd.random() * 90), 60)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=cor + (int(150 + 100 * rnd.random()),))
        if choque:
            d.ellipse((ex - 380, cy - 100, ex + 380, cy + 160), fill=(255, 180, 70, int(40 + 30 * math.sin(t * 9))))
    if cena.get("rotulo"):
        _rotulo_caixa(d, rot_y if modo else H * 0.25, str(cena["rotulo"]).upper(), p)


QUADROS.update({"solar": _solar})


# ---------------------------------------------------------------- gelo da Antártida
def _antartida_pts(R, t=0.0, encolhe=0.0):
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r_ = 1.0 + 0.10 * math.sin(3 * a + 0.6) + 0.06 * math.sin(7 * a + 1.1) + 0.04 * math.sin(13 * a)
        if 3.4 < a < 4.4:                                  # a península apontando para a América do Sul
            r_ += 0.38 * math.exp(-((a - 3.85) / 0.09) ** 2)
        r_ *= 1 - encolhe * (0.45 + 0.15 * math.sin(5 * a + t))
        pts.append((r_ * R, a))
    return pts


def _gelo(img, cena, t, dur, n, p):
    """Gelo da Antártida. Sem modo: o litoral visto de lado ("de"/"ate" em metros: o mar subindo; prédio de 20 andares
    com você no teto; "medidor": false esconde a régua). Modos: "mapa" (a Antártida vista de cima girando devagar;
    "derrete": o gelo encolhe; "solta": um bloco se solta da borda e vai embora) e "corte" (o gelo em corte sobre a rocha;
    "medida": a seta da espessura; "abaixo": a rocha abaixo do nível do mar em destaque; "lagos": lagos escondidos sob o
    gelo). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    if modo == "mapa":
        _estrelas(d, t, 60)
        cx, cy, R = W / 2, H * 0.46, 330
        d.ellipse((cx - 470, cy - 470, cx + 470, cy + 470), fill=(18, 60, 120))
        for k in range(5):
            rr = 470 - k * 4
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(86, 214, 255, 40), width=3)
        enc = _suave(t / max(0.1, dur * 0.8)) * 0.5 if cena.get("derrete") else 0.0
        giro = t * 0.05
        pts = [(cx + r_ * math.cos(a + giro), cy + r_ * math.sin(a + giro)) for r_, a in _antartida_pts(R, t, enc)]
        if enc > 0:                                         # a água do degelo em volta
            borda = [(cx + r_ * 1.05 * math.cos(a + giro), cy + r_ * 1.05 * math.sin(a + giro)) for r_, a in _antartida_pts(R)]
            d.polygon(borda, fill=(60, 140, 200, 120))
        d.polygon(pts, fill=(236, 244, 252), outline=(160, 200, 235))
        for k in range(18):                                 # textura do gelo
            rnd = random.Random(k)
            a, l = rnd.random() * 2 * math.pi, rnd.random() * R * 0.7 * (1 - enc)
            x, y = cx + math.cos(a + giro) * l, cy + math.sin(a + giro) * l
            d.arc((x - 60, y - 30, x + 60, y + 30), 200, 340, fill=(190, 214, 236), width=4)
        if cena.get("solta"):                               # um bloco se soltando
            a = 0.4 + giro
            sai = _suave(t / max(0.1, dur * 0.9))
            bx = cx + math.cos(a) * (R * 1.0 + 30 + sai * 220)
            by = cy + math.sin(a) * (R * 1.0 + 30 + sai * 220)
            d.polygon([(bx - 60, by - 30), (bx + 50, by - 44), (bx + 70, by + 26), (bx - 40, by + 40)], fill=(236, 244, 252), outline=(160, 200, 235))
            for k in range(3):
                rr = 80 + k * 30 + (t * 40) % 30
                d.arc((bx - rr, by - rr * 0.5, bx + rr, by + rr * 0.5), 20, 160, fill=(200, 230, 255, 120), width=3)
        _centro_texto(d, cx, cy + 520, "POLO SUL", _f(40), (180, 200, 230))
    elif modo == "corte":
        _estrelas(d, t, 50)
        mar = H * 0.5
        d.rectangle((0, mar, W, H), fill=(14, 50, 104))
        for k in range(4):
            y = mar + 6 + k * 3
            d.line([(x, y + math.sin(x * 0.02 + t * 2 + k) * 4) for x in range(0, W + 20, 20)], fill=(120, 190, 240, 120), width=2)
        def rocha(x):                                       # a rocha: afundada à esquerda (abaixo do mar), alta à direita
            return mar + 180 - 300 * _suave((x - W * 0.25) / (W * 0.5)) + 30 * math.sin(x * 0.03)
        def gelo_topo(x):
            u = (x - W * 0.14) / (W * 0.84)
            return mar - 420 * max(0.0, math.sin(math.pi * min(1, max(0, u)))) ** 0.35 + 6
        base = [(x, rocha(x)) for x in range(0, W + 1, 12)]
        d.polygon(base + [(W, H), (0, H)], fill=(86, 66, 56))
        agua = [(x, mar) for x in range(0, int(W * 0.15), 12)]
        d.polygon(agua + [(x, max(mar, rocha(x))) for x, _ in reversed(agua)], fill=(14, 50, 104))
        topo = [(x, min(gelo_topo(x), rocha(x))) for x in range(int(W * 0.14), int(W * 0.98) + 1, 12)]
        d.polygon(topo + [(x, rocha(x)) for x, _ in reversed(topo)], fill=(228, 240, 252))
        for k in range(1, 7):                                # camadas no gelo
            ys = [(x, y + (rocha(x) - y) * k / 7) for x, y in topo]
            d.line(ys, fill=(190, 214, 236), width=2)
        for x in range(0, W, 40):                           # nível do mar tracejado por cima de tudo
            d.line((x, mar, x + 20, mar), fill=(86, 214, 255, 220), width=5)
        d.text((24, mar + 12), "NÍVEL DO MAR", font=_f(34), fill=(86, 214, 255))
        if cena.get("abaixo"):
            pisca = 150 + int(100 * math.sin(t * 5))
            pts = [(x, rocha(x)) for x in range(int(W * 0.14), int(W * 0.6), 12) if rocha(x) > mar]
            if len(pts) > 2:
                d.line(pts, fill=(232, 44, 56, pisca), width=14)
        if cena.get("lagos"):
            for k, u in enumerate((0.3, 0.48, 0.62, 0.78)):
                x = W * u
                y = rocha(x) - 18
                br = 140 + int(100 * abs(math.sin(t * 2 + k)))
                d.ellipse((x - 70, y - 16, x + 70, y + 16), fill=(40, 120, 220, 255), outline=(br, 220, 255), width=4)
        if cena.get("medida"):
            x = W * 0.62
            y0, y1 = gelo_topo(x), rocha(x)
            cresce = _suave(t / max(0.1, dur * 0.6))
            ym = y1 - (y1 - y0) * cresce
            d.line((x, y1, x, ym), fill=p["acento"], width=10)
            d.polygon([(x - 26, ym + 10), (x + 26, ym + 10), (x, ym - 26)], fill=p["acento"])
            d.polygon([(x - 26, y1 - 10), (x + 26, y1 - 10), (x, y1 + 26)], fill=p["acento"])
    else:                                                   # o litoral visto de lado, com o mar subindo
        ceu = Image.new("RGB", (W, H))
        _ceu_noite(ImageDraw.Draw(ceu), t, H)
        img.paste(ceu.crop((0, 0, W, H)), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        chao, px_m = H * 0.72, 13.0                         # 1 metro = 13 px (prédio de 20 andares = 60 m)
        d.polygon([(0, chao + 60), (W * 0.3, chao + 30), (W * 0.42, chao), (W, chao), (W, H), (0, H)], fill=(196, 170, 120))
        d.rectangle((W * 0.42, chao, W, H), fill=(60, 62, 70))
        rnd = random.Random(5)
        x = W * 0.36
        while x < W:                                        # prédios do litoral
            w_ = rnd.randint(80, 140)
            andares = rnd.choice((3, 5, 8, 12))
            alt = andares * 3 * px_m
            d.rectangle((x, chao - alt, x + w_, chao), fill=(40, 50, 80))
            for a in range(andares):
                yy = chao - (a + 1) * 3 * px_m
                for jx in range(int(x + 12), int(x + w_ - 20), 30):
                    d.rectangle((jx, yy + 10, jx + 16, yy + 28), fill=(255, 206, 96) if (a * 7 + jx) % 5 else (60, 70, 100))
            x += w_ + 14
        bx0, bx1 = W * 0.6, W * 0.78                        # o prédio de 20 andares, na frente
        topo = chao - 60 * px_m
        d.rectangle((bx0, topo, bx1, chao), fill=(70, 86, 130), outline=(20, 26, 44), width=4)
        for a in range(20):
            yy = chao - (a + 1) * 3 * px_m
            d.line((bx0, yy, bx1, yy), fill=(40, 50, 80), width=2)
            for jx in range(int(bx0 + 14), int(bx1 - 20), 32):
                d.rectangle((jx, yy + 8, jx + 18, yy + 30), fill=(255, 220, 130))
        _pessoa(d, (bx0 + bx1) / 2, topo, 70, p["fig"], t, olhos=True, fundo=p["fundo"])
        de, ate = cena.get("de", 0.0), cena.get("ate", 0.0)
        nivel = de + (ate - de) * _suave(t / max(0.1, dur * 0.85))
        yagua = chao + 40 - nivel * px_m
        onda = [(x, yagua + math.sin(x * 0.015 + t * 2.5) * 10) for x in range(0, W + 20, 20)]
        d.polygon(onda + [(W, H), (0, H)], fill=(30, 110, 200, 175))
        d.line(onda, fill=(170, 220, 255, 230), width=6)
        if cena.get("medidor", True) and ate > 0:          # régua dos metros
            rx = W * 0.9
            d.line((rx, chao + 40, rx, topo), fill=(230, 236, 248), width=6)
            for m in range(0, 61, 10):
                yy = chao + 40 - m * px_m
                d.line((rx - 20, yy, rx + 20, yy), fill=(230, 236, 248), width=5)
            _centro_texto(d, rx - 10, min(yagua, chao) - 60, f"+{int(round(nivel))} m", _f(54), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"gelo": _gelo})


# ---------------------------------------------------------------- megatsunami da baía de Lituya
_LIT_ESC = 1.3                                              # px por metro (524 m = ~680 px)


def _arvore(d, x, chao, alt, cor=(28, 92, 60), caida=0.0):
    """Pinheiro simples; "caida" de 0 a 1 tomba a árvore para a direita."""
    if caida <= 0:
        d.rectangle((x - alt * 0.05, chao - alt * 0.25, x + alt * 0.05, chao), fill=(70, 46, 30))
        for k in range(3):
            y0 = chao - alt * (0.2 + k * 0.27)
            w_ = alt * (0.32 - k * 0.08)
            d.polygon([(x - w_, y0), (x + w_, y0), (x, y0 - alt * 0.42)], fill=cor)
        return
    a = caida * math.pi / 2
    ux, uy = math.sin(a), -math.cos(a)                     # direção do tronco
    d.line((x, chao, x + ux * alt, chao + uy * alt), fill=(90, 60, 38), width=max(3, int(alt * 0.08)))
    for k in range(3):
        f_ = 0.35 + k * 0.22
        bx, by = x + ux * alt * f_, chao + uy * alt * f_
        w_ = alt * (0.24 - k * 0.06)
        d.polygon([(bx - uy * w_, by + ux * w_), (bx + uy * w_, by - ux * w_), (bx + ux * alt * 0.3, by + uy * alt * 0.3)], fill=cor)


def _lituya_lado(img, cena, t, dur, p):
    """A baía vista de lado: a montanha da esquerda (de onde cai a rocha), a água e a encosta da direita com a floresta."""
    d = ImageDraw.Draw(img, "RGBA")
    rnd_t = random.Random(int(t * 24))
    sx = sy = 0
    if cena.get("treme"):
        sx, sy = (rnd_t.random() - 0.5) * 26, (rnd_t.random() - 0.5) * 18
    mar = H * 0.66
    _ceu_noite(d, t, mar)
    for k in range(4):                                     # montanhas com neve no fundo
        x0 = -100 + k * 330
        pico = H * (0.2 + 0.05 * (k % 2))
        d.polygon([(x0 + sx, mar), (x0 + 220 + sx, pico + sy), (x0 + 480 + sx, mar)], fill=(44, 56, 90))
        d.polygon([(x0 + 160 + sx, pico + 90 + sy), (x0 + 220 + sx, pico + sy), (x0 + 290 + sx, pico + 90 + sy)], fill=(210, 222, 240))

    def encosta(x):                                        # encosta da direita: sobe da água até ~600 m
        u = (x - W * 0.52) / (W * 0.48)
        return mar - 920 * _suave(u) ** 0.8

    pts = [(x, encosta(x)) for x in range(int(W * 0.5), W + 1, 10)]
    d.polygon([(W * 0.5 + sx, mar + sy)] + [(x + sx, y + sy) for x, y in pts] + [(W + sx, H), (W * 0.5 + sx, H)], fill=(52, 46, 40))
    sobe = 0.0
    de, ate = float(cena.get("de", 0)), float(cena.get("ate", 0))
    if cena.get("sobe"):
        sobe = de + (ate - de) * _suave(t / max(0.1, dur * 0.8))
    marca = float(cena.get("marca", 0))
    limite = max(sobe, marca)
    if limite > 0:                                         # a encosta raspada até onde a água chegou
        yl = mar - limite * _LIT_ESC
        raspa = [(x + sx, y + sy) for x, y in pts if y >= yl]
        if len(raspa) > 1:                                 # faixa de terra pelada ao longo da encosta
            d.line(raspa, fill=(150, 120, 84), width=34, joint="curve")
    for k, (x, y) in enumerate(pts[::3]):                  # floresta na encosta
        if x > W - 10:
            continue
        alt = 46 + (k % 3) * 10
        alt_m = (mar - y) / _LIT_ESC
        if limite > 0 and alt_m < limite:
            if sobe > 0 and alt_m > sobe - 60:              # árvores tombando onde a água está chegando
                _arvore(d, x + sx, y + sy, alt, caida=_suave((sobe - alt_m) / 60))
            continue
        _arvore(d, x + sx, y + sy, alt)
    if marca > 0 and not sobe:
        yl = mar - marca * _LIT_ESC
        for x in range(int(W * 0.5), W, 34):
            d.line((x, yl, x + 18, yl), fill=p["acento"] + (230,), width=5)
    # montanha da esquerda (de onde cai a rocha)
    mont = [(0, H * 0.16), (W * 0.12, H * 0.14), (W * 0.3, H * 0.38), (W * 0.4, mar)]
    d.polygon([(0, mar + sy)] + [(x + sx, y + sy) for x, y in mont] + [(0, H)], fill=(60, 54, 48))
    d.polygon([(sx, H * 0.16 + sy), (W * 0.12 + sx, H * 0.14 + sy), (W * 0.17 + sx, H * 0.2 + sy), (sx, H * 0.22 + sy)], fill=(214, 224, 240))
    queda = 0.0
    if cena.get("queda"):
        queda = _suave(t / max(0.1, dur * 0.7))
        bx = W * 0.14 + queda * W * 0.2                    # o bloco de rocha escorregando
        by = H * 0.24 + queda * (mar - H * 0.24 - 40)
        ang = queda * 0.6
        bloco = [(-110, -60), (100, -80), (130, 50), (-90, 70)]
        bloco = [(bx + x * math.cos(ang) - y * math.sin(ang), by + x * math.sin(ang) + y * math.cos(ang)) for x, y in bloco]
        d.polygon(bloco, fill=(110, 96, 84), outline=(30, 26, 22))
        for k in range(14):                                # poeira atrás
            rnd = random.Random(k)
            f_ = rnd.random() * queda
            x = W * 0.14 + f_ * W * 0.2 + (rnd.random() - 0.5) * 120
            y = H * 0.24 + f_ * (mar - H * 0.24) + (rnd.random() - 0.5) * 90
            rr = 30 + rnd.random() * 40
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(150, 140, 130, 90))
    # a água
    agua_y = mar
    onda = []
    for x in range(0, W + 20, 20):
        y = agua_y + math.sin(x * 0.02 + t * 2) * 6
        if queda > 0.9:                                    # o espirro quando a rocha bate
            f_ = (queda - 0.9) / 0.1
            y -= 260 * f_ * math.exp(-((x - W * 0.36) / 130) ** 2)
        onda.append((x, y))
    if sobe > 0:                                           # a parede d'água subindo pela encosta
        crista = mar - sobe * _LIT_ESC
        xs = [x for x, y in pts if y >= crista]
        xc = xs[-1] if xs else W * 0.52
        topo_ag = [(x, max(encosta(x), crista) - 110 * _suave((x - W * 0.5) / 120) - 30) for x in range(int(W * 0.5), int(xc) + 1, 10)]
        lingua = [(W * 0.36, mar)] + topo_ag + [(xc + 30, crista - 20)]
        d.polygon(lingua + [(x, encosta(x)) for x in range(int(xc), int(W * 0.5) - 1, -10)] + [(W * 0.5, mar + 10)], fill=(40, 120, 200, 230))
        d.line(topo_ag + [(xc + 30, crista - 20)], fill=(220, 240, 255), width=8)
        for k in range(10):                                # espuma na frente
            rnd = random.Random(k + int(t * 10))
            fx = xc - rnd.random() * 120
            fy = max(encosta(fx), crista) - 10 + (rnd.random() - 0.5) * 30
            rr = 10 + rnd.random() * 16
            d.ellipse((fx - rr, fy - rr, fx + rr, fy + rr), fill=(235, 245, 255, 220))
        if cena.get("medidor", True):
            rx = W * 0.07                                  # régua do lado de lá
            _rotulo_num = f"{int(round(sobe))} m"
            fx_ = max(W * 0.3, xc - 260)
            d.rounded_rectangle((fx_ - 120, crista - 70, fx_ + 120, crista + 10), radius=20, fill=(8, 18, 46, 210))
            _centro_texto(d, fx_, crista - 30, _rotulo_num, _f(62), p["acento"])
    d.polygon(onda + [(W, H), (0, H)], fill=(24, 84, 160, 235))
    d.line(onda, fill=(150, 210, 255), width=5)
    if cena.get("predio"):                                 # arranha-céu de referência (sem nome de marca na tela)
        alt = 443 * _LIT_ESC
        x = W * 0.42
        base = mar + 4
        d.rectangle((x - 50, base - alt * 0.6, x + 50, base), fill=(150, 160, 190))
        d.rectangle((x - 36, base - alt * 0.8, x + 36, base - alt * 0.6), fill=(150, 160, 190))
        d.rectangle((x - 22, base - alt * 0.92, x + 22, base - alt * 0.8), fill=(150, 160, 190))
        d.line((x, base - alt * 0.92, x, base - alt), fill=(150, 160, 190), width=8)
        for yy in range(int(base - alt * 0.6), int(base), 24):
            for jx in (-30, -10, 10, 30):
                d.rectangle((x + jx - 5, yy + 6, x + jx + 5, yy + 14), fill=(255, 214, 120))
        linha = mar - 524 * _LIT_ESC
        for xx in range(int(W * 0.3), W, 34):
            d.line((xx, linha, xx + 18, linha), fill=p["acento"] + (240,), width=5)
    if cena.get("barcos"):
        for k, x in enumerate((W * 0.18, W * 0.3, W * 0.43)):
            _barco(d, x, mar + math.sin(t * 2 + k) * 6, 70, t + k)


def _barco(d, x, y, tam, t, gente=2, cor=(232, 74, 50)):
    """Barco de pesca de lado, com cabine e gente dentro."""
    d.polygon([(x - tam, y - tam * 0.25), (x + tam * 1.1, y - tam * 0.25), (x + tam * 0.8, y + tam * 0.22), (x - tam * 0.8, y + tam * 0.22)], fill=cor, outline=(30, 12, 10))
    d.rectangle((x - tam * 0.35, y - tam * 0.75, x + tam * 0.3, y - tam * 0.25), fill=(236, 236, 240), outline=(30, 12, 10))
    d.rectangle((x - tam * 0.22, y - tam * 0.62, x + tam * 0.15, y - tam * 0.42), fill=(120, 200, 255))
    d.line((x + tam * 0.6, y - tam * 0.25, x + tam * 0.6, y - tam * 1.3), fill=(236, 236, 240), width=max(3, int(tam * 0.06)))
    for k in range(gente):
        px = x + tam * (0.5 + k * 0.28) - tam * 0.1
        _pessoa(d, px, y - tam * 0.25, tam * 0.5, (245, 247, 252), t + k, "tremendo", fundo=(8, 18, 46))


def _tsunami(img, cena, t, dur, n, p):
    """Megatsunami da baía de Lituya (Alasca). Sem modo: a baía vista de lado ("treme": terremoto; "queda": a rocha
    despencando na água; "sobe" + "de"/"ate" em metros: a água subindo a encosta e derrubando a floresta, com o número;
    "marca": metros até onde a encosta ficou raspada; "predio": arranha-céu de 443 m ao lado da linha dos 524 m;
    "barcos": três barcos de pesca; "medidor": false esconde o número). Modos: "mapa" (a baía em T vista de cima;
    "onda": a onda saindo do fundo até a boca; "barcos") e "barco" (close do barco na onda; "por_cima": levantado por
    cima das árvores; "surfa": subindo a onda). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(40, 70, 52))
        for k in range(60):                                # textura da floresta
            rnd = random.Random(k)
            x, y = rnd.random() * W, rnd.random() * H
            d.ellipse((x - 40, y - 26, x + 40, y + 26), fill=(30, 58, 42))
        d.rectangle((0, H * 0.76, W, H), fill=(18, 60, 120))  # o mar aberto embaixo
        cx = W * 0.5
        canal = [(cx - 120, H * 0.76), (cx - 150, H * 0.5), (cx - 170, H * 0.32), (cx + 170, H * 0.32), (cx + 150, H * 0.5), (cx + 120, H * 0.76)]
        d.polygon(canal, fill=(30, 100, 180))
        d.rectangle((cx - 60, H * 0.74, cx + 60, H * 0.78), fill=(30, 100, 180))
        braco = [(cx - 420, H * 0.22), (cx + 420, H * 0.22), (cx + 420, H * 0.32), (cx - 420, H * 0.32)]   # o T no fundo
        d.polygon(braco, fill=(30, 100, 180))
        d.polygon([(cx - 420, H * 0.22), (cx - 470, H * 0.2), (cx - 470, H * 0.34), (cx - 420, H * 0.32)], fill=(200, 220, 240))   # geleiras
        d.polygon([(cx + 420, H * 0.22), (cx + 470, H * 0.2), (cx + 470, H * 0.34), (cx + 420, H * 0.32)], fill=(200, 220, 240))
        qx, qy = cx - 400, H * 0.2
        pisca = 140 + int(110 * abs(math.sin(t * 5)))
        d.ellipse((qx - 40, qy - 40, qx + 40, qy + 40), fill=(232, 44, 56, pisca))
        if cena.get("onda"):
            f_ = _suave(t / max(0.1, dur * 0.9))
            for k in range(3):
                g = max(0.0, f_ - k * 0.12)
                if g <= 0:
                    continue
                y = H * 0.27 + g * (H * 0.47)
                larg = 170 - 50 * g
                d.line((cx - larg, y, cx + larg, y), fill=(235, 245, 255, 230 - k * 60), width=14 - k * 3)
        if cena.get("barcos"):
            for k, (bx, by) in enumerate(((cx - 60, H * 0.62), (cx + 70, H * 0.55), (cx - 20, H * 0.45))):
                d.polygon([(bx - 26, by - 10), (bx + 30, by - 10), (bx + 20, by + 10), (bx - 20, by + 10)], fill=(232, 74, 50), outline=(255, 255, 255))
        _centro_texto(d, W / 2, H * 0.12, "ALASCA", _f(56), (230, 236, 248))
        _centro_texto(d, W / 2, H * 0.89, "OCEANO", _f(40), (150, 200, 240))
    elif modo == "barco":
        _ceu_noite(d, t, H * 0.7)
        d.rectangle((0, H * 0.86, W, H), fill=(52, 46, 40))
        f_ = _suave(t / max(0.1, dur * 0.9))
        if cena.get("por_cima"):
            for k in range(7):                             # floresta embaixo, vista através da água
                _arvore(d, 40 + k * 170, H * 0.88, 300 + (k % 2) * 40, cor=(20, 80, 52))
            nivel = H * 0.62 - f_ * H * 0.08
        else:
            nivel = H * 0.6
        crista = [(x, nivel + math.sin(x * 0.012 - t * 3) * 40 - 120 * math.exp(-((x - W * 0.5) / 260) ** 2)) for x in range(0, W + 20, 20)]
        d.polygon(crista + [(W, H), (0, H)], fill=(30, 110, 200, 150 if cena.get("por_cima") else 225))
        d.line(crista, fill=(230, 245, 255), width=10)
        bx = W * 0.5 + (math.sin(t * 1.5) * 40 if cena.get("surfa") else 0)
        by = nivel - 120 * math.exp(-((bx - W * 0.5) / 260) ** 2) - 20
        ang = math.sin(t * 2.4) * 0.12
        bimg = Image.new("RGBA", (520, 420), (0, 0, 0, 0))
        _barco(ImageDraw.Draw(bimg), 260, 300, 160, t)
        bimg = bimg.rotate(math.degrees(ang), resample=Image.BICUBIC)
        img.paste(bimg, (int(bx - 260), int(by - 300)), bimg)
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(16):                                # respingos
            rnd = random.Random(k + int(t * 8))
            x = bx + (rnd.random() - 0.5) * 500
            y = by + 40 - rnd.random() * 120
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(235, 245, 255, 200))
    else:
        _lituya_lado(img, cena, t, dur, p)
        d = ImageDraw.Draw(img, "RGBA")
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.1, str(cena["rotulo"]).upper(), p)


QUADROS.update({"tsunami": _tsunami})


# ---------------------------------------------------------------- inversão do campo magnético
def _linhas_campo(d, cx, cy, R, t, inv=0.0, bagunca=0.0, forca=1.0, cor=(86, 214, 255)):
    """Linhas do campo da Terra (dipolo). "inv" de 0 a 1 vira o campo; no meio ele some e embaralha."""
    amp = abs(math.cos(inv * math.pi)) * forca
    for k, L in enumerate((1.6, 2.1, 2.7, 3.4)):
        for lado in (-1, 1):
            pts = []
            for i in range(0, 61):
                th = 0.12 + (math.pi - 0.24) * i / 60          # do polo norte ao polo sul, por fora
                r = R * L * math.sin(th) ** 2
                if r < R * 1.02:
                    continue
                x = cx + lado * r * math.sin(th)
                y = cy - r * math.cos(th)
                if bagunca > 0:
                    x += math.sin(th * 7 + t * 3 + k) * bagunca * R * 0.35
                    y += math.cos(th * 5 + t * 2.5 + k * 2) * bagunca * R * 0.35
                pts.append((x, y))
            if len(pts) > 1:
                al = int(220 * max(0.15, amp) * (1 - k * 0.15))
                d.line(pts, fill=cor + (al,), width=6 - k)
                if amp > 0.3 and len(pts) > 20:            # setinha mostrando o sentido
                    i0 = len(pts) // 2 + int((t * 8) % 6)
                    a_, b_ = pts[min(i0, len(pts) - 2)], pts[min(i0 + 1, len(pts) - 1)]
                    sent = 1 if inv < 0.5 else -1
                    ang = math.atan2((b_[1] - a_[1]) * sent, (b_[0] - a_[0]) * sent)
                    x, y = a_
                    d.polygon([(x + math.cos(ang) * 16, y + math.sin(ang) * 16), (x + math.cos(ang + 2.5) * 12, y + math.sin(ang + 2.5) * 12),
                               (x + math.cos(ang - 2.5) * 12, y + math.sin(ang - 2.5) * 12)], fill=cor + (al,))


def _bussola(d, cx, cy, r, ang, p):
    d.ellipse((cx - r - 24, cy - r - 24, cx + r + 24, cy + r + 24), fill=(170, 120, 50), outline=(60, 40, 10), width=8)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(240, 236, 222), outline=(90, 70, 30), width=6)
    for k in range(36):
        a = k * math.pi / 18
        l_ = 0.12 if k % 9 == 0 else 0.06
        d.line((cx + math.sin(a) * r * 0.93, cy - math.cos(a) * r * 0.93, cx + math.sin(a) * r * (0.93 - l_), cy - math.cos(a) * r * (0.93 - l_)), fill=(60, 50, 40), width=4)
    for txt, a in (("N", 0), ("L", 90), ("S", 180), ("O", 270)):
        ra = math.radians(a)
        _centro_texto(d, cx + math.sin(ra) * r * 0.7, cy - math.cos(ra) * r * 0.7, txt, _f(int(r * 0.2)), (200, 40, 40) if txt == "N" else (40, 40, 50))
    ux, uy = math.sin(ang), -math.cos(ang)
    px, py = -uy, ux
    w_ = r * 0.09
    d.polygon([(cx + ux * r * 0.78, cy + uy * r * 0.78), (cx + px * w_, cy + py * w_), (cx - px * w_, cy - py * w_)], fill=(220, 40, 40))
    d.polygon([(cx - ux * r * 0.78, cy - uy * r * 0.78), (cx + px * w_, cy + py * w_), (cx - px * w_, cy - py * w_)], fill=(230, 232, 240), outline=(120, 120, 130))
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(60, 50, 40))


def _tartaruga(d, x, y, s, ang, cor=(70, 170, 110)):
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    for sx_, sy_ in ((0.5, 1), (0.5, -1), (-0.5, 1), (-0.5, -1)):   # nadadeiras
        fx, fy = x + ux * s * sx_ + px * s * 0.7 * sy_, y + uy * s * sx_ + py * s * 0.7 * sy_
        d.ellipse((fx - s * 0.35, fy - s * 0.2, fx + s * 0.35, fy + s * 0.2), fill=cor)
    hx, hy = x + ux * s * 1.15, y + uy * s * 1.15
    d.ellipse((hx - s * 0.3, hy - s * 0.3, hx + s * 0.3, hy + s * 0.3), fill=cor)
    d.ellipse((x - s * 0.85, y - s * 0.85, x + s * 0.85, y + s * 0.85), fill=(120, 90, 50), outline=(70, 50, 30), width=4)
    d.ellipse((x - s * 0.4, y - s * 0.4, x + s * 0.4, y + s * 0.4), outline=(70, 50, 30), width=3)


def _magnetico(img, cena, t, dur, n, p):
    """Inversão do campo magnético da Terra. Sem modo: a Terra com as linhas de campo e os polos N e S ("vira": o campo
    vira no meio da cena e os polos trocam; "bagunca": campo embaralhado com vários polos; "fraco": linhas apagadas;
    "vento": partículas do Sol chegando (com "fraco", algumas passam e batem); "satelites": satélites em volta, que
    soltam faísca com "fraco"). Modos: "bussola" ("aponta": norte | sul | gira | vira), "tempo" (o registro das
    inversões em faixas, como num código de barras, andando; "marca": rótulo do ponto marcado), "aurora" (o céu à noite
    com a aurora; "longe": aurora sobre uma cidade de clima quente, com palmeiras), "animais" (tartarugas e aves seguindo
    as linhas; "confuso": cada um vai para um lado) e "forca" (medidor da força do campo; "de"/"ate" em %).
    "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "bussola":
        _estrelas(d, t, 50)
        ap = cena.get("aponta", "norte")
        if ap == "sul":
            ang = math.pi + math.sin(t * 3) * 0.05
        elif ap == "gira":
            ang = t * 4.2 + math.sin(t * 2.3) * 2
        elif ap == "vira":
            ang = math.pi * f_ + math.sin(t * 9) * 0.15 * (1 - abs(2 * f_ - 1))
        else:
            ang = math.sin(t * 3) * 0.06
        _bussola(d, W / 2, H * 0.45, 360, ang, p)
        if ap in ("sul", "vira") and f_ > 0.9 or ap == "sul":
            _centro_texto(d, W / 2, H * 0.71, "?!", _f(110), p["acento"])
    elif modo == "tempo":
        _estrelas(d, t, 40)
        y0, y1 = H * 0.3, H * 0.6
        rnd = random.Random(7)
        x = -((t * 120) % 400)
        k = 0
        while x < W + 400:                                 # faixas pretas e brancas de largura irregular
            w_ = rnd.choice((30, 50, 80, 120, 160, 220))
            d.rectangle((x, y0, x + w_, y1), fill=(240, 242, 248) if k % 2 == 0 else (20, 24, 40))
            x += w_
            k += 1
        d.rectangle((0, y0, W, y1), outline=(86, 214, 255), width=6)
        _centro_texto(d, W * 0.16, y1 + 60, "HOJE", _f(44), p["fig"])
        _centro_texto(d, W * 0.76, y1 + 60, "PASSADO", _f(44), p["fig"])
        d.line((W * 0.88, y1 + 60, W * 0.95, y1 + 60), fill=p["fig"], width=6)
        d.polygon([(W * 0.95, y1 + 46), (W * 0.98, y1 + 60), (W * 0.95, y1 + 74)], fill=p["fig"])
        if cena.get("marca"):
            mx = W * 0.5
            d.line((mx, y0 - 60, mx, y1 + 10), fill=p["acento"], width=10)
            d.polygon([(mx - 26, y0 - 90), (mx + 26, y0 - 90), (mx, y0 - 50)], fill=p["acento"])
            _rotulo_caixa(d, y0 - 160, str(cena["marca"]).upper(), p)
    elif modo == "aurora":
        horiz = H * 0.66
        _ceu_noite(d, t, horiz)
        for k in range(5):                                 # cortinas da aurora
            pts_top = [(x, H * (0.12 + 0.04 * k) + math.sin(x * 0.006 + t * 1.2 + k) * 50) for x in range(0, W + 20, 20)]
            for x, y in pts_top:
                alt = 320 + 80 * math.sin(x * 0.01 + t + k)
                cor = (80, 255, 160) if k % 2 == 0 else (255, 110, 200)
                d.line((x, y, x, y + alt), fill=cor + (26,), width=22)
        d.rectangle((0, horiz, W, H), fill=(16, 22, 36))
        if cena.get("longe"):
            for k, x in enumerate((W * 0.12, W * 0.82)):   # palmeiras
                d.line((x, horiz, x + 20, horiz - 300), fill=(26, 30, 40), width=18)
                for a in range(6):
                    ang = -math.pi / 2 + (a - 2.5) * 0.5
                    d.line((x + 20, horiz - 300, x + 20 + math.cos(ang) * 140, horiz - 300 + math.sin(ang) * 80 + 60), fill=(26, 30, 40), width=14)
        for k in range(7):                                 # casas
            x = W * 0.22 + k * 90
            h_ = 90 + (k % 3) * 40
            d.rectangle((x, horiz - h_, x + 76, horiz), fill=(26, 30, 44))
            d.rectangle((x + 24, horiz - h_ + 26, x + 46, horiz - h_ + 50), fill=(255, 206, 96))
        _morro_gente(d, t, horiz + 140, n=3)
    elif modo == "animais":
        _estrelas(d, t, 40)
        cx, cy, R = W / 2, H * 0.46, 150
        _linhas_campo(d, cx, cy, R, t, bagunca=0.6 if cena.get("confuso") else 0.0)
        _globo(d, cx, cy, R, t)
        for k in range(5):
            if cena.get("confuso"):
                ang = t * (1.5 + k * 0.4) * (1 if k % 2 else -1) + k
                x = W * (0.2 + 0.15 * k) + math.cos(ang) * 50
                y = H * 0.68 + math.sin(ang) * 40 - (k % 2) * 60
            else:
                ang = -0.3
                x = (W * (0.1 + 0.18 * k) + t * 60) % W
                y = H * 0.68 - (k % 2) * 60
            _tartaruga(d, x, y, 52, ang)
        for k in range(6):                                 # aves (bando em V)
            if cena.get("confuso"):
                x = W * 0.5 + math.cos(t * 2 + k * 1.3) * 300
                y = H * 0.2 + math.sin(t * 2.6 + k) * 90
            else:
                x = W * 0.3 + t * 70 + abs(k - 2.5) * 50
                y = H * 0.2 + abs(k - 2.5) * 30
            asa = math.sin(t * 9 + k) * 14
            d.line((x - 30, y - asa, x, y, x + 30, y - asa), fill=(240, 243, 250), width=6, joint="curve")
        if cena.get("confuso"):
            _centro_texto(d, W / 2, H * 0.58, "? ? ?", _f(70), p["acento"])
    elif modo == "forca":
        _estrelas(d, t, 40)
        de, ate = float(cena.get("de", 100)), float(cena.get("ate", 95))
        v = de + (ate - de) * f_
        bx0, bx1, by0, by1 = W * 0.3, W * 0.7, H * 0.26, H * 0.68
        d.rounded_rectangle((bx0, by0, bx1, by1), radius=30, outline=(230, 236, 248), width=8)
        topo = by1 - (by1 - by0) * v / 100
        d.rounded_rectangle((bx0 + 14, topo, bx1 - 14, by1 - 14), radius=20, fill=(86, 214, 255))
        ytopo_de = by1 - (by1 - by0) * de / 100
        for x in range(int(bx0), int(bx1), 30):
            d.line((x, ytopo_de, x + 16, ytopo_de), fill=p["acento"], width=5)
        _centro_texto(d, W / 2, H * 0.2, "FORÇA DO CAMPO", _f(56), p["fig"])
    else:
        _estrelas(d, t, 70)
        cx, cy, R = W / 2, H * 0.46, 230
        inv = f_ if cena.get("vira") else (1.0 if cena.get("invertido") else 0.0)
        bag = 1.0 if cena.get("bagunca") else (math.sin(inv * math.pi) if cena.get("vira") else 0.0)
        forca = 0.35 if cena.get("fraco") else 1.0
        if cena.get("vento"):                              # partículas do Sol vindo da esquerda
            for k in range(40):
                rnd = random.Random(k)
                y = cy + (rnd.random() - 0.5) * H * 0.6
                x = ((rnd.random() * W + t * 500) % (W + 200)) - 200
                limite = cx - R * (1.3 if cena.get("fraco") else 2.6)
                if x > limite and not (cena.get("fraco") and k % 3 == 0):
                    x = limite - (x - limite) * 0.2
                    y += (y - cy) * 0.3
                d.line((x - 60, y, x, y), fill=(255, 200, 80, 220), width=7)
                d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 230, 140))
        _linhas_campo(d, cx, cy, R, t, inv=inv, bagunca=bag, forca=forca)
        _globo(d, cx, cy, R, t)
        if cena.get("satelites"):
            for k in range(4):
                a = t * 0.8 + k * math.pi / 2
                x, y = cx + math.cos(a) * R * 1.5, cy + math.sin(a) * R * 0.5
                d.rectangle((x - 14, y - 10, x + 14, y + 10), fill=(220, 224, 236))
                d.rectangle((x - 46, y - 6, x - 16, y + 6), fill=(60, 110, 200))
                d.rectangle((x + 16, y - 6, x + 46, y + 6), fill=(60, 110, 200))
                if cena.get("fraco") and (int(t * 6) + k) % 3 == 0:
                    for j in range(5):
                        aa = j * 1.25 + t * 5
                        d.line((x, y, x + math.cos(aa) * 40, y + math.sin(aa) * 40), fill=(255, 220, 90), width=4)
        if cena.get("bagunca"):                            # vários polos ao mesmo tempo
            for k, (ax, ay) in enumerate(((0.3, -0.75), (-0.6, 0.4), (0.75, 0.2), (-0.2, 0.85), (0.5, -0.1))):
                x, y = cx + ax * R * 1.25, cy + ay * R * 1.25
                txt = "N" if k % 2 == 0 else "S"
                cor = (232, 44, 56) if txt == "N" else (86, 214, 255)
                s_ = 40 + 6 * math.sin(t * 4 + k)
                d.ellipse((x - s_, y - s_, x + s_, y + s_), fill=cor)
                _centro_texto(d, x, y, txt, _f(48), (255, 255, 255))
        else:
            norte_em_cima = inv < 0.5
            if not (cena.get("vira") and 0.35 < inv < 0.65):
                for txt, yy in (("N", cy - R - 70), ("S", cy + R + 70)):
                    real = txt if norte_em_cima else ("S" if txt == "N" else "N")
                    cor = (232, 44, 56) if real == "N" else (86, 214, 255)
                    d.ellipse((cx - 44, yy - 44, cx + 44, yy + 44), fill=cor)
                    _centro_texto(d, cx, yy, real, _f(52), (255, 255, 255))
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.1, str(cena["rotulo"]).upper(), p)


QUADROS.update({"magnetico": _magnetico})


# ---------------------------------------------------------------- o sinal "Wow!"
def _radiotelescopio(d, cx, chao, s, t, p):
    """Antena parabólica grande, virada para o céu, com a torre e o receptor. Devolve a posição do receptor."""
    cy = chao - s * 0.62
    d.polygon([(cx - s * 0.2, chao), (cx - s * 0.06, cy), (cx + s * 0.06, cy), (cx + s * 0.2, chao)], fill=(150, 160, 186))
    ang = 0.45 + math.sin(t * 0.4) * 0.04                  # inclinada, olhando para o alto à direita
    def rot(x, y):
        return cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)
    pts = [rot((-1 + 2 * i / 40) * s * 0.6, -((-1 + 2 * i / 40) ** 2) * s * 0.24) for i in range(41)]
    fundo = [rot((-1 + 2 * i / 40) * s * 0.6, -((-1 + 2 * i / 40) ** 2) * s * 0.24 + s * 0.05) for i in range(41)]
    d.polygon(fundo + pts[::-1], fill=(150, 160, 186))
    d.polygon(pts, fill=(226, 232, 244), outline=(110, 120, 150))
    for k in range(1, 6):                                  # nervuras da antena
        u = -1 + 2 * k / 6
        d.line((pts[20], rot(u * s * 0.6, -(u * u) * s * 0.24)), fill=(180, 190, 212), width=3)
    fx, fy = rot(0, -s * 0.5)
    for e in (pts[4], pts[-5]):
        d.line((e[0], e[1], fx, fy), fill=(110, 120, 150), width=5)
    d.ellipse((fx - 16, fy - 16, fx + 16, fy + 16), fill=p["acento"])
    return fx, fy


def _sinal(img, cena, t, dur, n, p):
    """O sinal "Wow!" (1977). Sem modo: o radiotelescópio à noite ouvindo o céu ("onda": o sinal chegando de um ponto
    do céu). Modos: "radio" (você com um rádio antigo; "chega": o rádio chiando com ondas), "grafico" (a linha do
    ruído e o pico subindo; "pico": até quantas vezes o ruído, mostrado no eixo), "tempo" (cronômetro enchendo até
    "ate" segundos), "papel" (a folha impressa de números; "circula": a caneta vermelha circulando o código e escrevendo
    "Wow!"), "procura" (a antena varrendo o céu, sem nada; "?"), "nuvem" (a nuvem de hidrogênio e uma estrela de
    nêutrons girando com feixes; "clarao": a estrela pisca e a nuvem acende) e "votar" (dois cartões: NATUREZA x
    ALGUÉM?). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "radio":
        _estrelas(d, t, 60)
        cx, cy = W / 2, H * 0.5
        d.rounded_rectangle((cx - 300, cy - 170, cx + 300, cy + 170), radius=40, fill=(150, 90, 50), outline=(70, 40, 20), width=8)
        d.rounded_rectangle((cx - 260, cy - 130, cx + 40, cy + 130), radius=24, fill=(60, 40, 26))
        for k in range(8):                                 # alto-falante
            d.line((cx - 240, cy - 110 + k * 30, cx + 20, cy - 110 + k * 30), fill=(110, 76, 50), width=8)
        d.rounded_rectangle((cx + 80, cy - 120, cx + 260, cy - 40), radius=12, fill=(240, 220, 150))
        ponteiro = cx + 100 + 140 * (0.5 + 0.5 * math.sin(t * 1.3))
        d.line((ponteiro, cy - 116, ponteiro, cy - 44), fill=(220, 40, 40), width=5)
        for k, kx in enumerate((cx + 120, cx + 220)):
            d.ellipse((kx - 40, cy + 20, kx + 40, cy + 100), fill=(60, 40, 26), outline=(30, 20, 10), width=4)
            a = t * 2 + k
            d.line((kx, cy + 60, kx + math.cos(a) * 30, cy + 60 + math.sin(a) * 30), fill=(240, 220, 150), width=6)
        d.line((cx + 200, cy - 170, cx + 320, cy - 420), fill=(200, 200, 210), width=8)
        if cena.get("chega"):
            for k in range(4):
                fase = (t * 0.8 + k / 4) % 1
                rr = 60 + fase * 380
                d.arc((cx + 320 - rr, cy - 420 - rr, cx + 320 + rr, cy - 420 + rr), 200, 340, fill=(86, 214, 255, int(230 * (1 - fase))), width=8)
            sx, sy = W * 0.86, H * 0.08
            d.ellipse((sx - 18, sy - 18, sx + 18, sy + 18), fill=(255, 240, 180))
        _pessoa(d, cx - 360, cy + 380, 300, p["fig"], t, fundo=p["fundo"])
    elif modo == "grafico":
        _estrelas(d, t, 30)
        x0, x1, y0, y1 = W * 0.1, W * 0.92, H * 0.2, H * 0.66
        d.rectangle((x0, y0, x1, y1), fill=(4, 10, 28), outline=(86, 214, 255), width=5)
        for k in range(1, 5):
            y = y1 - (y1 - y0) * k / 5
            d.line((x0, y, x1, y), fill=(40, 70, 120), width=2)
        pico = float(cena.get("pico", 30))
        base = y1 - 30
        alto = y0 + 40
        ate = int(x0 + (x1 - x0) * min(1.0, t / max(0.1, dur * 0.9)))
        pts = []
        rnd = random.Random(3)
        for x in range(int(x0) + 4, ate, 6):
            u = (x - x0) / (x1 - x0)
            sobe = math.exp(-((u - 0.6) / 0.07) ** 2)
            y = base - rnd.random() * 18 - sobe * (base - alto)
            pts.append((x, y))
        if len(pts) > 1:
            d.line(pts, fill=(255, 196, 36), width=5)
        if ate > x0 + (x1 - x0) * 0.62:
            mx = x0 + (x1 - x0) * 0.6
            d.line((mx + 60, alto, mx + 60, base), fill=p["fig"], width=4)
            d.polygon([(mx + 46, alto + 20), (mx + 74, alto + 20), (mx + 60, alto)], fill=p["fig"])
            d.text((mx + 80, (alto + base) / 2 - 40), f"{int(pico)}x", font=_f(80), fill=p["acento"])
        d.text((x0 + 20, y1 + 20), "RUÍDO DO CÉU", font=_f(40), fill=(150, 170, 210))
    elif modo == "tempo":
        _estrelas(d, t, 50)
        cx, cy, r = W / 2, H * 0.44, 300
        ate = float(cena.get("ate", 72))
        v = ate * f_
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 70, 120), width=40)
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * f_, fill=(86, 214, 255), width=40)
        _centro_texto(d, cx, cy - 10, f"{int(v)}", _f(200), p["fig"])
        _centro_texto(d, cx, cy + 130, "SEGUNDOS", _f(48), p["acento"])
    elif modo == "papel":
        d.rectangle((0, 0, W, H), fill=(30, 26, 22))
        px0, px1 = W * 0.08, W * 0.92
        d.rectangle((px0, H * 0.08, px1, H * 0.7), fill=(244, 240, 226))
        for y in range(int(H * 0.08) + 30, int(H * 0.7), 90):
            d.ellipse((px0 + 14, y, px0 + 34, y + 20), fill=(30, 26, 22))
            d.ellipse((px1 - 34, y, px1 - 14, y + 20), fill=(30, 26, 22))
        rnd = random.Random(9)
        fonte = _f(46, mono=True)
        linhas = 14
        alvo_col = 4
        for li in range(linhas):
            y = H * 0.11 + li * 62
            for col in range(9):
                x = px0 + 70 + col * 92
                if col == alvo_col and 5 <= li <= 10:
                    ch = "6EQUJ5"[li - 5]
                else:
                    ch = rnd.choice("  111111234")
                d.text((x, y), ch, font=fonte, fill=(60, 60, 70))
        if cena.get("circula"):
            cx = px0 + 70 + alvo_col * 92 + 14
            cy = H * 0.11 + 7.5 * 62 + 20
            fim = int(360 * min(1.0, f_ * 1.6))
            d.arc((cx - 70, cy - 230, cx + 70, cy + 230), -90, -90 + fim, fill=(210, 30, 40), width=9)
            if f_ > 0.6:
                letras = int(len("Wow!") * min(1.0, (f_ - 0.6) / 0.3)) + 1
                d.text((cx + 110, cy - 200), "Wow!"[:letras], font=_f(130), fill=(210, 30, 40))
    elif modo == "procura":
        _ceu_noite(d, t, H * 0.72)
        d.rectangle((0, H * 0.72, W, H), fill=(20, 30, 24))
        fx, fy = _radiotelescopio(d, W * 0.42, H * 0.74, 520, t, p)
        a = math.sin(t * 0.9) * 0.5 - math.pi / 2 + 0.45
        d.polygon([(fx, fy), (fx + math.cos(a - 0.12) * 900, fy + math.sin(a - 0.12) * 900), (fx + math.cos(a + 0.12) * 900, fy + math.sin(a + 0.12) * 900)], fill=(86, 214, 255, 50))
        _centro_texto(d, W * 0.78, H * 0.2, "?", _f(150), p["acento"])
    elif modo == "nuvem":
        _estrelas(d, t, 80)
        cx, cy = W * 0.45, H * 0.4
        acende = f_ if cena.get("clarao") else 0.0
        for k in range(26):                                # a nuvem de hidrogênio
            rnd = random.Random(k)
            x = cx + (rnd.random() - 0.5) * 640
            y = cy + (rnd.random() - 0.5) * 360
            rr = 90 + rnd.random() * 90
            al = int(40 + 90 * acende)
            d.ellipse((x - rr, y - rr * 0.7, x + rr, y + rr * 0.7), fill=(170 + int(80 * acende), 90, 220, al))
        sx, sy = W * 0.8, H * 0.18
        giro = t * 3
        flash = cena.get("clarao") and (t % 1.2) < 0.25
        for s_ in (1, -1):                                 # os feixes da estrela de nêutrons girando
            a = giro + (0 if s_ == 1 else math.pi)
            d.polygon([(sx, sy), (sx + math.cos(a - 0.08) * 500, sy + math.sin(a - 0.08) * 500), (sx + math.cos(a + 0.08) * 500, sy + math.sin(a + 0.08) * 500)],
                      fill=(255, 240, 160, 150 if flash else 70))
        rr = 30 if not flash else 60
        d.ellipse((sx - rr * 2, sy - rr * 2, sx + rr * 2, sy + rr * 2), fill=(140, 200, 255, 80))
        d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(240, 248, 255))
        if acende > 0.5:                                   # o sinal saindo da nuvem até a Terra
            ex, ey = W * 0.3, H * 0.66
            _globo(d, ex, ey, 70, t)
            for k in range(3):
                fase = (t * 0.9 + k / 3) % 1
                x = cx + (ex - cx) * fase
                y = cy + (ey - cy) * fase
                d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=(86, 214, 255, int(230 * (1 - fase))))
        d.text((cx - 180, cy + 220), "HIDROGÊNIO", font=_f(44), fill=(220, 180, 255))
    elif modo == "votar":
        _estrelas(d, t, 60)
        for k, (txt, cor) in enumerate((("NATUREZA", (86, 214, 255)), ("ALGUÉM?", (255, 196, 36)))):
            cx = W * (0.28 + 0.44 * k)
            cy = H * 0.45 + math.sin(t * 3 + k * 1.5) * 14
            d.rounded_rectangle((cx - 210, cy - 260, cx + 210, cy + 260), radius=36, fill=(14, 30, 70), outline=cor, width=10)
            _centro_texto(d, cx, cy - 150, str(k + 1), _f(150), cor)
            _centro_texto(d, cx, cy + 150, txt, _fit(d, txt, 56) if len(txt) > 8 else _f(56), p["fig"])
            if k == 0:
                for j in range(5):                         # nuvem pequena
                    d.ellipse((cx - 110 + j * 40, cy - 10 - (j % 2) * 30, cx - 30 + j * 40, cy + 50 - (j % 2) * 30), fill=(170, 90, 220, 150))
            else:
                _olho(d, cx, cy + 20, 40, t, 3)
    else:
        horiz = H * 0.72
        _ceu_noite(d, t, horiz)
        d.rectangle((0, horiz, W, H), fill=(20, 30, 24))
        fx, fy = _radiotelescopio(d, W * 0.42, horiz + 20, 560, t, p)
        if cena.get("onda"):
            sx, sy = W * 0.88, H * 0.07
            d.ellipse((sx - 20, sy - 20, sx + 20, sy + 20), fill=(255, 240, 180))
            for k in range(5):
                fase = (t * 0.7 + k / 5) % 1
                x, y = sx + (fx - sx) * fase, sy + (fy - sy) * fase
                d.ellipse((x - 26, y - 26, x + 26, y + 26), outline=(86, 214, 255, int(240 * (1 - fase * 0.6))), width=6)
        else:
            for k in range(3):                             # ouvindo: arcos fracos
                fase = (t * 0.5 + k / 3) % 1
                rr = 40 + fase * 200
                d.arc((fx - rr, fy - rr, fx + rr, fy + rr), 200, 340, fill=(86, 214, 255, int(120 * (1 - fase))), width=4)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.1, str(cena["rotulo"]).upper(), p)


QUADROS.update({"sinal": _sinal})


# ---------------------------------------------------------------- megaflash (o raio mais longo já medido)
def _raio_pts(x0, y0, x1, y1, seed, n=40, amp=60):
    """Caminho em zigue-zague de um raio de (x0, y0) até (x1, y1)."""
    rnd = random.Random(seed)
    pts = []
    for k in range(n + 1):
        u = k / n
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        desvio = 0 if k in (0, n) else (rnd.random() - 0.5) * 2 * amp
        pts.append((x0 + dx * u + nx * desvio, y0 + dy * u + ny * desvio))
    return pts


def _raio_desenha(d, pts, prog, t, seed=0, larg=10, galhos=True):
    """Desenha o raio até a fração "prog" do caminho, com brilho, núcleo branco e galhinhos."""
    m = max(2, int(len(pts) * min(1.0, max(0.0, prog))))
    trecho = pts[:m]
    pisca = 0.75 + 0.25 * abs(math.sin(t * 23 + seed))
    d.line(trecho, fill=(140, 190, 255, int(70 * pisca)), width=larg * 5, joint="curve")
    d.line(trecho, fill=(170, 215, 255, int(150 * pisca)), width=larg * 2, joint="curve")
    d.line(trecho, fill=(250, 252, 255, 255), width=larg, joint="curve")
    if galhos:
        rnd = random.Random(seed + 7)
        for k in range(2, m - 1, 4):
            x, y = trecho[k]
            a = rnd.random() * 2 * math.pi
            comp = 40 + rnd.random() * 90
            g = _raio_pts(x, y, x + math.cos(a) * comp, y + math.sin(a) * comp * 0.7, seed + k, n=4, amp=14)
            d.line(g, fill=(220, 235, 255, int(200 * pisca)), width=max(2, larg // 3))
    return trecho[-1]


def _nuvens_tempestade(d, y0, y1, t, clarao=0.0):
    """Faixa de nuvens de tempestade no alto, que acende com o clarão."""
    for k in range(34):
        rnd = random.Random(k + 40)
        x = (rnd.random() * 1.3 - 0.15) * W + math.sin(t * 0.3 + k) * 10
        y = y0 + rnd.random() * (y1 - y0)
        rr = 110 + rnd.random() * 120
        base = 40 + int(30 * rnd.random())
        c = int(base + 120 * clarao)
        d.ellipse((x - rr, y - rr * 0.55, x + rr, y + rr * 0.55), fill=(c, c + 6, c + 26, 235))


def _raio(img, cena, t, dur, n, p):
    """O megaflash, o raio mais longo já medido. Sem modo: você no chão, de noite, e o raio atravessando as nuvens
    de um lado a outro sem acabar ("cresce": ele vai se espichando; sem isso já aparece inteiro). Modos: "mapa" (dois
    pontos com nomes, "de_nome" e "ate_nome", e o raio indo de um ao outro; "km": rótulo da distância no meio),
    "carro" (estrada à noite, o carro andando embaixo do raio), "aviao" (o avião voando ao lado do raio), "satelite"
    (o satélite lá em cima, a Terra embaixo com clarões; "acha": o raio comprido aceso e marcado), "tempo" (cronômetro
    até "ate" segundos com o céu piscando) e "abrigo" (você correndo para casa, o raio ao longe e a régua "10 KM").
    "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    prog = f_ if cena.get("cresce") else 1.0
    pisca = 1.0 if (t * 2.3) % 1 < 0.12 else 0.0
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(10, 22, 40))
        rnd = random.Random(4)
        terra_pts = [(W * 0.06, H * 0.2), (W * 0.5, H * 0.14), (W * 0.94, H * 0.22), (W * 0.97, H * 0.5),
                     (W * 0.9, H * 0.66), (W * 0.45, H * 0.7), (W * 0.08, H * 0.62), (W * 0.03, H * 0.4)]
        d.polygon(terra_pts, fill=(34, 60, 52), outline=(70, 110, 96))
        for k in range(18):                               # células de tempestade
            x, y = W * (0.15 + rnd.random() * 0.7), H * (0.22 + rnd.random() * 0.4)
            rr = 50 + rnd.random() * 70
            d.ellipse((x - rr, y - rr * 0.7, x + rr, y + rr * 0.7), fill=(200, 210, 230, 40))
        ax, ay, bx, by = W * 0.2, H * 0.6, W * 0.8, H * 0.26
        pts = _raio_pts(ax, ay, bx, by, 11, n=36, amp=40)
        _raio_desenha(d, pts, prog, t, 3, larg=9)
        for (x, y, nome) in ((ax, ay, cena.get("de_nome", "")), (bx, by, cena.get("ate_nome", ""))):
            d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=p["acento"], outline=(255, 255, 255), width=5)
            if nome:
                fonte = _f(50)
                tw = d.textlength(nome, font=fonte)
                tx = min(max(80, x - tw / 2), W - 80 - tw)
                ty = y + 40 if y > H * 0.4 else y - 100
                d.rounded_rectangle((tx - 16, ty - 6, tx + tw + 16, ty + 66), radius=16, fill=(8, 18, 46, 220))
                d.text((tx, ty), nome, font=fonte, fill=p["fig"])
        if cena.get("km") and prog > 0.95:
            _centro_texto(d, W * 0.62, H * 0.47, str(cena["km"]), _f(90), p["acento"])
    elif modo == "satelite":
        _estrelas(d, t, 90)
        _globo(d, W / 2, H * 1.05, W * 0.95, t, gira=0.2)
        sx, sy = W * 0.5, H * 0.16
        d.rectangle((sx - 40, sy - 50, sx + 40, sy + 50), fill=(220, 200, 120))
        for s_ in (-1, 1):
            d.rectangle((min(sx + s_ * 50, sx + s_ * 230), sy - 26, max(sx + s_ * 50, sx + s_ * 230), sy + 26), fill=(40, 80, 170), outline=(150, 190, 255), width=4)
            for k in range(1, 4):
                xx = sx + s_ * (50 + k * 45)
                d.line((xx, sy - 26, xx, sy + 26), fill=(150, 190, 255), width=2)
        d.polygon([(sx - 30, sy + 50), (sx + 30, sy + 50), (W * 0.95, H * 0.62), (W * 0.05, H * 0.62)], fill=(86, 214, 255, 30))
        rnd = random.Random(8)
        for k in range(10):                               # clarões espalhados nas nuvens
            x, y = W * (0.1 + rnd.random() * 0.8), H * (0.6 + rnd.random() * 0.1)
            if (t * 1.7 + k * 0.37) % 1 < 0.2:
                d.ellipse((x - 40, y - 18, x + 40, y + 18), fill=(230, 240, 255, 200))
        if cena.get("acha"):
            pts = _raio_pts(W * 0.12, H * 0.66, W * 0.88, H * 0.6, 21, n=34, amp=18)
            _raio_desenha(d, pts, f_ * 1.3, t, 5, larg=7)
            if f_ > 0.7:
                d.rounded_rectangle((W * 0.08, H * 0.56, W * 0.92, H * 0.7), radius=20, outline=p["acento"], width=7)
    elif modo == "tempo":
        horiz = H * 0.7
        _ceu_noite(d, t, horiz)
        _nuvens_tempestade(d, H * 0.08, H * 0.2, t, pisca)
        d.rectangle((0, horiz, W, H), fill=(14, 22, 20))
        ate = float(cena.get("ate", 17))
        cx, cy, r = W / 2, H * 0.45, 260
        v = ate * f_
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(8, 18, 46, 220), outline=(40, 70, 120), width=36)
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * f_, fill=p["acento"], width=36)
        _centro_texto(d, cx, cy - 10, f"{int(v)}", _f(190), p["fig"])
        _centro_texto(d, cx, cy + 120, "SEGUNDOS", _f(46), p["acento"])
        pts = _raio_pts(-40, H * 0.17, W + 40, H * 0.13, 31, n=30, amp=30)
        _raio_desenha(d, pts, 1.0, t, 9, larg=8)
    elif modo == "abrigo":
        horiz = H * 0.66
        _ceu_noite(d, t, horiz)
        _nuvens_tempestade(d, H * 0.08, H * 0.24, t, pisca)
        d.rectangle((0, horiz, W, H), fill=(18, 30, 24))
        bx = W * 0.86                                    # o raio ao longe, descendo
        pts = _raio_pts(bx, H * 0.2, bx - 30, horiz, 41, n=14, amp=40)
        _raio_desenha(d, pts, 1.0, t, 11, larg=8)
        hx = W * 0.2                                      # a casa
        d.rectangle((hx - 120, horiz - 200, hx + 120, horiz + 10), fill=(200, 170, 120))
        d.polygon([(hx - 150, horiz - 200), (hx + 150, horiz - 200), (hx, horiz - 330)], fill=(170, 60, 50))
        d.rectangle((hx - 40, horiz - 120, hx + 40, horiz + 10), fill=(255, 220, 130))
        px = W * 0.46 - (W * 0.16) * f_                  # não passa por cima da régua
        _pessoa(d, px, horiz + 20, 200, p["fig"], t, "andando", fundo=p["fundo"])
        y = horiz + 70                                    # régua da distância (acima da legenda)
        d.line((hx + 140, y, bx, y), fill=p["acento"], width=6)
        for x in (hx + 140, bx):
            d.line((x, y - 22, x, y + 22), fill=p["acento"], width=6)
        _centro_texto(d, (hx + 140 + bx) / 2, y - 60, str(cena.get("distancia", "10 KM")), _f(64), p["acento"])
    else:                                                 # sem modo, "carro" e "aviao": o céu com o raio comprido
        horiz = H * 0.68
        _ceu_noite(d, t, horiz)
        if pisca:
            d.rectangle((0, 0, W, horiz), fill=(160, 180, 230, 50))
        _nuvens_tempestade(d, H * 0.1, H * 0.3, t, 0.35 * pisca + 0.15)
        pts = _raio_pts(-60, H * 0.22, W + 60, H * 0.16, 17 + (n // 10000) % 5, n=42, amp=46)
        _raio_desenha(d, pts, prog, t, 1, larg=11)
        d.rectangle((0, horiz, W, H), fill=(14, 22, 20))
        if modo == "carro":
            d.polygon([(W * 0.46, horiz), (W * 0.54, horiz), (W * 1.1, H), (-W * 0.1, H)], fill=(44, 48, 58))
            for k in range(6):
                fase = (t * 0.8 + k / 6) % 1
                y = horiz + (H - horiz) * fase ** 1.6
                d.rectangle((W / 2 - 4 - 10 * fase, y, W / 2 + 4 + 10 * fase, y + 10 + 40 * fase), fill=(240, 220, 120))
            _carro(d, W * 0.5, H * 0.725, 260, p["acento2"], freio=True)
        elif modo == "aviao":
            ax = W * (0.15 + 0.7 * f_)
            ay = H * 0.4
            d.ellipse((ax - 130, ay - 22, ax + 130, ay + 22), fill=(235, 238, 245))
            d.polygon([(ax - 10, ay), (ax + 40, ay), (ax - 40, ay + 110), (ax - 80, ay + 110)], fill=(200, 205, 215))
            d.polygon([(ax - 110, ay - 10), (ax - 80, ay - 10), (ax - 120, ay - 80), (ax - 140, ay - 80)], fill=(200, 205, 215))
            d.ellipse((ax + 90, ay - 12, ax + 118, ay + 4), fill=(40, 70, 120))
            for k in range(5):
                d.line((ax - 130 - k * 60, ay + 4, ax - 160 - k * 60, ay + 4), fill=(200, 210, 230, 160 - k * 30), width=4)
        else:
            for k, x in enumerate((W * 0.12, W * 0.3, W * 0.78)):   # casinhas
                d.rectangle((x - 60, horiz - 90, x + 60, horiz + 4), fill=(30, 40, 46))
                d.polygon([(x - 76, horiz - 90), (x + 76, horiz - 90), (x, horiz - 160)], fill=(30, 40, 46))
                if (k + int(t)) % 3:
                    d.rectangle((x - 20, horiz - 60, x + 20, horiz - 20), fill=(255, 210, 120))
            _pessoa(d, W * 0.55, horiz + 60, 250, p["fig"], t, fundo=p["fundo"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.1 if modo not in ("", "carro", "aviao") else H * 0.4, str(cena["rotulo"]).upper(), p)


QUADROS.update({"raio": _raio})


# ---------------------------------------------------------------- Tunguska (a explosão no céu da Sibéria, 1908)
def _floresta_fileira(d, chao, alt, t, caida=0.0, n=9, seed=0, cor=(28, 92, 60)):
    for k in range(n):
        rnd = random.Random(seed + k)
        x = W * (k + 0.5) / n + (rnd.random() - 0.5) * 50
        _arvore(d, x, chao + rnd.random() * 30, alt * (0.8 + rnd.random() * 0.4), cor, caida)


def _tunguska(img, cena, t, dur, n, p):
    """A explosão de Tunguska. Sem modo: a floresta de manhã com você ("bola": a bola de fogo riscando o céu;
    "explode": o clarão no ar; "vento": árvores e você caindo, a cabana tremendo). Modos: "cima" (a floresta vista
    de cima; "cai": as árvores tombando para fora do centro, em círculo), "expedicao" (gente andando entre os troncos
    caídos), "centro" (o pântano no meio, sem cratera, com "?"), "altura" (de lado, a explosão no ar e a régua
    "5 A 10 KM"), "noite" (cidade antiga de noite com o céu claro) e "votar" (cartões ASTEROIDE x COMETA). "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "cima":
        d.rectangle((0, 0, W, H), fill=(36, 70, 44))
        cx, cy = W / 2, H * 0.42
        cai = f_ if cena.get("cai") else (1.0 if cena.get("caido") else 0.0)
        for k in range(260):
            rnd = random.Random(k + 900)
            a = rnd.random() * 2 * math.pi
            r = 60 + rnd.random() ** 0.7 * 620
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.9
            atraso = r / 680 * 0.5
            c = _suave((cai - atraso) / 0.5) if cai else 0.0
            if c <= 0:
                d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(24, 96, 54))
                d.ellipse((x - 12, y - 14, x + 8, y + 4), fill=(46, 130, 74))
            else:
                L = 70 * c
                d.line((x, y, x + math.cos(a) * L, y + math.sin(a) * L * 0.9), fill=(120, 84, 52), width=8)
                d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(90, 60, 38))
        if cai:
            rr = 80 + 600 * cai
            d.ellipse((cx - rr, cy - rr * 0.9, cx + rr, cy + rr * 0.9), outline=(255, 210, 120, int(200 * (1 - cai))), width=14)
        d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=p["acento"])
    elif modo == "expedicao":
        horiz = H * 0.5
        d.rectangle((0, 0, W, horiz), fill=(150, 170, 190))
        d.rectangle((0, horiz, W, H), fill=(70, 80, 50))
        for k in range(16):                                 # troncos caídos
            rnd = random.Random(k + 50)
            x, y = rnd.random() * W, horiz + 20 + rnd.random() * (H * 0.2)
            L = 160 + rnd.random() * 160
            d.line((x, y, x + L, y - 10 + rnd.random() * 20), fill=(110, 80, 52), width=14)
        for k in range(3):
            x = W * (0.2 + k * 0.18) + (t * 40) % 60
            _pessoa(d, x, H * 0.68, 220 - k * 20, (60, 50, 40) if k else p["fig"], t, "andando", fundo=(70, 80, 50))
            d.line((x + 40, H * 0.68 - 150, x + 60, H * 0.68), fill=(120, 90, 50), width=6)   # cajado
    elif modo == "centro":
        horiz = H * 0.45
        d.rectangle((0, 0, W, horiz), fill=(150, 170, 190))
        d.rectangle((0, horiz, W, H), fill=(60, 74, 46))
        d.ellipse((W * 0.12, H * 0.5, W * 0.88, H * 0.66), fill=(54, 70, 60))   # o pântano
        for k in range(18):
            rnd = random.Random(k)
            x, y = W * (0.15 + rnd.random() * 0.7), H * (0.52 + rnd.random() * 0.12)
            d.line((x, y, x, y - 40), fill=(140, 150, 80), width=4)
        for k in range(7):                                   # troncos em pé, sem galhos
            x = W * (0.08 + k * 0.14)
            d.rectangle((x - 9, horiz - 220 + (k % 3) * 40, x + 9, horiz + 30), fill=(90, 66, 44))
        s = 1 + 0.08 * math.sin(t * 4)
        _centro_texto(d, W / 2, H * 0.3, "?", _f(int(220 * s)), p["acento"])
        _centro_texto(d, W / 2, H * 0.68, "SEM CRATERA", _f(64), p["fig"])
    elif modo == "altura":
        d.rectangle((0, 0, W, H), fill=(110, 140, 180))
        chao = H * 0.7
        d.rectangle((0, chao, W, H), fill=(40, 70, 44))
        _floresta_fileira(d, chao, 60, t, caida=0.0, n=14, seed=5)
        ex, ey = W * 0.45, H * 0.2
        rr = 60 + 140 * f_
        d.ellipse((ex - rr * 1.8, ey - rr * 1.8, ex + rr * 1.8, ey + rr * 1.8), fill=(255, 220, 140, 70))
        d.ellipse((ex - rr, ey - rr, ex + rr, ey + rr), fill=(255, 236, 190))
        rx = W * 0.85
        d.line((rx, ey, rx, chao), fill=p["acento"], width=8)
        for y in (ey, chao):
            d.line((rx - 30, y, rx + 30, y), fill=p["acento"], width=8)
        txt = str(cena.get("medida", "5 A 10 KM"))
        b = d.textbbox((0, 0), txt, font=_f(56))
        d.rounded_rectangle((rx - 40 - (b[2] - b[0]) - 20, (ey + chao) / 2 - 50, rx - 20, (ey + chao) / 2 + 50), radius=18, fill=(8, 18, 46, 220))
        d.text((rx - 40 - (b[2] - b[0]), (ey + chao) / 2 - 36), txt, font=_f(56), fill=p["acento"])
    elif modo == "noite":
        horiz = H * 0.62
        for y in range(0, int(horiz), 8):                    # céu claro demais para a noite
            u = y / horiz
            d.rectangle((0, y, W, y + 8), fill=(int(70 + 60 * u), int(90 + 70 * u), int(140 + 50 * u)))
        for k in range(5):                                   # nuvens brilhantes bem altas
            y = H * (0.12 + k * 0.08)
            off = math.sin(t * 0.6 + k) * 40
            d.line([(x, y + math.sin(x / 90 + k) * 18) for x in range(-20, W + 40, 40)], fill=(200, 230, 255, 120), width=10)
        d.rectangle((0, horiz, W, H), fill=(26, 30, 40))
        for k in range(8):                                   # casas antigas com telhado pontudo
            x = W * (0.06 + k * 0.125)
            hh = 160 + (k % 3) * 60
            d.rectangle((x - 50, horiz - hh, x + 50, horiz), fill=(30, 34, 46))
            d.polygon([(x - 60, horiz - hh), (x + 60, horiz - hh), (x, horiz - hh - 70)], fill=(30, 34, 46))
            d.rectangle((x - 16, horiz - hh + 40, x + 16, horiz - hh + 80), fill=(255, 210, 120))
        _pessoa(d, W * 0.55, horiz + 150, 260, p["fig"], t, fundo=p["fundo"])
        d.ellipse((W * 0.8 - 40, H * 0.1 - 40, W * 0.8 + 40, H * 0.1 + 40), fill=(250, 250, 235))   # a Lua
    elif modo == "votar":
        _estrelas(d, t, 60)
        for k, (txt, cor) in enumerate((("ASTEROIDE", (255, 196, 36)), ("COMETA", (86, 214, 255)))):
            cx = W * (0.28 + 0.44 * k)
            cy = H * 0.45 + math.sin(t * 3 + k * 1.5) * 14
            d.rounded_rectangle((cx - 210, cy - 260, cx + 210, cy + 260), radius=36, fill=(14, 30, 70), outline=cor, width=10)
            _centro_texto(d, cx, cy - 150, str(k + 1), _f(150), cor)
            fonte = _f(56)
            while d.textlength(txt, font=fonte) > 380:
                fonte = _f(fonte.size - 4)
            _centro_texto(d, cx, cy + 170, txt, fonte, p["fig"])
            if k == 0:
                d.ellipse((cx - 50, cy - 10, cx + 60, cy + 70), fill=(128, 116, 104))
                d.ellipse((cx - 20, cy + 10, cx + 5, cy + 30), fill=(90, 80, 72))
            else:
                d.polygon([(cx + 40, cy + 10), (cx - 120, cy - 40), (cx - 120, cy + 80)], fill=(140, 220, 255, 120))
                d.ellipse((cx + 10, cy - 10, cx + 70, cy + 50), fill=(230, 245, 255))
    else:                                                    # a floresta de manhã, com você
        horiz = H * 0.62
        explode = cena.get("explode")
        for y in range(0, int(horiz), 8):
            u = y / horiz
            d.rectangle((0, y, W, y + 8), fill=(int(90 + 80 * u), int(130 + 60 * u), int(190 + 30 * u)))
        if cena.get("bola"):                                 # risco de fogo cruzando o céu
            x = W * (1.1 - 1.0 * f_)
            y = H * (0.05 + 0.18 * f_)
            for k in range(14):
                u = k / 14
                xx, yy = x + u * 420, y - u * 160
                rr = 46 * (1 - u) + 6
                d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=(255, int(220 - 120 * u), 80, int(230 * (1 - u))))
            d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=(255, 250, 220))
        if explode:
            ex, ey = W * 0.4, H * 0.22
            rr = 80 + 520 * f_
            for k in range(8):                               # bola de luz com brilho em camadas
                q = 1.8 - k * 0.2
                cor = (255, int(150 + k * 13), int(60 + k * 22), int(40 + k * 22))
                d.ellipse((ex - rr * q, ey - rr * q, ex + rr * q, ey + rr * q), fill=cor)
            d.ellipse((ex - rr * 0.3, ey - rr * 0.3, ex + rr * 0.3, ey + rr * 0.3), fill=(255, 255, 240))
        d.rectangle((0, horiz, W, H), fill=(40, 70, 44))
        vento = cena.get("vento")
        caida = f_ if vento else 0.0
        _floresta_fileira(d, horiz - 10, 150, t, caida=caida * 0.9, n=8, seed=2, cor=(22, 76, 48))
        hx = W * 0.2                                         # a cabana
        sx = math.sin(t * 40) * 8 if vento else 0
        d.rectangle((hx - 110 + sx, horiz - 150, hx + 110 + sx, horiz + 40), fill=(120, 84, 52))
        d.polygon([(hx - 140 + sx, horiz - 150), (hx + 140 + sx, horiz - 150), (hx + sx, horiz - 260)], fill=(90, 60, 38))
        d.rectangle((hx - 30 + sx, horiz - 60, hx + 30 + sx, horiz + 40), fill=(50, 34, 22))
        px = W * 0.62 + (W * 0.12 * f_ if vento else 0)
        if vento and f_ > 0.5:                               # você caiu no chão
            d.rounded_rectangle((px - 130, horiz + 70, px + 110, horiz + 120), radius=24, fill=p["fig"])
            d.ellipse((px + 100, horiz + 60, px + 160, horiz + 120), fill=p["fig"])
        else:
            _pessoa(d, px, horiz + 120, 260, p["fig"], t, "tremendo" if (vento or explode) else "parado", fundo=p["fundo"])
        if vento:
            for k in range(10):
                fase = (t * 1.4 + k / 10) % 1
                y = H * (0.3 + 0.04 * k)
                d.line((W * fase - 200, y, W * fase, y), fill=(255, 220, 160, int(180 * (1 - fase))), width=6)
        if explode and f_ < 0.6:
            d.rectangle((0, 0, W, H), fill=(255, 250, 230, int(160 * (1 - f_ / 0.6))))
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.1 if modo in ("cima", "votar", "noite") else H * 0.36, str(cena["rotulo"]).upper(), p)


QUADROS.update({"tunguska": _tunguska})


# ---------------------------------------------------------------- 2024 YR4 (o asteroide que podia bater na Lua em 2032)
def _webb(d, cx, cy, s):
    """Telescópio James Webb simplificado: espelho de hexágonos dourados sobre o escudo térmico em losango."""
    d.polygon([(cx - s * 1.5, cy + s * 0.9), (cx, cy + s * 0.45), (cx + s * 1.5, cy + s * 0.9), (cx, cy + s * 1.35)], fill=(170, 130, 200), outline=(230, 210, 240))
    for k in range(3):
        y = cy + s * (0.9 - 0.08 * k)
        d.line((cx - s * 1.3 + k * 60, y, cx + s * 1.3 - k * 60, y), fill=(200, 180, 230), width=3)
    hx = s * 0.22
    for q in range(-2, 3):
        for r_ in range(-2, 3):
            if abs(q + r_) > 2:
                continue
            x = cx + hx * 1.5 * q
            y = cy - s * 0.2 + hx * math.sqrt(3) * (r_ + q / 2)
            pts = [(x + hx * 0.95 * math.cos(a), y + hx * 0.95 * math.sin(a)) for a in (i * math.pi / 3 for i in range(6))]
            d.polygon(pts, fill=(240, 186, 60), outline=(150, 100, 20))
    d.line((cx, cy - s * 0.2, cx, cy - s * 1.0), fill=(200, 200, 210), width=6)
    d.ellipse((cx - 14, cy - s * 1.0 - 14, cx + 14, cy - s * 1.0 + 14), fill=(200, 200, 210))


def _yr4(img, cena, t, dur, n, p):
    """O asteroide 2024 YR4. Sem modo: a Lua no espaço e a rocha vindo ("de"/"ate" de 0 a 1 do caminho; "batida": clarão e
    cratera na Lua; "passa": a rocha passa ao lado com a régua "medida"). Modos: "achado" (o observatório no morro do
    Chile, o ponto andando no céu e o círculo achando), "tamanho" (a rocha ao lado de um prédio de 15 andares; "medida"),
    "mira" (a mira sobre a Terra ou a Lua, "alvo": terra | lua, "ate": % contando; "sai": a Terra escapa da mira),
    "data" (folha de calendário virando até "22 DEZ 2032"), "clarao" (você no chão olhando a Lua de noite e o clarão),
    "detritos" (pedaços saindo da Lua na direção da Terra), "webb" (o James Webb olhando a rocha; "acerta": a órbita nova
    aparece). "rotulo" em todos."""
    from .planetas import planeta
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "achado":
        horiz = H * 0.7
        _ceu_noite(d, t, horiz)
        d.polygon([(0, H), (0, horiz + 40), (W * 0.35, horiz - 120), (W * 0.62, horiz - 60), (W, horiz + 20), (W, H)], fill=(40, 30, 34))
        ox, oy = W * 0.4, horiz - 120                      # cúpula do telescópio
        d.rectangle((ox - 120, oy - 20, ox + 120, oy + 90), fill=(220, 224, 232))
        d.pieslice((ox - 130, oy - 140, ox + 130, oy + 120), 180, 360, fill=(236, 238, 244))
        d.polygon([(ox - 18, oy - 135), (ox + 18, oy - 135), (ox + 12, oy - 10), (ox - 12, oy - 10)], fill=(20, 24, 40))
        for k in range(3):
            fase = (t * 0.6 + k / 3) % 1
            d.line((ox, oy - 120, ox + 300 * fase, oy - 120 - 500 * fase), fill=(86, 214, 255, int(120 * (1 - fase))), width=4)
        ax, ay = W * (0.45 + 0.35 * f_), H * (0.3 - 0.12 * f_)
        d.ellipse((ax - 10, ay - 10, ax + 10, ay + 10), fill=(255, 230, 190))
        if f_ > 0.45:
            rr = 70 + 20 * math.sin(t * 6)
            d.ellipse((ax - rr, ay - rr, ax + rr, ay + rr), outline=p["acento"], width=8)
        _centro_texto(d, W * 0.4, horiz + 55, "CHILE", _f(56), p["fig"])
    elif modo == "tamanho":
        _estrelas(d, t, 60)
        chao = H * 0.74
        d.rectangle((0, chao, W, H), fill=(30, 40, 60))
        bx, bw, andar = W * 0.66, 260, 52
        alt = andar * 15
        for k in range(15):                                # prédio de 15 andares acendendo
            y = chao - (k + 1) * andar
            d.rectangle((bx - bw / 2, y, bx + bw / 2, y + andar - 4), fill=(120, 140, 180))
            for j in range(4):
                ac = (k * 4 + j) / 60 < f_ * 1.3
                d.rectangle((bx - bw / 2 + 18 + j * 60, y + 12, bx - bw / 2 + 52 + j * 60, y + 36), fill=(255, 220, 120) if ac else (60, 70, 100))
        rx, ry, rr = W * 0.27, chao - alt / 2, alt / 2 * 0.95
        _rocha(d, rx, ry + math.sin(t * 2) * 8, rr * 0.62, ang=0.3 + t * 0.15)
        mx = W * 0.06
        d.line((mx, chao, mx, chao - alt), fill=p["acento"], width=8)
        for yy in (chao, chao - alt):
            d.line((mx - 20, yy, mx + 20, yy), fill=p["acento"], width=8)
        if cena.get("medida"):
            txt = str(cena["medida"]).upper()
            d.text((mx + 30, chao - alt - 100), txt, font=_f(80), fill=p["acento"])
        _pessoa(d, W * 0.88, chao + 4, 70, p["fig"], t, fundo=p["fundo"])
    elif modo == "mira":
        _estrelas(d, t)
        alvo = cena.get("alvo", "terra")
        cx, cy, R = W / 2, H * 0.38, 260
        sai = cena.get("sai")
        if alvo == "terra":
            ox = cx + (W * 0.75 * f_ if sai else 0)
            _globo(d, ox, cy, R, t)
        else:
            sp = planeta("lua", R, t)
            img.paste(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)), sp)
            d = ImageDraw.Draw(img, "RGBA")
        cor = p["acento"] if not sai else (150, 160, 190)
        rr = R * 1.25 + math.sin(t * 5) * 10
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=cor, width=10)
        d.ellipse((cx - rr * 0.55, cy - rr * 0.55, cx + rr * 0.55, cy + rr * 0.55), outline=cor, width=6)
        for a, b in (((cx - rr - 60, cy), (cx - rr * 0.4, cy)), ((cx + rr * 0.4, cy), (cx + rr + 60, cy)),
                     ((cx, cy - rr - 60), (cx, cy - rr * 0.4)), ((cx, cy + rr * 0.4), (cx, cy + rr + 60))):
            d.line((a, b), fill=cor, width=8)
        if cena.get("ate") is not None:
            v = float(cena["ate"]) * _suave(t / max(0.1, dur * 0.6))
            _centro_texto(d, W / 2, H * 0.635, f"{v:.0f}%", _f(170, True), p["acento"])
            _centro_texto(d, W / 2, H * 0.71, "DE CHANCE", _f(54), p["fig"])
    elif modo == "data":
        _estrelas(d, t, 60)
        cx, cy = W / 2, H * 0.45
        d.rounded_rectangle((cx - 330, cy - 380, cx + 330, cy + 380), radius=40, fill=(245, 245, 250))
        d.rounded_rectangle((cx - 330, cy - 380, cx + 330, cy - 200), radius=40, fill=(220, 40, 50))
        d.rectangle((cx - 330, cy - 240, cx + 330, cy - 200), fill=(220, 40, 50))
        for k in (-200, 200):
            d.rounded_rectangle((cx + k - 18, cy - 420, cx + k + 18, cy - 340), radius=12, fill=(60, 66, 90))
        dia = 1 + int(21 * min(1.0, t / max(0.1, dur * 0.6)))
        _centro_texto(d, cx, cy - 290, "DEZEMBRO", _f(64), (255, 255, 255))
        _centro_texto(d, cx, cy + 20, f"{dia}", _f(280, True), (30, 34, 60) if dia < 22 else p["acento"])
        _centro_texto(d, cx, cy + 260, "2032", _f(90), (30, 34, 60))
        if dia == 22:
            sx, sy = cx + 240, cy - 300
            for k in range(8):
                a = k / 8 * 2 * math.pi + t
                d.line((sx, sy, sx + math.cos(a) * 70, sy + math.sin(a) * 70), fill=p["acento"], width=8)
    elif modo == "clarao":
        horiz = H * 0.62
        _ceu_noite(d, t, horiz)
        lx, ly, R = W * 0.62, H * 0.3, 190
        sp = planeta("lua", R, t)
        img.paste(sp, (int(lx - sp.width / 2), int(ly - sp.height / 2)), sp)
        d = ImageDraw.Draw(img, "RGBA")
        piscar = (t % 1.6) < 0.25 and t > 0.4
        if piscar:
            for k in range(6):
                q = 90 - k * 14
                d.ellipse((lx - 60 - q, ly - 30 - q, lx - 60 + q, ly - 30 + q), fill=(255, 250, 220, 50 + k * 30))
        d.rectangle((0, horiz, W, H), fill=(16, 22, 30))
        _pessoa(d, W * 0.3, horiz + 230, 320, p["fig"], t, fundo=p["fundo"])
        d.line((W * 0.3 + 40, horiz + 10, lx - 220, ly + 220), fill=(255, 255, 255, 40), width=3)
    elif modo == "detritos":
        _estrelas(d, t)
        lx, ly, R = W * 0.5, H * 0.26, 200
        sp = planeta("lua", R, t)
        img.paste(sp, (int(lx - sp.width / 2), int(ly - sp.height / 2)), sp)
        d = ImageDraw.Draw(img, "RGBA")
        _globo(d, W * 0.5, H * 0.95, 360, t)
        rnd = random.Random(4)
        for k in range(28):
            fase = (t * 0.35 + rnd.random()) % 1
            ox = (rnd.random() - 0.5) * 300
            x = lx + ox * (1 - fase) + (rnd.random() - 0.5) * 200 * fase
            y = ly + R * 0.8 + (H * 0.6 - R) * fase
            s = 4 + rnd.random() * 7
            d.line((x, y, x - ox * 0.05, y - 50), fill=(255, 200, 120, int(180 * (1 - fase))), width=3)
            d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 220, 160, int(255 * (1 - fase * 0.7))))
    elif modo == "webb":
        _estrelas(d, t)
        _webb(d, W * 0.32, H * 0.6, 220)
        ax, ay = W * 0.78, H * 0.22
        _rocha(d, ax, ay, 36, ang=t * 0.4)
        for k in range(4):
            fase = (t * 0.6 + k / 4) % 1
            x, y = W * 0.32 + (ax - W * 0.32) * fase, H * 0.6 - 260 + (ay - H * 0.6 + 260) * fase
            d.ellipse((x - 14, y - 14, x + 14, y + 14), outline=(86, 214, 255, int(230 * (1 - fase))), width=5)
        if cena.get("acerta"):                              # a órbita nova: a trilha da rocha passando longe da Lua
            for k in range(int(14 * f_)):
                u = k / 14
                x, y = ax - 60 - u * W * 0.55, ay + 40 + u * H * 0.12
                d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=p["acento"])
    else:
        _estrelas(d, t)
        lx, ly, R = W * 0.4, H * 0.56, 260
        sp = planeta("lua", R, t)
        img.paste(sp, (int(lx - sp.width / 2), int(ly - sp.height / 2)), sp)
        d = ImageDraw.Draw(img, "RGBA")
        de, ate = float(cena.get("de", 0.0)), float(cena.get("ate", 0.7))
        u = de + (ate - de) * f_
        passa = cena.get("passa")
        x0, y0 = W * 1.05, H * 0.08
        x1, y1 = (lx + R * 1.55, ly - R * 0.1) if passa else (lx + R * 0.45, ly - R * 0.5)
        ax, ay = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        for k in range(10, 0, -1):                          # rastro
            q = k / 10
            x, y = ax + (x0 - x1) * 0.06 * k, ay + (y0 - y1) * 0.06 * k
            d.ellipse((x - 30 * (1 - q * 0.6), y - 30 * (1 - q * 0.6), x + 30 * (1 - q * 0.6), y + 30 * (1 - q * 0.6)), fill=(255, 200, 140, int(90 * (1 - q))))
        if not (cena.get("batida") and u > 0.97):
            _rocha(d, ax, ay, 70, ang=t * 0.5)
        if cena.get("batida") and u > 0.97:
            cx_, cy_ = lx + R * 0.45, ly - R * 0.5
            for k in range(7):
                q = 130 - k * 16 + math.sin(t * 20) * 6
                d.ellipse((cx_ - q, cy_ - q, cx_ + q, cy_ + q), fill=(255, 240 - k * 10, 200 - k * 25, 40 + k * 30))
        if passa and cena.get("medida") and u > 0.9:
            mx = (lx + R * 1.0 + x1) / 2
            d.line((lx + R, ly, x1 - 50, ly), fill=p["acento"], width=6)
            _centro_texto(d, W * 0.72, ly + 120, str(cena["medida"]).upper(), _fit(d, str(cena["medida"]).upper(), 64), p["acento"])
        _rotulo_caixa(d, H * 0.86, "LUA", p) if cena.get("nome_lua") else None
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"yr4": _yr4})


# ---------------------------------------------------------------- Via Láctea x Andrômeda
def _seta_simples(d, x0, y0, x1, y1, cor, larg=14):
    a = math.atan2(y1 - y0, x1 - x0)
    d.line((x0, y0, x1 - math.cos(a) * 30, y1 - math.sin(a) * 30), fill=cor, width=larg)
    d.polygon([(x1, y1), (x1 - math.cos(a - 0.5) * 60, y1 - math.sin(a - 0.5) * 60), (x1 - math.cos(a + 0.5) * 60, y1 - math.sin(a + 0.5) * 60)], fill=cor)


def _andromeda(img, cena, t, dur, n, p):
    """Via Láctea e Andrômeda. Sem modo: as duas galáxias, a nossa embaixo com "VOCÊ" e Andrômeda chegando ("de"/"ate"
    de 0 a 1; "batem": as duas se fundem). Modos: "ceu" (você no chão de noite e a manchinha de Andrômeda no céu),
    "distancia" (as duas com a régua entre elas; "medida"), "simulacoes" (grade de futuros possíveis e o contador até
    "ate"), "vizinhas" (Triângulo e a Grande Nuvem de Magalhães puxando; "puxa": triangulo | nuvem | as_duas),
    "moeda" (moeda girando, 50%), "estrelas" (dois campos de estrelas se atravessando sem se tocar) e "votar"
    (cartões BATE x PASSA). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "ceu":
        horiz = H * 0.62
        _ceu_noite(d, t, horiz)
        gx, gy = W * 0.66, H * 0.24
        for k in range(6):
            q = 1 - k / 6
            d.ellipse((gx - 120 * q, gy - 40 * q, gx + 120 * q, gy + 40 * q), fill=(220, 220, 255, 30 + k * 18))
        if f_ > 0.4:
            rr = 170 + 10 * math.sin(t * 5)
            d.ellipse((gx - rr, gy - rr * 0.6, gx + rr, gy + rr * 0.6), outline=p["acento"], width=6)
        d.rectangle((0, horiz, W, H), fill=(14, 20, 28))
        d.polygon([(0, horiz), (W * 0.25, horiz - 50), (W * 0.5, horiz), (W * 0.8, horiz - 70), (W, horiz), (W, horiz + 10), (0, horiz + 10)], fill=(14, 20, 28))
        _pessoa(d, W * 0.3, horiz + 230, 320, p["fig"], t, fundo=p["fundo"])
        d.line((W * 0.3 + 40, horiz + 10, gx - 140, gy + 80), fill=(255, 255, 255, 40), width=3)
    elif modo == "simulacoes":
        _estrelas(d, t, 40)
        cols, rows = 5, 6
        cw, ch = W * 0.84 / cols, H * 0.44 / rows
        x0, y0 = W * 0.08, H * 0.13
        acesas = int(cols * rows * min(1.0, t / max(0.1, dur * 0.7)))
        rnd = random.Random(8)
        for k in range(cols * rows):
            c_, r_ = k % cols, k // cols
            bx, by = x0 + c_ * cw, y0 + r_ * ch
            d.rounded_rectangle((bx + 6, by + 6, bx + cw - 6, by + ch - 6), radius=12, fill=(14, 30, 70), outline=(60, 90, 150), width=2)
            if k >= acesas:
                continue
            bate = rnd.random() < 0.5
            ax_, ay_ = bx + cw * 0.25, by + ch * 0.7
            mx, my = bx + cw * 0.5, by + ch * (0.45 if bate else 0.2)
            ex_, ey_ = bx + cw * 0.75, by + ch * 0.3
            d.line((ax_, ay_, mx, my), fill=(86, 214, 255), width=3)
            d.line((ex_, ey_, mx, my + (0 if bate else 40)), fill=(255, 196, 36), width=3)
            if bate:
                d.ellipse((mx - 10, my - 10, mx + 10, my + 10), fill=(255, 90, 70))
        ate = float(cena.get("ate", 100000))
        v = ate * _suave(t / max(0.1, dur * 0.7))
        _centro_texto(d, W / 2, H * 0.635, f"{v:,.0f}".replace(",", "."), _f(150, True), p["acento"])
        _centro_texto(d, W / 2, H * 0.705, "FUTUROS SIMULADOS", _f(52), p["fig"])
    elif modo == "vizinhas":
        _estrelas(d, t)
        _galaxia(img, W * 0.36, H * 0.52, 230, t, inclina=0.5)
        _galaxia(img, W * 0.68, H * 0.24, 210, t + 7, inclina=0.35, giro=-0.05)
        d = ImageDraw.Draw(img, "RGBA")
        _centro_texto(d, W * 0.36, H * 0.52 + 160, "VIA LÁCTEA", _f(46), p["fig"])
        _centro_texto(d, W * 0.68, H * 0.24 - 120, "ANDRÔMEDA", _f(46), p["fig"])
        puxa = cena.get("puxa", "as_duas")
        tx, ty = W * 0.86, H * 0.39                       # Triângulo (M33), perto de Andrômeda
        for k in range(5):
            q = 1 - k / 5
            d.ellipse((tx - 60 * q, ty - 30 * q, tx + 60 * q, ty + 30 * q), fill=(200, 230, 255, 40 + k * 30))
        _centro_texto(d, tx - 20, ty + 70, "TRIÂNGULO", _f(36), p["acento2"])
        nx, ny = W * 0.14, H * 0.66                       # Grande Nuvem de Magalhães, perto de nós
        for k in range(5):
            q = 1 - k / 5
            d.ellipse((nx - 70 * q, ny - 40 * q, nx + 70 * q, ny + 40 * q), fill=(255, 220, 190, 40 + k * 30))
        _centro_texto(d, nx + 70, ny + 70, "GRANDE NUVEM", _f(36), p["acento"])
        k_ = 0.5 + 0.5 * math.sin(t * 4)
        if puxa in ("triangulo", "as_duas"):
            _seta_simples(d, W * 0.42, H * 0.44, W * 0.42 + (W * 0.2) * (0.6 + 0.4 * k_), H * 0.44 - (H * 0.12) * (0.6 + 0.4 * k_), p["acento2"])
        if puxa in ("nuvem", "as_duas"):
            _seta_simples(d, W * 0.22, H * 0.55, W * 0.22 - W * 0.06 * (0.6 + 0.4 * k_), H * 0.55 + H * 0.06 * (0.6 + 0.4 * k_), p["acento"])
    elif modo == "moeda":
        _estrelas(d, t)
        cx, cy, r = W / 2, H * 0.4, 260
        vira = abs(math.cos(t * 5 * (1 - f_ * 0.7)))
        d.ellipse((cx - r, cy - r * max(0.08, vira), cx + r, cy + r * max(0.08, vira)), fill=(240, 196, 70), outline=(160, 120, 30), width=12)
        if vira > 0.5:
            _centro_texto(d, cx, cy, "50%", _f(int(150 * vira), True), (120, 84, 20))
        _centro_texto(d, W / 2, H * 0.62, "BATE OU PASSA?", _f(70), p["fig"])
    elif modo == "estrelas":
        _estrelas(d, t, 40)
        rnd = random.Random(2)
        for k in range(40):
            x0, y = rnd.random() * W, H * 0.13 + rnd.random() * H * 0.52
            x = (x0 + t * 120) % W
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(150, 210, 255))
        rnd = random.Random(3)
        for k in range(40):
            x0, y = rnd.random() * W, H * 0.13 + rnd.random() * H * 0.52
            x = (x0 - t * 120) % W
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 210, 120))
        _centro_texto(d, W / 2, H * 0.7, "ESPAÇO DE SOBRA", _f(60), p["acento"])
    elif modo == "votar":
        _estrelas(d, t, 60)
        for k, (txt, cor) in enumerate((("BATE", (255, 196, 36)), ("PASSA", (86, 214, 255)))):
            cx = W * (0.28 + 0.44 * k)
            cy = H * 0.45 + math.sin(t * 3 + k * 1.5) * 14
            d.rounded_rectangle((cx - 210, cy - 260, cx + 210, cy + 260), radius=36, fill=(14, 30, 70), outline=cor, width=10)
            _centro_texto(d, cx, cy - 150, str(k + 1), _f(150), cor)
            _centro_texto(d, cx, cy + 150, txt, _f(64), p["fig"])
            if k == 0:
                for j in (-1, 1):
                    d.ellipse((cx + j * 50 - 40, cy - 20 - 25, cx + j * 50 + 40, cy - 20 + 25), fill=(255, 220, 150, 200))
            else:
                d.ellipse((cx - 110, cy - 60, cx - 30, cy - 20), fill=(200, 230, 255, 200))
                d.ellipse((cx + 30, cy + 10, cx + 110, cy + 50), fill=(200, 230, 255, 200))
    else:
        _estrelas(d, t)
        de, ate = float(cena.get("de", 0.0)), float(cena.get("ate", 0.4))
        u = de + (ate - de) * f_
        mx, my = W * 0.4, H * 0.55
        gx, gy = W * 0.76 + (mx - W * 0.76) * u * 0.85, H * 0.2 + (my - H * 0.2) * u * 0.85
        if cena.get("batem"):
            g = 1 + 0.5 * f_
            _galaxia(img, (mx + gx) / 2, (my + gy) / 2, 260 * g, t * 3, inclina=0.5 + 0.2 * f_, giro=0.3)
            _galaxia(img, (mx + gx) / 2, (my + gy) / 2, 220 * g, t * 3 + 9, inclina=0.4, giro=-0.3)
        else:
            _galaxia(img, mx, my, 250, t, inclina=0.5)
            _galaxia(img, gx, gy, 230, t + 7, inclina=0.35, giro=-0.05)
            d = ImageDraw.Draw(img, "RGBA")
            vx, vy = mx + 110, my + 40                    # "VOCÊ" no braço da Via Láctea
            d.ellipse((vx - 10, vy - 10, vx + 10, vy + 10), fill=p["acento"])
            d.line((vx, vy, vx + 80, vy + 110), fill=p["acento"], width=5)
            d.text((vx + 50, vy + 110), "VOCÊ", font=_f(46), fill=p["acento"])
            if modo == "distancia":
                d.line((mx, my, gx, gy), fill=p["acento2"], width=6)
                for x_, y_ in ((mx, my), (gx, gy)):
                    d.ellipse((x_ - 14, y_ - 14, x_ + 14, y_ + 14), fill=p["acento2"])
                if cena.get("medida"):
                    _rotulo_caixa(d, H * 0.69, str(cena["medida"]).upper(), p)
            elif u > 0.1:
                for k in range(3):                         # setas de aproximação
                    fase = (t * 0.8 + k / 3) % 1
                    x = gx - 150 - fase * 140
                    y = gy + 110 + fase * 120
                    c_ = (255, 196, 36, int(230 * (1 - fase)))
                    d.line((x - 40, y + 34, x + 10, y + 50), fill=c_, width=9)
                    d.line((x - 40, y + 34, x - 30, y - 18), fill=c_, width=9)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"andromeda": _andromeda})


# ---------------------------------------------------------------- granizo recorde (Vivian, 2010)
def _pedra_gelo(d, x, y, r, t=0.0, seed=0, derrete=0.0):
    """Pedra de granizo: bola irregular, branca e azulada, com camadas e brilho."""
    rnd = random.Random(seed)
    pts = []
    for k in range(18):
        a = k / 18 * 2 * math.pi
        rr = r * (0.86 + rnd.random() * 0.22) * (1 - 0.12 * derrete)
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=(214, 232, 246))
    for q, c in ((0.72, (196, 220, 240)), (0.45, (226, 240, 252))):     # camadas de gelo
        d.ellipse((x - r * q, y - r * q, x + r * q, y + r * q), outline=c, width=max(2, int(r * 0.06)))
    d.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.15, y - r * 0.3), fill=(255, 255, 255))
    for k in range(3):                                                  # carocinhos
        a = rnd.random() * 2 * math.pi
        d.ellipse((x + math.cos(a) * r * 0.9 - r * 0.18, y + math.sin(a) * r * 0.9 - r * 0.18,
                   x + math.cos(a) * r * 0.9 + r * 0.18, y + math.sin(a) * r * 0.9 + r * 0.18), fill=(214, 232, 246))


def _casa(d, x, chao, s, cor=(150, 100, 80), telhado=(90, 50, 44), luz=True):
    d.rectangle((x - s, chao - s * 1.1, x + s, chao), fill=cor)
    d.polygon([(x - s * 1.2, chao - s * 1.1), (x + s * 1.2, chao - s * 1.1), (x, chao - s * 1.9)], fill=telhado)
    d.rectangle((x - s * 0.25, chao - s * 0.6, x + s * 0.25, chao), fill=(60, 40, 30))
    d.rectangle((x + s * 0.45, chao - s * 0.85, x + s * 0.8, chao - s * 0.5), fill=(255, 220, 120) if luz else (40, 50, 70))


def _granizo(img, cena, t, dur, n, p):
    """O maior granizo já medido nos EUA (Vivian, Dakota do Sul, 2010). Sem modo: o campo com a casa, o carro e você,
    nuvem escura em cima ("chuva": granizo pequeno caindo; "cai": uma pedra enorme despencando e batendo no chão).
    Modos: "nuvem" (a nuvem em corte com o vento subindo e a pedra subindo e descendo; "cresce": ela engorda),
    "buraco" (a pedra no buraco que abriu no chão; "medida"), "congelador" (o freezer aberto com a pedra; "apaga": a
    luz acaba e ela pinga), "medida" (a pedra com a régua; "medida"), "balanca" (a pedra na balança; "medida"),
    "recorde" (a pedra num pedestal com o selo RECORDE) e "votar" (CASA x CARRO). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "nuvem":
        d.rectangle((0, 0, W, H), fill=(26, 34, 54))
        cx = W / 2                                                       # a nuvem de tempestade em corte (bigorna)
        d.polygon([(W * 0.08, H * 0.2), (W * 0.92, H * 0.2), (W * 0.8, H * 0.27), (W * 0.74, H * 0.66),
                   (W * 0.26, H * 0.66), (W * 0.2, H * 0.27)], fill=(70, 82, 108))
        d.polygon([(W * 0.14, H * 0.22), (W * 0.86, H * 0.22), (W * 0.74, H * 0.28), (W * 0.68, H * 0.62),
                   (W * 0.32, H * 0.62), (W * 0.26, H * 0.28)], fill=(92, 104, 132))
        for k in range(9):                                               # topo fofo da nuvem
            x = W * (0.12 + k * 0.095)
            rr = 70 + (k % 3) * 20
            d.ellipse((x - rr, H * 0.2 - rr * 0.8, x + rr, H * 0.2 + rr * 0.5), fill=(70, 82, 108))
        for k in range(5):
            x = W * (0.3 + k * 0.1)
            d.ellipse((x - 80, H * 0.62 - 40, x + 80, H * 0.62 + 60), fill=(70, 82, 108))
        for k in range(5):                                               # setas do vento subindo
            fase = (t * 0.9 + k / 5) % 1
            x = W * (0.36 + k * 0.07)
            y = H * (0.66 - 0.4 * fase)
            c = (255, 196, 36, int(230 * math.sin(fase * math.pi)))
            d.line((x, y + 90, x, y), fill=c, width=10)
            d.polygon([(x - 24, y + 10), (x + 24, y + 10), (x, y - 26)], fill=c)
        sobe = math.sin(t * 2.2)                                         # a pedra sobe e desce lá dentro
        r = 30 + (70 * f_ if cena.get("cresce") else 20)
        _pedra_gelo(d, cx + 150, H * (0.42 + 0.12 * sobe), r, t, seed=3)
        d.rectangle((0, H * 0.66, W, H), fill=(40, 70, 44))
        _pessoa(d, W * 0.2, H * 0.73, 150, p["fig"], t, fundo=p["fundo"])
    elif modo == "buraco":
        d.rectangle((0, 0, W, H * 0.3), fill=(120, 130, 140))
        d.rectangle((0, H * 0.3, W, H), fill=(70, 110, 60))
        for k in range(120):                                             # grama
            rnd = random.Random(k)
            x, y = rnd.random() * W, H * (0.32 + rnd.random() * 0.4)
            d.line((x, y, x + 6, y - 24), fill=(60, 130, 60), width=4)
        cx, cy = W / 2, H * 0.5
        d.ellipse((cx - 260, cy - 110, cx + 260, cy + 110), fill=(90, 64, 40))
        d.ellipse((cx - 220, cy - 80, cx + 220, cy + 90), fill=(60, 42, 28))
        _pedra_gelo(d, cx, cy - 20 - 300 * (1 - _suave(t / 0.6)), 170, t, seed=4)
        if t < 0.9:
            for k in range(10):                                          # terra voando no impacto
                a = math.pi + k / 9 * math.pi
                rr = 200 + 400 * t
                d.ellipse((cx + math.cos(a) * rr - 14, cy + math.sin(a) * rr * 0.5 - 14,
                           cx + math.cos(a) * rr + 14, cy + math.sin(a) * rr * 0.5 + 14), fill=(110, 80, 50))
        if cena.get("medida") and f_ > 0.3:
            y = cy + 150
            d.line((cx - 260, y, cx + 260, y), fill=p["acento"], width=10)
            for x in (cx - 260, cx + 260):
                d.line((x, y - 30, x, y + 30), fill=p["acento"], width=10)
            _rotulo_caixa(d, y + 100, str(cena["medida"]).upper(), p)
    elif modo == "congelador":
        apaga = cena.get("apaga") and f_ > 0.3
        d.rectangle((0, 0, W, H), fill=(20, 24, 34) if apaga else (60, 70, 92))
        fx, fy = W / 2, H * 0.5
        d.rounded_rectangle((fx - 330, fy - 200, fx + 330, fy + 240), radius=30, fill=(230, 234, 240))
        d.rounded_rectangle((fx - 290, fy - 160, fx + 290, fy + 200), radius=20, fill=(150, 190, 220) if not apaga else (60, 74, 90))
        tampa = 0.68 if apaga else 1.0
        d.polygon([(fx - 330, fy - 200), (fx + 330, fy - 200), (fx + 330 - 40 * tampa, fy - 200 - 380 * tampa),
                   (fx - 330 + 40 * tampa, fy - 200 - 380 * tampa)], fill=(240, 242, 246))
        if not apaga:
            d.rectangle((fx - 290, fy - 160, fx + 290, fy - 120), fill=(190, 230, 255, 120))
        r = 120 * (1 - (0.15 * f_ if apaga else 0))
        _pedra_gelo(d, fx, fy + 40, r, t, seed=5, derrete=f_ if apaga else 0)
        if apaga:
            for k in range(5):                                           # gotas pingando
                fase = (t * 1.3 + k / 5) % 1
                x = fx - 80 + k * 40
                y = fy + 40 + r + 200 * fase
                d.ellipse((x - 10, y - 14, x + 10, y + 14), fill=(140, 200, 255, int(255 * (1 - fase))))
            d.rectangle((0, 0, W, H), fill=(0, 0, 10, 90))
            d.ellipse((W / 2 - 40, H * 0.12, W / 2 + 40, H * 0.12 + 80), fill=(60, 60, 70))   # lâmpada apagada
            d.line((W / 2 - 70, H * 0.12 - 10, W / 2 + 70, H * 0.12 + 90), fill=p["acento"], width=10)
            _centro_texto(d, W / 2, H * 0.12 + 150, "SEM LUZ", _f(56), p["acento"])
    elif modo in ("medida", "balanca", "recorde"):
        _estrelas(d, t, 50)
        cx, cy = W / 2, H * 0.44
        if modo == "balanca":
            d.rounded_rectangle((cx - 300, cy + 140, cx + 300, cy + 220), radius=20, fill=(200, 206, 216))
            d.rectangle((cx - 40, cy + 220, cx + 40, cy + 330), fill=(160, 166, 180))
            d.rounded_rectangle((cx - 260, cy + 330, cx + 260, cy + 450), radius=24, fill=(200, 206, 216))
            d.rounded_rectangle((cx - 180, cy + 350, cx + 180, cy + 430), radius=12, fill=(20, 40, 30))
            txt = str(cena.get("medida", "QUASE 1 KG")).upper() if f_ > 0.3 else "..."
            fonte = _fit(d, txt, 56)
            _centro_texto(d, cx, cy + 390, txt, fonte, (120, 255, 140))
            _pedra_gelo(d, cx, cy + 140 - 150 - 200 * (1 - _suave(t / 0.5)), 150, t, seed=6)
        elif modo == "recorde":
            d.polygon([(cx - 220, cy + 330), (cx + 220, cy + 330), (cx + 170, cy + 160), (cx - 170, cy + 160)], fill=(200, 160, 60))
            _pedra_gelo(d, cx, cy, 160 + 8 * math.sin(t * 4), t, seed=7)
            for k in range(12):                                          # brilho em volta
                a = k / 12 * 2 * math.pi + t * 0.6
                d.line((cx + math.cos(a) * 200, cy + math.sin(a) * 200, cx + math.cos(a) * 280, cy + math.sin(a) * 280), fill=(255, 220, 120), width=8)
            s = min(1.0, t / 0.4)
            fonte = _f(int(90 * s) + 10)
            b = d.textbbox((0, 0), "RECORDE", font=fonte)
            d.rounded_rectangle((cx - (b[2] - b[0]) / 2 - 40, H * 0.66 - 70, cx + (b[2] - b[0]) / 2 + 40, H * 0.66 + 70), radius=24, fill=(220, 30, 40))
            _centro_texto(d, cx, H * 0.66, "RECORDE", fonte, (255, 255, 255))
        else:
            _pedra_gelo(d, cx, cy, 200, t, seed=8)
            L = 400 * f_
            y = cy + 260
            d.line((cx - 200, y, cx - 200 + L, y), fill=p["acento"], width=12)
            for k in range(11):
                x = cx - 200 + k * 40
                if x <= cx - 200 + L:
                    d.line((x, y - (30 if k % 5 == 0 else 16), x, y), fill=p["acento"], width=6)
            if f_ > 0.9:
                _rotulo_caixa(d, y + 110, str(cena.get("medida", "20 CM")).upper(), p)
    elif modo == "votar":
        d.rectangle((0, 0, W, H), fill=(40, 46, 62))
        for k in range(40):                                              # granizo caindo atrás
            rnd = random.Random(k)
            x = rnd.random() * W
            y = ((rnd.random() + t * 0.8) % 1) * H
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(220, 236, 250, 160))
        for k, (txt, cor) in enumerate((("CASA", (255, 196, 36)), ("CARRO", (86, 214, 255)))):
            cx = W * (0.28 + 0.44 * k)
            cy = H * 0.45 + math.sin(t * 3 + k * 1.5) * 14
            d.rounded_rectangle((cx - 210, cy - 260, cx + 210, cy + 260), radius=36, fill=(14, 30, 70), outline=cor, width=10)
            _centro_texto(d, cx, cy - 150, str(k + 1), _f(150), cor)
            _centro_texto(d, cx, cy + 180, txt, _f(64), p["fig"])
            if k == 0:
                _casa(d, cx, cy + 90, 70)
            else:
                _carro(d, cx, cy + 80, 220, (200, 60, 50))
    else:                                                                # o campo com a casa, o carro e você
        horiz = H * 0.6
        d.rectangle((0, 0, W, horiz), fill=(56, 64, 84))
        _nuvens_tempestade(d, -60, H * 0.22, t, clarao=0.0)
        d.rectangle((0, horiz, W, H), fill=(60, 96, 54))
        _casa(d, W * 0.2, horiz + 40, 120)
        _carro(d, W * 0.82, horiz + 60, 240, (200, 60, 50))
        _pessoa(d, W * 0.42, horiz + 160, 240, p["fig"], t, "tremendo" if cena.get("cai") else "parado", fundo=p["fundo"])
        if cena.get("chuva") or cena.get("cai"):
            for k in range(60):
                rnd = random.Random(k)
                x = rnd.random() * W
                y = ((rnd.random() + t * 1.2) % 1) * horiz * 1.1
                d.line((x - 6, y - 50, x, y), fill=(200, 220, 240, 110), width=5)
                d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(225, 240, 252, 235))
        if cena.get("cai"):
            y = H * 0.12 + (horiz + 80 - H * 0.12) * _suave(t / max(0.2, dur * 0.55))
            _pedra_gelo(d, W * 0.63, y, 80, t, seed=9)
            if t > dur * 0.55:
                rr = 60 + 300 * min(1.0, (t - dur * 0.55) / 0.6)
                d.ellipse((W * 0.63 - rr, horiz + 80 - rr * 0.25, W * 0.63 + rr, horiz + 80 + rr * 0.25), outline=(255, 255, 255, 180), width=8)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"granizo": _granizo})


# ---------------------------------------------------------------- supervulcão de Yellowstone
def _supervulcao(img, cena, t, dur, n, p):
    """O supervulcão embaixo do parque de Yellowstone. Sem modo: o parque com montanhas, gêiser e você ("incha": o chão
    sobe devagar; "explode": a coluna de cinza subindo). Modos: "tempo" (três explosões gigantes acendendo uma a uma,
    sem datas), "cinzas" (o vulcão visto de cima e a nuvem de cinza se espalhando pela terra), "pilha" (a casa com a
    cinza subindo pela parede; "ate" de 0 a 1 da altura da porta; "medida"), "chance" (uma grade de pontinhos com um só
    aceso; "medida"), "sismo" (o sismógrafo riscando; "medida"), "vigia" (a estação com antena, GPS e a tela de alerta;
    "medida") e "lava" (a lava escorrendo devagar e você andando para longe). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "tempo":
        _estrelas(d, t, 40)
        y = H * 0.5
        d.line((W * 0.08, y, W * 0.92, y), fill=p["apagado"], width=10)
        for k in range(3):
            x = W * (0.2 + k * 0.3)
            on = f_ > k * 0.3
            if on:
                s = _suave((f_ - k * 0.3) / 0.3)
                for j in range(6):                                       # nuvem de cinza em cogumelo
                    rr = (40 + j * 14) * s
                    d.ellipse((x - rr, y - 60 - j * 50 * s - rr, x + rr, y - 60 - j * 50 * s + rr), fill=(120, 110, 104, 230))
                d.polygon([(x - 50, y), (x + 50, y), (x, y - 70)], fill=(255, 120, 30))
            d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=p["acento"] if on else p["apagado"])
            _centro_texto(d, x, y + 110, str(k + 1), _f(110), p["acento"] if on else p["apagado"])
    elif modo == "cinzas":
        d.rectangle((0, 0, W, H), fill=(30, 70, 120))
        d.polygon([(W * 0.02, H * 0.2), (W * 0.5, H * 0.14), (W * 0.98, H * 0.22), (W * 0.96, H * 0.64),
                   (W * 0.6, H * 0.7), (W * 0.1, H * 0.66)], fill=(96, 130, 80))
        vx, vy = W * 0.3, H * 0.38
        for k in range(26):                                              # a mancha de cinza se abrindo para leste
            rnd = random.Random(k)
            a = (rnd.random() - 0.5) * 1.6
            r = (80 + rnd.random() * 520) * f_
            x, y = vx + math.cos(a) * r, vy + math.sin(a) * r * 0.6
            rr = 60 + 90 * (1 - r / 600)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(130, 124, 118, 150))
        d.ellipse((vx - 30, vy - 30, vx + 30, vy + 30), fill=p["acento"])
        d.ellipse((vx - 50, vy - 50, vx + 50, vy + 50), outline=p["acento"], width=6)
    elif modo == "pilha":
        horiz = H * 0.64
        d.rectangle((0, 0, W, horiz), fill=(150, 144, 136))
        for k in range(70):                                              # cinza caindo
            rnd = random.Random(k)
            x = rnd.random() * W
            y = ((rnd.random() + t * 0.5) % 1) * horiz
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(90, 86, 82, 200))
        d.rectangle((0, horiz, W, H), fill=(70, 80, 60))
        _casa(d, W * 0.45, horiz + 20, 240, luz=False)
        ate = float(cena.get("ate", 0.6))
        porta = 240 * 0.6
        nivel = horiz + 20 - porta * ate * f_
        d.rectangle((0, nivel, W, H), fill=(128, 122, 116))
        rx = W * 0.85
        d.line((rx, horiz + 20, rx, horiz + 20 - porta * ate), fill=p["acento"], width=10)
        d.line((rx - 30, nivel, rx + 30, nivel), fill=p["acento"], width=10)
        if cena.get("medida") and f_ > 0.5:
            _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    elif modo == "chance":
        cols, lins = 18, 22
        for i in range(cols):
            for j in range(lins):
                x = W * 0.1 + i * (W * 0.8 / (cols - 1))
                y = H * 0.16 + j * (H * 0.44 / (lins - 1))
                acende = (i, j) == (11, 13) and f_ > 0.4
                r = 16 + (10 * math.sin(t * 6) if acende else 0)
                d.ellipse((x - r, y - r, x + r, y + r), fill=p["acento"] if acende else p["apagado"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.67, str(cena["medida"]).upper(), p)
    elif modo == "sismo":
        d.rectangle((0, 0, W, H), fill=(230, 226, 214))
        y0 = H * 0.42
        pts = []
        for k in range(160):
            x = W * k / 159
            fase = x / W * 9 - t * 3
            amp = 12 + 140 * max(0.0, math.sin(fase * 0.7)) ** 6
            pts.append((x, y0 + math.sin(x * 0.25 + t * 20) * amp))
        d.line(pts, fill=(200, 30, 40), width=5)
        for k in range(5):
            d.line((0, H * (0.24 + k * 0.09), W, H * (0.24 + k * 0.09)), fill=(180, 200, 220), width=2)
        d.polygon([(W * 0.84, y0 - 30), (W * 0.96, y0 - 70), (W * 0.96, y0 + 10)], fill=(60, 60, 70))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    elif modo == "vigia":
        horiz = H * 0.6
        _ceu_noite(d, t, horiz)
        d.rectangle((0, horiz, W, H), fill=(50, 70, 50))
        ax = W * 0.25                                                     # antena / estação de GPS
        d.line((ax, horiz, ax, horiz - 360), fill=(200, 206, 216), width=12)
        d.ellipse((ax - 60, horiz - 420, ax + 60, horiz - 360), fill=(230, 234, 240))
        _ondas_radio(d, ax, horiz - 400, t, p["acento2"], n=3, max_r=260)
        tx, ty = W * 0.64, H * 0.4                                        # a tela com o gráfico
        d.rounded_rectangle((tx - 260, ty - 170, tx + 260, ty + 170), radius=20, fill=(14, 22, 40), outline=p["acento2"], width=8)
        pts = [(tx - 220 + k * 22, ty + 60 - (k / 20) ** 3 * 160 * f_ + math.sin(k + t * 4) * 6) for k in range(21)]
        d.line(pts, fill=p["acento"], width=6)
        if f_ > 0.6 and (t % 0.8) < 0.5:
            d.rounded_rectangle((tx - 230, ty - 150, tx + 230, ty - 80), radius=12, fill=(220, 30, 40))
            _centro_texto(d, tx, ty - 115, "ALERTA", _f(46), (255, 255, 255))
        _pessoa(d, W * 0.62, horiz + 170, 220, p["fig"], t, fundo=p["fundo"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "lava":
        horiz = H * 0.48
        d.rectangle((0, 0, W, horiz), fill=(60, 54, 70))
        d.polygon([(0, horiz), (W * 0.35, H * 0.26), (W * 0.6, horiz)], fill=(50, 40, 40))
        d.rectangle((0, horiz, W, H), fill=(52, 60, 44))
        frente = W * (0.3 + 0.3 * f_)
        pts = [(W * 0.3, H * 0.28)]
        for k in range(12):
            y = horiz + k * 30
            pts.append((frente + math.sin(k * 1.3 + t * 2) * 30 - k * 10, y))
        pts += [(0, horiz + 330), (0, horiz)]
        d.polygon(pts, fill=(200, 60, 20))
        for k in range(8):                                                # crosta escura e brilho
            rnd = random.Random(k)
            x, y = rnd.random() * frente * 0.9, horiz + rnd.random() * 300
            d.ellipse((x - 30, y - 12, x + 30, y + 12), fill=(80, 30, 20))
        d.line(pts[1:-2], fill=(255, 200, 60), width=8)
        _pessoa(d, W * (0.72 + 0.12 * f_), horiz + 340, 240, p["fig"], t, "andando", fundo=p["fundo"])
    else:                                                                 # o parque com o gêiser e você
        horiz = H * 0.58
        explode = cena.get("explode")
        for y in range(0, int(horiz), 8):
            u = y / horiz
            d.rectangle((0, y, W, y + 8), fill=(int(110 + 70 * u), int(150 + 50 * u), int(200 + 20 * u)))
        d.polygon([(0, horiz), (W * 0.2, H * 0.36), (W * 0.42, horiz)], fill=(90, 100, 120))
        d.polygon([(W * 0.3, horiz), (W * 0.62, H * 0.32), (W * 0.95, horiz)], fill=(80, 92, 112))
        d.polygon([(W * 0.55, H * 0.36), (W * 0.62, H * 0.32), (W * 0.69, H * 0.36)], fill=(240, 244, 250))
        if explode:
            for j in range(10):                                           # a coluna de cinza
                s = _suave((f_ - j * 0.06) / 0.4)
                if s <= 0:
                    continue
                y = horiz - j * 90 * s - 60
                rr = (90 + j * 30) * s
                d.ellipse((W * 0.62 - rr, y - rr * 0.7, W * 0.62 + rr, y + rr * 0.7), fill=(110, 104, 100, 235))
        incha = 60 * f_ if cena.get("incha") else 0
        d.polygon([(0, horiz), (W * 0.5, horiz - incha), (W, horiz), (W, H), (0, H)], fill=(78, 104, 64))
        gx, gy = W * 0.3, horiz + 70                                      # o gêiser com a poça azul
        d.ellipse((gx - 130, gy - 30, gx + 130, gy + 40), fill=(220, 160, 70))
        d.ellipse((gx - 90, gy - 18, gx + 90, gy + 26), fill=(60, 180, 210))
        alt = 300 + 80 * math.sin(t * 5)
        for k in range(14):
            u = k / 13
            rr = 24 + 40 * u
            d.ellipse((gx - rr + math.sin(t * 7 + k) * 10, gy - alt * u - rr, gx + rr, gy - alt * u + rr), fill=(240, 244, 250, int(220 - 120 * u)))
        _pessoa(d, W * 0.72, horiz + 230, 240, p["fig"], t, "tremendo" if (explode or incha) else "parado", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.72, H * 0.42, "?", _f(int(180 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"supervulcao": _supervulcao})


# ---------------------------------------------------------------- a Lua se afastando (3,8 cm por ano)
def _cola(img, sp, pos):
    img.paste(sp, pos, sp)


def _lua_foge(img, cena, t, dur, n, p):
    """A Lua se afastando da Terra. Sem modo: a Terra embaixo à esquerda, a Lua indo embora devagar com a seta e a
    órbita tracejada ("pergunta": "?" no meio). Modos: "regua" (a régua com a marca andando; "medida"), "unha" (o dedo
    com a unha crescendo; "medida"), "espelho" (o painel de espelhos no chão da Lua; "medida"), "laser" (o pulso indo
    da Terra à Lua e voltando, com cronômetro), "mares" (a Terra com o bojo da maré puxado pela Lua e a seta de freio),
    "relogio" (o relógio de um dia; "horas": quantas horas tem o dia, ponteiro girando; "medida") e "perto" (a Lua
    gigante no céu, com você no chão). "rotulo" em todos."""
    from .planetas import planeta
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "regua":
        _estrelas(d, t, 60)
        y = H * 0.46
        x0, x1 = W * 0.1, W * 0.9
        d.rounded_rectangle((x0 - 20, y - 70, x1 + 20, y + 40), radius=14, fill=(255, 214, 90))
        for k in range(41):
            x = x0 + (x1 - x0) * k / 40
            d.line((x, y - 70, x, y - 70 + (50 if k % 10 == 0 else 28)), fill=(60, 40, 10), width=5)
        mx = x0 + (x1 - x0) * f_
        d.polygon([(mx - 30, y + 90), (mx + 30, y + 90), (mx, y + 46)], fill=p["acento2"])
        sp = planeta("lua", 90, t)
        _cola(img, sp, (int(mx - sp.width / 2), int(y - 300 - sp.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.62, str(cena["medida"]).upper(), p)
    elif modo == "unha":
        cx, cy = W / 2, H * 0.5
        d.rounded_rectangle((cx - 160, cy - 260, cx + 160, cy + 420), radius=150, fill=(214, 160, 130))   # o dedo
        cresce = 30 + 60 * f_
        d.rounded_rectangle((cx - 110, cy - 230 - cresce, cx + 110, cy + 20), radius=90, fill=(250, 220, 214))
        d.rounded_rectangle((cx - 110, cy - 230 - cresce, cx + 110, cy - 200), radius=60, fill=(255, 250, 248))
        rx = cx + 230
        d.line((rx, cy - 200, rx, cy - 230 - cresce), fill=p["acento"], width=10)
        for y in (cy - 200, cy - 230 - cresce):
            d.line((rx - 26, y, rx + 26, y), fill=p["acento"], width=10)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "espelho":
        horiz = H * 0.56
        _estrelas(d, t, 90)
        sp = planeta("terra", 120, t)
        _cola(img, sp, (int(W * 0.75 - sp.width / 2), int(H * 0.2 - sp.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((0, horiz, W, H), fill=(150, 150, 156))
        for k in range(14):                                               # crateras
            rnd = random.Random(k)
            x, y = rnd.random() * W, horiz + 40 + rnd.random() * H * 0.3
            r = 20 + rnd.random() * 50
            d.ellipse((x - r, y - r * 0.35, x + r, y + r * 0.35), fill=(120, 120, 128))
        px, py = W * 0.42, horiz + 160                                    # o painel de espelhos inclinado
        d.polygon([(px - 200, py), (px + 200, py), (px + 160, py - 220), (px - 160, py - 220)], fill=(60, 64, 80))
        for i in range(8):
            for j in range(5):
                u, v = i / 8, j / 5
                x = px - 180 + 360 * u + 40 * v * (0.5 - u)
                y = py - 20 - 200 * v
                c = 120 + int(100 * abs(math.sin(t * 3 + i + j)))
                d.ellipse((x + 6, y - 32, x + 36, y - 6), fill=(c, c, min(255, c + 60)))
        d.line((px - 150, py, px - 170, py + 60), fill=(200, 200, 210), width=8)
        d.line((px + 150, py, px + 170, py + 60), fill=(200, 200, 210), width=8)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.38, str(cena["medida"]).upper(), p)
    elif modo == "laser":
        _estrelas(d, t, 80)
        tx, ty, mx, my = W * 0.28, H * 0.62, W * 0.72, H * 0.24
        sp = planeta("terra", 150, t)
        _cola(img, sp, (int(tx - sp.width / 2), int(ty - sp.height / 2)))
        sl = planeta("lua", 70, t)
        _cola(img, sl, (int(mx - sl.width / 2), int(my - sl.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        ciclo = (t / max(0.5, dur * 0.8)) % 1
        ida = ciclo < 0.5
        u = ciclo * 2 if ida else 2 - ciclo * 2
        x, y = tx + (mx - tx) * u, ty + (my - ty) * u
        d.line((tx, ty, x, y), fill=(255, 60, 60, 160), width=6)
        d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(255, 80, 80))
        cx, cy = W * 0.74, H * 0.56                                       # cronômetro
        d.ellipse((cx - 110, cy - 110, cx + 110, cy + 110), fill=(14, 30, 70), outline=p["acento"], width=10)
        a = t * 4
        d.line((cx, cy, cx + math.sin(a) * 80, cy - math.cos(a) * 80), fill=p["fig"], width=8)
    elif modo == "mares":
        _estrelas(d, t, 60)
        cx, cy = W * 0.38, H * 0.45
        bojo = 1.0 + 0.12 * (0.6 + 0.4 * math.sin(t * 2))
        d.ellipse((cx - 300 * bojo, cy - 300 / bojo * 0.95, cx + 300 * bojo, cy + 300 / bojo * 0.95), fill=(60, 150, 230, 140))
        sp = planeta("terra", 260, t)
        _cola(img, sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
        sl = planeta("lua", 70, t)
        _cola(img, sl, (int(W * 0.88 - sl.width / 2), int(cy - sl.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(3):                                                # o puxão da Lua
            fase = (t * 0.8 + k / 3) % 1
            x = W * 0.8 - fase * 120
            d.line((x, cy - 40, x - 40, cy, x, cy + 40), fill=(255, 196, 36, int(230 * (1 - fase))), width=10)
        r = 360                                                           # seta curva do giro freando
        d.arc((cx - r, cy - r, cx + r, cy + r), 200, 320, fill=(220, 30, 40), width=14)
        d.polygon([(cx + r * math.cos(math.radians(320)) - 30, cy + r * math.sin(math.radians(320)) - 10),
                   (cx + r * math.cos(math.radians(320)) + 30, cy + r * math.sin(math.radians(320)) + 10),
                   (cx + r * math.cos(math.radians(330)), cy + r * math.sin(math.radians(330)) - 40)], fill=(220, 30, 40))
    elif modo == "relogio":
        _estrelas(d, t, 50)
        cx, cy, r = W / 2, H * 0.42, 300
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(14, 30, 70), outline=p["acento2"], width=14)
        horas = int(cena.get("horas", 24))
        for k in range(horas):
            a = k / horas * 2 * math.pi
            d.line((cx + math.sin(a) * (r - 20), cy - math.cos(a) * (r - 20), cx + math.sin(a) * (r - 55), cy - math.cos(a) * (r - 55)),
                   fill=p["fig"], width=8)
        a = t * 2.5
        d.line((cx, cy, cx + math.sin(a) * (r - 80), cy - math.cos(a) * (r - 80)), fill=p["acento"], width=14)
        d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=p["acento"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "perto":
        horiz = H * 0.66
        _ceu_noite(d, t, horiz)
        R = int(330 + 40 * f_)
        sl = planeta("lua", R, t)
        _cola(img, sl, (int(W / 2 - sl.width / 2), int(H * 0.3 - sl.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((0, horiz, W, H), fill=(60, 44, 40))
        for k in range(6):
            rnd = random.Random(k)
            x = rnd.random() * W
            d.polygon([(x - 120, horiz), (x, horiz - 80 - rnd.random() * 60), (x + 120, horiz)], fill=(80, 56, 48))
        _pessoa(d, W * 0.3, horiz + 180, 240, p["fig"], t, fundo=p["fundo"])
        d.line((W * 0.3 + 26, horiz + 30, W * 0.3 + 100, horiz - 70), fill=p["fig"], width=20)
    else:                                                                 # a Lua indo embora
        _estrelas(d, t, 110)
        tx, ty = W * 0.26, H * 0.6
        sp = planeta("terra", 210, t)
        _cola(img, sp, (int(tx - sp.width / 2), int(ty - sp.height / 2)))
        u = 0.55 + 0.25 * f_
        mx, my = tx + (W * 0.95 - tx) * u, ty + (H * 0.12 - ty) * u
        d = ImageDraw.Draw(img, "RGBA")
        r0 = math.hypot(W * 0.55 * 0.58, H * 0.48 * 0.58)
        d.arc((tx - r0, ty - r0, tx + r0, ty + r0), 250, 360, fill=(255, 255, 255, 90), width=4)
        for k in range(3):                                                # rastro indo embora
            fase = (t * 0.8 + k / 3) % 1
            x, y = tx + (mx - tx) * (0.7 + 0.25 * fase), ty + (my - ty) * (0.7 + 0.25 * fase)
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 196, 36, int(220 * (1 - fase))))
        sl = planeta("lua", 80, t)
        _cola(img, sl, (int(mx - sl.width / 2), int(my - sl.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        _seta_simples(d, mx - 60, my + 160, mx + 30, my + 70, p["acento"], larg=14)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.62, H * 0.5, "?", _f(int(200 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"lua_foge": _lua_foge})


# ---------------------------------------------------------------- Krakatoa (1883): o som mais alto da história
def _vulcao_ilha(d, x, mar, s, t, explode=0.0):
    """Ilha vulcânica no horizonte; "explode" de 0 a 1 solta o clarão e a coluna de cinza."""
    d.polygon([(x - s, mar), (x - s * 0.18, mar - s * 0.55), (x + s * 0.18, mar - s * 0.55), (x + s, mar)], fill=(40, 34, 40))
    if explode <= 0:
        d.ellipse((x - s * 0.1, mar - s * 0.7, x + s * 0.1, mar - s * 0.5), fill=(150, 150, 150, 160))
        return
    for j in range(12):                                                   # coluna de cinza subindo
        u = _suave(explode * 1.3 - j * 0.05)
        if u <= 0:
            continue
        y = mar - s * 0.55 - j * s * 0.32 * u
        rr = s * (0.2 + j * 0.06) * u
        d.ellipse((x - rr, y - rr * 0.75, x + rr, y + rr * 0.75), fill=(100, 92, 90, 235))
    g = int(255 * max(0.0, 1 - explode * 1.6))
    if g > 0:
        d.ellipse((x - s * 1.4, mar - s * 1.6, x + s * 1.4, mar + s * 0.2), fill=(255, 230, 150, int(g * 0.6)))
    d.ellipse((x - s * 0.2, mar - s * 0.7, x + s * 0.2, mar - s * 0.45), fill=(255, 140, 40))


def _anel_som(d, x, y, t, cor, n=4, vel=260, max_r=900, achata=1.0, larg=8):
    for k in range(n):
        r = ((t * vel + k * max_r / n) % max_r)
        a = int(230 * (1 - r / max_r))
        d.ellipse((x - r, y - r * achata, x + r, y + r * achata), outline=cor + (a,), width=larg)


def _krakatoa(img, cena, t, dur, n, p):
    """Krakatoa, 27/08/1883. Sem modo: a praia e o mar com o vulcão no horizonte e você ("explode": clarão, cinza e
    ondas de som chegando; "pergunta"). Modos: "mapa" (o oceano visto de cima: o vulcão, a ilha longe e o som
    atravessando; "medida"), "canhao" (você numa ilha, olhando o horizonte com clarões de canhão imaginários e "?"),
    "navio" (o veleiro balançando com as ondas de som batendo), "volta" (a Terra com o anel de pressão dando a volta;
    "medida"), "barometro" (o mostrador com o ponteiro pulando e cidades acendendo; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(18, 60, 120))
        for k in range(9):                                                # ilhas e costas
            rnd = random.Random(k + 31)
            x, y = rnd.random() * W, H * (0.12 + rnd.random() * 0.55)
            r = 30 + rnd.random() * 70
            d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(70, 120, 80))
        vx, vy = W * 0.8, H * 0.2
        ix, iy = W * 0.16, H * 0.64
        alc = math.hypot(ix - vx, iy - vy) * min(1.0, f_ * 1.15)
        for k in range(5):
            r = alc * (k + 1) / 5
            d.ellipse((vx - r, vy - r, vx + r, vy + r), outline=(255, 196, 36, int(200 - k * 30)), width=7)
        for k in range(24):                                               # linha tracejada até a ilha
            u0, u1 = k / 24, (k + 0.5) / 24
            if u1 > f_:
                break
            d.line((vx + (ix - vx) * u0, vy + (iy - vy) * u0, vx + (ix - vx) * u1, vy + (iy - vy) * u1), fill=p["fig"], width=8)
        d.polygon([(vx - 40, vy + 30), (vx + 40, vy + 30), (vx, vy - 30)], fill=(220, 60, 30))
        d.ellipse((ix - 26, iy - 26, ix + 26, iy + 26), fill=p["acento2"])
        if f_ > 0.9:
            _pessoa(d, ix, iy - 30, 120, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.4, str(cena["medida"]).upper(), p)
    elif modo == "canhao":
        mar = H * 0.5
        for y in range(0, int(mar), 8):
            u = y / mar
            d.rectangle((0, y, W, y + 8), fill=(int(40 + 60 * u), int(60 + 70 * u), int(110 + 60 * u)))
        d.rectangle((0, mar, W, H), fill=(26, 70, 120))
        for k in range(3):                                                # clarões ao longe, no horizonte
            fase = (t * 1.2 + k * 0.37) % 1
            if fase < 0.18:
                x = W * (0.2 + k * 0.3)
                d.ellipse((x - 60, mar - 26, x + 60, mar + 10), fill=(255, 220, 140, int(240 * (1 - fase / 0.18))))
        d.ellipse((-W * 0.2, H * 0.6, W * 1.2, H * 1.1), fill=(214, 190, 130))                    # a ilha
        px = W * 0.42
        d.line((W * 0.78, H * 0.68, W * 0.84, H * 0.42), fill=(90, 60, 40), width=22)              # coqueiro
        for a in range(5):
            ang = -2.6 + a * 0.55 + math.sin(t * 2) * 0.05
            d.line((W * 0.84, H * 0.42, W * 0.84 + math.cos(ang) * 150, H * 0.42 + math.sin(ang) * 80 + 40), fill=(40, 130, 70), width=20)
        _pessoa(d, px, H * 0.7, 260, p["fig"], t, "tremendo", fundo=p["fundo"])
        s = 1 + 0.08 * math.sin(t * 4)
        _centro_texto(d, px + 150, H * 0.46, "?", _f(int(150 * s)), p["acento"])
    elif modo == "navio":
        mar = H * 0.55
        _ceu_noite(d, t, mar)
        d.rectangle((0, mar, W, H), fill=(20, 50, 96))
        _anel_som(d, -W * 0.3, mar - 200, t, (255, 196, 36), n=5, vel=380, max_r=1500, larg=10)
        ang = math.sin(t * 3) * 0.08
        cx, cy = W * 0.55, mar + 20
        def rot(x, y):
            return (cx + (x - cx) * math.cos(ang) - (y - cy) * math.sin(ang), cy + (x - cx) * math.sin(ang) + (y - cy) * math.cos(ang))
        d.polygon([rot(cx - 260, cy - 40), rot(cx + 280, cy - 40), rot(cx + 200, cy + 60), rot(cx - 200, cy + 60)], fill=(110, 60, 40))
        for mx, alt in ((cx - 90, 420), (cx + 100, 360)):
            d.line([rot(mx, cy - 40), rot(mx, cy - 40 - alt)], fill=(80, 50, 30), width=14)
            d.polygon([rot(mx + 8, cy - 60 - alt * 0.9), rot(mx + 8, cy - 90), rot(mx + 150, cy - 110)], fill=(236, 230, 214))
        for k in range(6):                                                # ondas do mar
            y = mar + 120 + k * 60
            d.arc((((t * 80 + k * 90) % W) - 120, y - 20, ((t * 80 + k * 90) % W) + 120, y + 20), 200, 340, fill=(90, 150, 210), width=6)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.2, str(cena["medida"]).upper(), p)
    elif modo == "volta":
        from .planetas import planeta
        _estrelas(d, t, 90)
        cx, cy, R = W / 2, H * 0.42, 320
        sp = planeta("terra", R, t)
        _cola(img, sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(2):                                                # o anel de pressão dando a volta no globo
            ph = (t * 0.55 + k * 0.5) % 1
            yy = cy - R + 2 * R * ph
            hw = math.sqrt(max(0.0, R * R - (yy - cy) ** 2))
            d.ellipse((cx - hw, yy - hw * 0.22, cx + hw, yy + hw * 0.22), outline=(255, 196, 36, 230), width=10)
        for k in range(3):                                                # setas girando
            a = t * 1.5 + k * 2.1
            x, y = cx + math.cos(a) * (R + 70), cy + math.sin(a) * (R + 70) * 0.9
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=p["acento2"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.69, str(cena["medida"]).upper(), p)
    elif modo == "barometro":
        cx, cy, r = W / 2, H * 0.36, 280
        d.ellipse((cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30), fill=(160, 120, 60))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(240, 234, 214))
        for k in range(31):
            a = math.radians(-135 + k * 9)
            l = 50 if k % 5 == 0 else 26
            d.line((cx + math.sin(a) * (r - 20), cy - math.cos(a) * (r - 20), cx + math.sin(a) * (r - 20 - l), cy - math.cos(a) * (r - 20 - l)), fill=(40, 40, 50), width=6)
        pico = max(0.0, math.sin(t * 5)) ** 8
        a = math.radians(-40 + 150 * pico)
        d.line((cx, cy, cx + math.sin(a) * (r - 60), cy - math.cos(a) * (r - 60)), fill=(200, 30, 40), width=14)
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(40, 40, 50))
        acesas = int(50 * f_)                                             # cidades acendendo no mapa
        for k in range(50):
            rnd = random.Random(k + 900)
            x, y = W * (0.08 + rnd.random() * 0.84), H * (0.56 + rnd.random() * 0.15)
            c = p["acento"] if k < acesas else p["apagado"]
            d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=c)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.14, str(cena["medida"]).upper(), p)
    else:                                                                 # a praia com o vulcão no horizonte
        mar = H * 0.5
        explode = f_ if cena.get("explode") else 0.0
        for y in range(0, int(mar), 8):
            u = y / mar
            d.rectangle((0, y, W, y + 8), fill=(int(70 + 120 * u), int(110 + 80 * u), int(170 + 40 * u)))
        d.rectangle((0, mar, W, H), fill=(30, 86, 140))
        _vulcao_ilha(d, W * 0.7, mar, 170, t, explode)
        if explode > 0.3 or cena.get("ondas"):
            _anel_som(d, W * 0.7, mar - 90, t, (255, 255, 255), n=4, vel=300, max_r=1100, achata=0.5)
        d.polygon([(0, H * 0.66), (W, H * 0.62), (W, H), (0, H)], fill=(214, 190, 130))
        _pessoa(d, W * 0.3, H * 0.74, 280, p["fig"], t, "tremendo" if explode else "parado", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.3, H * 0.5, "?", _f(int(180 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"krakatoa": _krakatoa})


# ---------------------------------------------------------------- o lugar mais frio da Terra (-98 °C)
def _termometro(d, cx, top, alt, nivel, p, cor=(86, 214, 255)):
    """Termômetro em pé; "nivel" de 0 a 1 é a altura do líquido."""
    d.rounded_rectangle((cx - 50, top, cx + 50, top + alt), radius=50, fill=(230, 236, 246))
    d.ellipse((cx - 90, top + alt - 60, cx + 90, top + alt + 120), fill=(230, 236, 246))
    d.ellipse((cx - 66, top + alt - 36, cx + 66, top + alt + 96), fill=cor)
    h = (alt - 60) * max(0.03, min(1.0, nivel))
    d.rounded_rectangle((cx - 24, top + alt - h, cx + 24, top + alt + 10), radius=24, fill=cor)
    for k in range(9):
        y = top + 40 + k * (alt - 80) / 8
        d.line((cx + 60, y, cx + 100, y), fill=p["fig"], width=6)


def _frio(img, cena, t, dur, n, p):
    """O planalto da Antártida Oriental. Sem modo: o gelo à noite com você tremendo e soltando vapor ("pergunta").
    Modos: "mapa" (a Antártida vista de cima com o ponto no alto do planalto; "medida"), "altura" (o planalto de
    lado, com o nível do mar e a régua; "medida"), "termometro" (o líquido despencando; "medida"), "satelite" (o
    satélite passando e varrendo o gelo; "medida"), "buraco" (o gelo em corte com o buraco raso e o ar gelado
    descendo e ficando preso; "medida"), "ceu" (céu limpo, ar seco e pouco vento acendendo um a um), "dois" (dois
    termômetros: a estação e o satélite; "itens": [["1983", -89], ["SATÉLITE", -98]]). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    gelo = (214, 230, 246)
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(14, 40, 90))
        cx, cy = W / 2, H * 0.4
        pts = [(cx + r * math.cos(a), cy + r * math.sin(a) * 0.95) for r, a in _antartida_pts(400)]
        d.polygon(pts, fill=gelo)
        d.ellipse((cx - 210, cy - 150, cx + 150, cy + 170), fill=(240, 246, 255))       # o planalto alto
        mx, my = cx + 60, cy - 10
        r = 30 + 14 * math.sin(t * 5)
        d.ellipse((mx - r, my - r, mx + r, my + r), fill=(220, 30, 40))
        d.ellipse((mx - r * 2, my - r * 2, mx + r * 2, my + r * 2), outline=(220, 30, 40), width=6)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "altura":
        _ceu_noite(d, t, H * 0.7)
        mar = H * 0.66
        d.rectangle((0, mar, W, H), fill=(20, 60, 120))
        topo = mar - 620 * f_
        d.polygon([(0, mar), (W * 0.16, topo + 40), (W * 0.5, topo), (W * 0.84, topo + 30), (W, mar)], fill=gelo)
        rx = W * 0.12
        d.line((rx, mar, rx, topo), fill=p["acento"], width=10)
        for y in (mar, topo):
            d.line((rx - 30, y, rx + 30, y), fill=p["acento"], width=10)
        _pessoa(d, W * 0.5, topo + 6, 120, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo == "termometro":
        _estrelas(d, t, 60)
        _termometro(d, W * 0.42, H * 0.14, 760, 0.9 - 0.85 * f_, p)
        for k in range(12):                                               # flocos
            rnd = random.Random(k)
            x, y = rnd.random() * W, ((rnd.random() + t * 0.15) % 1) * H * 0.7
            d.text((x, y), "*", font=_f(60), fill=(230, 240, 255, 200))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "satelite":
        _estrelas(d, t, 90)
        horiz = H * 0.6
        d.ellipse((-W * 0.6, horiz, W * 1.6, horiz + W * 1.4), fill=gelo)
        sx = W * (0.15 + 0.7 * ((t / max(1.0, dur)) % 1))
        sy = H * 0.24
        d.polygon([(sx - 20, sy + 30), (sx + 20, sy + 30), (sx + 200, horiz + 60), (sx - 200, horiz + 60)], fill=(86, 214, 255, 70))
        d.rectangle((sx - 40, sy - 30, sx + 40, sy + 30), fill=(200, 190, 120))
        for s_ in (-1, 1):
            d.rectangle((min(sx + s_ * 60, sx + s_ * 180), sy - 22, max(sx + s_ * 60, sx + s_ * 180), sy + 22), fill=(40, 70, 160), outline=(150, 180, 230), width=4)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.42, str(cena["medida"]).upper(), p)
    elif modo == "buraco":
        _ceu_noite(d, t, H * 0.5)
        sup = H * 0.5
        bx, br, bd = W * 0.5, 300, 170
        d.rectangle((0, sup, W, H), fill=gelo)
        d.chord((bx - br, sup - bd, bx + br, sup + bd), 0, 180, fill=(60, 120, 210))
        for k in range(36):                                               # o ar gelado descendo e ficando preso
            rnd = random.Random(k)
            u = (rnd.random() + t * 0.25) % 1
            x0 = rnd.random() * W
            x = x0 + (bx - x0) * min(1.0, u * 1.4)
            y = sup - 300 + u * 420
            if y > sup:
                y = sup + (y - sup) * 0.4
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(170, 230, 255, 220))
        for s_ in (-1, 1):
            x = bx + s_ * (br + 130)
            d.line((x, sup - 260, x, sup - 80), fill=p["acento2"], width=10)
            d.polygon([(x - 26, sup - 100), (x + 26, sup - 100), (x, sup - 60)], fill=p["acento2"])
        if cena.get("medida"):
            d.line((bx, sup, bx, sup + bd), fill=p["acento"], width=8)
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "ceu":
        _ceu_noite(d, t, H * 0.62)
        d.rectangle((0, H * 0.62, W, H), fill=gelo)
        icones = ["ceu", "seco", "vento"]
        for k, ic in enumerate(icones):
            on = f_ > k * 0.28
            x, y = W * (0.2 + k * 0.3), H * 0.42
            cor = p["acento"] if on else p["apagado"]
            d.ellipse((x - 110, y - 110, x + 110, y + 110), fill=(8, 18, 46, 220), outline=cor, width=10)
            if ic == "ceu":                                               # estrela sem nuvem
                for j in range(5):
                    a = j * 2 * math.pi / 5 - math.pi / 2
                    d.line((x, y, x + math.cos(a) * 60, y + math.sin(a) * 60), fill=cor, width=12)
            elif ic == "seco":                                            # gota cortada
                d.polygon([(x, y - 60), (x - 40, y + 10), (x + 40, y + 10)], fill=cor)
                d.ellipse((x - 40, y - 20, x + 40, y + 50), fill=cor)
                d.line((x - 70, y + 70, x + 70, y - 70), fill=(220, 30, 40), width=14)
            else:                                                         # bandeira murcha
                d.line((x - 40, y - 70, x - 40, y + 70), fill=cor, width=10)
                d.polygon([(x - 40, y - 70), (x - 10, y - 70), (x - 20, y - 10), (x - 40, y - 10)], fill=cor)
    elif modo == "dois":
        _estrelas(d, t, 50)
        itens = cena.get("itens") or [["1983", -89], ["SATÉLITE", -98]]
        for k, (nome, v) in enumerate(itens):
            x = W * (0.3 + k * 0.4)
            nivel = 0.85 - (0.6 + 0.15 * k) * _suave((t - k * 0.4) / max(0.2, dur * 0.5))
            _termometro(d, x - 30, H * 0.2, 640, nivel, p, cor=p["acento2"] if k == 0 else p["acento"])
            _centro_texto(d, x, H * 0.14, str(nome).upper(), _f(52), p["fig"])
            _centro_texto(d, x, H * 0.66, f"{v}°C", _f(70), p["acento2"] if k == 0 else p["acento"])
    else:                                                                 # você no gelo, à noite
        horiz = H * 0.6
        _ceu_noite(d, t, horiz)
        d.polygon([(0, horiz), (W * 0.4, horiz - 30), (W, horiz + 10), (W, H), (0, H)], fill=gelo)
        for k in range(10):
            rnd = random.Random(k + 40)
            x, y = rnd.random() * W, horiz + 40 + rnd.random() * H * 0.35
            d.ellipse((x - 80, y - 8, x + 80, y + 8), fill=(190, 212, 236))
        px, chao = W * 0.5, H * 0.74
        _pessoa(d, px, chao, 300, (60, 70, 100), t, "tremendo", fundo=p["fundo"])
        for k in range(4):                                                # vapor da respiração
            u = (t * 0.7 + k / 4) % 1
            r = 14 + 40 * u
            d.ellipse((px + 50 + u * 90 - r, chao - 260 - u * 60 - r, px + 50 + u * 90 + r, chao - 260 - u * 60 + r), fill=(240, 246, 255, int(180 * (1 - u))))
        for k in range(30):
            rnd = random.Random(k + 70)
            x, y = rnd.random() * W, ((rnd.random() + t * 0.12) % 1) * H * 0.7
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(240, 246, 255, 200))
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.4, "?", _f(int(180 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"frio": _frio})


# ---------------------------------------------------------------- a caverna dos cristais gigantes (Naica, México)
def _cristal(d, x0, y0, x1, y1, larg, cor=(236, 240, 226), alfa=225):
    """Uma viga de cristal: prisma comprido de pontas chanfradas, com um brilho no meio."""
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang) * larg / 2, math.cos(ang) * larg / 2
    ex, ey = math.cos(ang) * larg * 0.6, math.sin(ang) * larg * 0.6
    pts = [(x0 - ex, y0 - ey), (x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 + ex, y1 + ey), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]
    d.polygon(pts, fill=cor + (alfa,))
    d.line(((x0, y0), (x1, y1)), fill=(255, 255, 255, 200), width=max(2, int(larg * 0.12)))
    d.line(pts + [pts[0]], fill=(255, 250, 230, 255), width=3)


def _caverna_cristais(d, t, cresce=1.0, luz=(255, 170, 70)):
    d.rectangle((0, 0, W, H), fill=(70, 40, 26))
    for k in range(12):                                                   # paredes de rocha
        rnd = random.Random(k + 3)
        x, y = rnd.random() * W, rnd.random() * H
        r = 140 + rnd.random() * 200
        d.ellipse((x - r, y - r, x + r, y + r), fill=(90 + int(30 * rnd.random()), 52, 32))
    d.ellipse((W * 0.1, H * 0.15, W * 0.9, H * 0.75), fill=luz + (60,))
    vigas = [(-0.1, 0.25, 0.7, 0.55, 70), (1.1, 0.2, 0.25, 0.62, 80), (0.05, 0.7, 0.9, 0.3, 60), (0.5, -0.05, 0.6, 0.6, 50),
             (0.95, 0.75, 0.2, 0.42, 55), (-0.05, 0.5, 0.45, 0.66, 40), (1.05, 0.48, 0.6, 0.18, 45)]
    for x0, y0, x1, y1, lg in vigas:
        x1c = x0 + (x1 - x0) * cresce
        y1c = y0 + (y1 - y0) * cresce
        _cristal(d, W * x0, H * y0, W * x1c, H * y1c, lg * 1.6)


def _cristais(img, cena, t, dur, n, p):
    """A Caverna dos Cristais (Naica, México). Sem modo: a caverna com as vigas de cristal cruzando e você pequeno
    com a lanterna ("pergunta"). Modos: "corte" (a montanha em corte com a caverna lá embaixo; "magma": o magma bem
    mais fundo; "medida"), "tunel" (a broca abrindo o túnel e a parede rompendo no brilho; "medida"), "escala" (um
    cristal deitado com você do lado e a régua; "medida"), "relogio" (o cronômetro; "medida"), "unha" (o dedo riscando
    o cristal mole) e "agua" (a caverna cheia d'água; "cresce": os cristais crescendo; "inunda": a água subindo;
    "bomba": a bomba parando). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "corte":
        horiz = H * 0.24
        for y in range(0, int(horiz), 8):
            d.rectangle((0, y, W, y + 8), fill=(120, 170, 220))
        d.polygon([(0, horiz), (W * 0.45, H * 0.12), (W, horiz), (W, H), (0, H)], fill=(150, 110, 70))
        for k in range(6):                                                # camadas de rocha
            y = horiz + 120 + k * 150
            d.line((0, y, W, y + 30), fill=(120, 86, 54), width=6)
        cx, cy = W * 0.5, H * 0.46
        d.ellipse((cx - 160, cy - 70, cx + 160, cy + 70), fill=(255, 190, 90))
        for k in range(5):
            a = k * 0.7 - 1.3
            _cristal(d, cx - 120 + k * 60, cy + 50, cx - 120 + k * 60 + math.cos(a) * 90, cy + 50 - abs(math.sin(a)) * 90, 22)
        lx = W * 0.14
        ya, yb = (cy + 70, H * 0.66) if cena.get("magma") else (horiz, cy)
        d.line((lx, ya, lx, yb), fill=p["acento"], width=10)
        for y in (ya, yb):
            d.line((lx - 30, y, lx + 30, y), fill=p["acento"], width=10)
        if cena.get("magma"):
            g = 0.6 + 0.4 * math.sin(t * 3)
            d.ellipse((W * 0.15, H * 0.62, W * 0.85, H * 0.74), fill=(230, int(70 + 50 * g), 20))
            for k in range(4):
                u = (t * 0.5 + k / 4) % 1
                y = H * 0.62 - u * (H * 0.62 - cy - 80)
                d.line((W * (0.35 + k * 0.1), y, W * (0.35 + k * 0.1), y - 50), fill=(255, 140, 40, int(220 * (1 - u))), width=10)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.33, str(cena["medida"]).upper(), p)
    elif modo == "tunel":
        d.rectangle((0, 0, W, H), fill=(80, 56, 40))
        d.ellipse((W * 0.05, H * 0.18, W * 0.95, H * 0.7), fill=(40, 28, 22))
        rompe = f_
        if rompe > 0.45:                                                  # a parede abre e o brilho aparece
            r = 300 * _suave((rompe - 0.45) / 0.5)
            cx, cy = W * 0.62, H * 0.42
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 190, 90))
            for k in range(6):
                a = k * 1.05
                _cristal(d, cx, cy, cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.9, 28)
        bx = W * 0.2 + 120 * min(1.0, f_ * 2)                             # a broca
        d.rounded_rectangle((bx - 220, H * 0.38, bx + 40, H * 0.48), radius=20, fill=(230, 180, 40))
        tre = math.sin(t * 40) * 6
        d.polygon([(bx + 40, H * 0.39 + tre), (bx + 200, H * 0.43 + tre), (bx + 40, H * 0.47 + tre)], fill=(180, 180, 190))
        for k in range(10):
            rnd = random.Random(k + int(t * 10))
            qx, qy = bx + 200 + rnd.random() * 80, H * 0.43 + (rnd.random() - 0.5) * 120
            d.ellipse((qx - 6, qy - 6, qx + 6, qy + 6), fill=(170, 130, 90))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.14, str(cena["medida"]).upper(), p)
    elif modo == "escala":
        _caverna_cristais(d, t, 1.0)
        d.rectangle((0, 0, W, H), fill=(40, 24, 16, 170))
        y = H * 0.5
        x0, x1 = W * 0.06, W * 0.06 + W * 0.88 * f_
        _cristal(d, x0, y, max(x0 + 10, x1), y, 120)
        _pessoa(d, W * 0.16, y - 70, 160, p["fig"], t, fundo=p["fundo"])
        ry = y + 130
        d.line((x0, ry, max(x0 + 10, x1), ry), fill=p["acento"], width=10)
        for x in (x0, max(x0 + 10, x1)):
            d.line((x, ry - 26, x, ry + 26), fill=p["acento"], width=10)
        if cena.get("medida") and f_ > 0.5:
            _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    elif modo == "relogio":
        _caverna_cristais(d, t)
        d.rectangle((0, 0, W, H), fill=(40, 24, 16, 150))
        cx, cy, r = W / 2, H * 0.4, 260
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(14, 30, 70), outline=(220, 30, 40), width=16)
        d.rectangle((cx - 30, cy - r - 70, cx + 30, cy - r), fill=(220, 30, 40))
        d.pieslice((cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30), -90, -90 + 360 * f_, fill=(220, 30, 40, 180))
        a = math.radians(360 * f_)
        d.line((cx, cy, cx + math.sin(a) * (r - 50), cy - math.cos(a) * (r - 50)), fill=p["fig"], width=12)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "unha":
        _caverna_cristais(d, t)
        d.rectangle((0, 0, W, H), fill=(40, 24, 16, 150))
        _cristal(d, W * 0.05, H * 0.5, W * 0.95, H * 0.4, 200)
        u = f_
        x = W * (0.25 + 0.45 * u)
        y = H * 0.5 - (H * 0.1) * (x - W * 0.05) / (W * 0.9) - 10
        d.line((W * 0.25, y + (x - W * 0.25) * 0.11, x, y), fill=(150, 120, 90), width=8)            # o risco
        d.rounded_rectangle((x - 70, y - 380, x + 70, y + 10), radius=70, fill=(214, 160, 130))      # o dedo
        d.rounded_rectangle((x - 50, y - 90, x + 50, y + 10), radius=40, fill=(250, 224, 216))
    elif modo == "agua":
        cresce = 0.35 + 0.65 * f_ if cena.get("cresce") else 1.0
        _caverna_cristais(d, t, cresce)
        nivel = H * (0.95 - 0.95 * f_) if cena.get("inunda") else 0
        if not cena.get("bomba"):
            d.rectangle((0, nivel, W, H), fill=(40, 120, 170, 150))
            for k in range(20):                                           # bolhas
                rnd = random.Random(k)
                bx = rnd.random() * W
                by = H - ((rnd.random() + t * 0.2) % 1) * (H - nivel)
                d.ellipse((bx - 10, by - 10, bx + 10, by + 10), outline=(220, 240, 255, 200), width=4)
        else:
            px, py = W * 0.5, H * 0.45                                    # a bomba parando
            d.rounded_rectangle((px - 200, py - 120, px + 200, py + 120), radius=30, fill=(90, 100, 110))
            gira = t * 8 * max(0.0, 1 - f_ * 1.4)
            for k in range(4):
                a = gira + k * math.pi / 2
                d.line((px, py, px + math.cos(a) * 90, py + math.sin(a) * 90), fill=(230, 234, 240), width=18)
            d.line((px + 200, py, W, py), fill=(90, 100, 110), width=40)
            if f_ > 0.7:
                d.line((px - 160, py - 160, px + 160, py + 160), fill=(220, 30, 40), width=24)
                d.line((px - 160, py + 160, px + 160, py - 160), fill=(220, 30, 40), width=24)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    else:                                                                 # dentro da caverna, com você
        _caverna_cristais(d, t)
        px, chao = W * 0.46, H * 0.72
        d.polygon([(px + 20, chao - 200), (W * 0.9, chao - 340), (W * 0.9, chao - 80)], fill=(255, 250, 200, 70))
        d.ellipse((px - 200, chao - 30, px + 200, chao + 30), fill=(30, 18, 12, 160))
        _pessoa(d, px, chao, 260, p["fig"], t, "parado", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.34, "?", _f(int(180 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"cristais": _cristais})


# ---------------------------------------------------------------- Voyager 1 a um dia-luz (18/11/2026)
def _sonda(d, x, y, s, t=0.0, cor=(236, 238, 244)):
    """A Voyager: antena parabólica grande virada para a esquerda (para a Terra), corpo, braço comprido e o gerador."""
    d.line((x + s * 0.1, y, x + s * 1.6, y - s * 0.5), fill=(170, 176, 190), width=max(3, int(s * 0.04)))      # magnetômetro
    d.line((x + s * 0.1, y + s * 0.1, x + s * 0.8, y + s * 0.6), fill=(170, 176, 190), width=max(4, int(s * 0.07)))
    d.rectangle((x + s * 0.7, y + s * 0.5, x + s * 0.95, y + s * 0.75), fill=(120, 90, 60))                   # gerador
    d.rectangle((x - s * 0.05, y - s * 0.18, x + s * 0.3, y + s * 0.2), fill=(200, 170, 90))                  # corpo dourado
    d.ellipse((x - s * 0.5, y - s * 0.6, x - s * 0.1, y + s * 0.6), fill=cor)                                 # a antena
    d.ellipse((x - s * 0.42, y - s * 0.45, x - s * 0.18, y + s * 0.45), fill=(200, 206, 220))
    d.line((x - s * 0.3, y, x - s * 0.7, y), fill=cor, width=max(3, int(s * 0.04)))
    b = int(140 + 100 * abs(math.sin(t * 3)))
    d.ellipse((x + s * 0.08, y - s * 0.06, x + s * 0.2, y + s * 0.06), fill=(b, 40, 40))


def _terra_bolinha(d, x, y, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(40, 110, 210))
    d.ellipse((x - r * 0.5, y - r * 0.6, x + r * 0.2, y + r * 0.1), fill=(60, 170, 90))
    d.ellipse((x + r * 0.1, y + r * 0.1, x + r * 0.6, y + r * 0.6), fill=(60, 170, 90))


def _disco_ouro(d, cx, cy, r, t):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 170, 60), outline=(255, 220, 120), width=10)
    for k in range(1, 9):
        rr = r * k / 9
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(180, 136, 40), width=3)
    a = t * 1.4                                                   # o brilho girando
    d.line((cx + math.cos(a) * r * 0.2, cy + math.sin(a) * r * 0.2, cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95), fill=(255, 245, 200), width=14)
    d.ellipse((cx - r * 0.16, cy - r * 0.16, cx + r * 0.16, cy + r * 0.16), fill=(120, 90, 30))


def _voyager(img, cena, t, dur, n, p):
    """A Voyager 1 a um dia-luz. Sem modo: a Terra pequena embaixo à esquerda e a sonda longe, em cima à direita, com a
    onda indo e voltando ("pergunta": "?"). Modos: "lancamento" (o foguete subindo; "medida"), "data" (folha de
    calendário até "18 NOV 2026"), "luz" (o raio de luz saindo da Terra até a sonda e o relógio contando até "ate"
    horas), "comando" (a antena na Terra mandando a ordem; "volta": a resposta voltando; "medida"), "chip" (o chip de
    memória piscando; "medida"), "disco" (o disco de ouro girando; "pergunta"), "estrela" (a sonda indo para uma
    estrela vermelha bem longe) e "antena" (a antena gigante ouvindo um sinal que vai sumindo; "medida"). "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "lancamento":
        _ceu_noite(d, t, H * 0.75)
        d.rectangle((0, H * 0.75, W, H), fill=(40, 50, 70))
        y = H * 0.62 - H * 0.28 * f_
        x = W * 0.5
        for k in range(26):                                       # fumaça
            rnd = random.Random(k)
            u = rnd.random()
            yy = y + 260 + u * (H * 0.75 - y - 200)
            rr = 40 + u * 120
            xx = x + (rnd.random() - 0.5) * (60 + u * 300)
            d.ellipse((xx - rr, yy - rr * 0.7, xx + rr, yy + rr * 0.7), fill=(200, 200, 210, 150))
        d.polygon([(x - 40, y + 230), (x, y + 300 + 40 * abs(math.sin(t * 20))), (x + 40, y + 230)], fill=(255, 170, 40))
        d.rectangle((x - 45, y - 120, x + 45, y + 230), fill=(240, 240, 246))
        d.polygon([(x - 45, y - 120), (x, y - 230), (x + 45, y - 120)], fill=(220, 40, 50))
        for s_ in (-1, 1):
            d.polygon([(x + s_ * 45, y + 140), (x + s_ * 100, y + 230), (x + s_ * 45, y + 230)], fill=(220, 40, 50))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "data":
        _estrelas(d, t, 80)
        cx, cy = W / 2, H * 0.4
        d.rounded_rectangle((cx - 300, cy - 300, cx + 300, cy + 320), radius=30, fill=(245, 247, 252))
        d.rounded_rectangle((cx - 300, cy - 300, cx + 300, cy - 160), radius=30, fill=p["acento"])
        d.rectangle((cx - 300, cy - 200, cx + 300, cy - 160), fill=p["acento"])
        _centro_texto(d, cx, cy - 230, "NOV 2026", _f(76), (20, 24, 40))
        dia = 1 + int(17 * _suave(t / max(0.1, dur * 0.6)))
        _centro_texto(d, cx, cy + 80, str(dia), _f(280, True), (20, 24, 40) if dia < 18 else (220, 30, 40))
        if dia == 18:
            d.ellipse((cx - 210, cy - 100, cx + 210, cy + 260), outline=(220, 30, 40), width=12)
    elif modo == "luz":
        _estrelas(d, t, 120)
        tx, ty = W * 0.15, H * 0.6
        sx, sy = W * 0.84, H * 0.2
        _terra_bolinha(d, tx, ty, 70)
        _sonda(d, sx, sy, 160, t)
        u = f_
        lx, ly = tx + (sx - tx - 60) * u, ty + (sy - ty) * u
        d.line((tx, ty, lx, ly), fill=(255, 236, 140, 200), width=8)
        d.ellipse((lx - 26, ly - 26, lx + 26, ly + 26), fill=(255, 250, 210))
        horas = int(round(float(cena.get("ate", 24)) * u))
        rx, ry, rr = W * 0.5, H * 0.5, 120                       # o relógio
        d.ellipse((rx - rr, ry - rr, rx + rr, ry + rr), fill=(8, 18, 46, 230), outline=p["acento"], width=10)
        a = -math.pi / 2 + u * 2 * math.pi * 2
        d.line((rx, ry, rx + math.cos(a) * rr * 0.75, ry + math.sin(a) * rr * 0.75), fill=p["fig"], width=10)
        _centro_texto(d, rx, ry + rr + 70, f"{horas} HORAS", _f(72, True), p["acento"])
    elif modo == "comando":
        _estrelas(d, t, 100)
        volta = bool(cena.get("volta"))
        ax, ay = W * 0.2, H * 0.6
        d.rectangle((ax - 14, ay, ax + 14, ay + 160), fill=(170, 176, 190))
        d.chord((ax - 150, ay - 150, ax + 150, ay + 40), 0, 180, fill=(230, 234, 242))
        d.line((ax, ay - 55, ax + 40, ay - 150), fill=(200, 204, 214), width=8)
        sx, sy = W * 0.78, H * 0.24
        _sonda(d, sx, sy, 150, t)
        u = f_
        if volta:
            u = 1 - u
        wx, wy = ax + (sx - ax) * u, ay - 60 + (sy - ay + 60) * u
        cor = p["acento2"] if not volta else p["acento"]
        for k in range(3):
            r = 30 + k * 34
            d.arc((wx - r, wy - r, wx + r, wy + r), 0, 360, fill=cor, width=8)
        _centro_texto(d, wx, wy - 150, "OI?" if not volta else "OI!", _f(70), cor)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    elif modo == "chip":
        _estrelas(d, t, 50)
        cx, cy = W / 2, H * 0.4
        d.rounded_rectangle((cx - 230, cy - 230, cx + 230, cy + 230), radius=24, fill=(30, 40, 60), outline=p["acento2"], width=8)
        for k in range(8):
            o = -200 + k * 57
            for s_ in (-1, 1):
                d.rectangle((cx + o - 10, cy + s_ * 230, cx + o + 10, cy + s_ * 290), fill=(200, 200, 210)) if s_ > 0 else d.rectangle((cx + o - 10, cy - 290, cx + o + 10, cy - 230), fill=(200, 200, 210))
                d.rectangle((cx + 230, cy + o - 10, cx + 290, cy + o + 10), fill=(200, 200, 210)) if s_ > 0 else d.rectangle((cx - 290, cy + o - 10, cx - 230, cy + o + 10), fill=(200, 200, 210))
        for i in range(6):
            for j in range(6):
                on = (i * 7 + j * 3 + int(t * 6)) % 4 == 0
                x, y = cx - 150 + i * 60, cy - 150 + j * 60
                d.rectangle((x, y, x + 40, y + 40), fill=p["acento"] if on else (60, 74, 100))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.62, str(cena["medida"]).upper(), p)
    elif modo == "disco":
        _estrelas(d, t, 90)
        _disco_ouro(d, W / 2, H * 0.4, 300, t)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.13 + 60, "?", _f(int(170 * s)), p["acento"])
    elif modo == "estrela":
        _estrelas(d, t, 140)
        ex, ey = W * 0.82, H * 0.2
        _brilho_estrela(d, ex, ey, 34, (255, 110, 80), t)
        u = 0.12 + 0.25 * f_
        sx, sy = W * 0.12 + (ex - W * 0.12) * u, H * 0.6 + (ey - H * 0.6) * u
        for k in range(14):                                       # o caminho pontilhado
            v = k / 14
            x, y = W * 0.12 + (ex - W * 0.12) * v, H * 0.6 + (ey - H * 0.6) * v
            if v > u:
                d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 196, 36, 160))
        _sonda(d, sx, sy, 150, t)
    elif modo == "antena":
        _ceu_noite(d, t, H * 0.72)
        d.rectangle((0, H * 0.72, W, H), fill=(30, 40, 60))
        ax, ay = W * 0.42, H * 0.5
        d.polygon([(ax - 60, H * 0.72), (ax - 20, ay + 40), (ax + 20, ay + 40), (ax + 60, H * 0.72)], fill=(150, 156, 170))
        d.chord((ax - 280, ay - 300, ax + 280, ay + 60), 0, 180, fill=(236, 238, 244))
        d.line((ax, ay - 120, ax + 30, ay - 300), fill=(200, 204, 214), width=8)
        forca = 1 - f_ if cena.get("apaga") else 1.0
        sx, sy = W * 0.86, H * 0.16
        for k in range(4):                                        # o sinal fraco chegando
            u = (t * 0.5 + k / 4) % 1
            x, y = sx + (ax + 30 - sx) * u, sy + (ay - 300 - sy) * u
            d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(86, 214, 255, int(230 * forca)))
        d.ellipse((sx - 8, sy - 8, sx + 8, sy + 8), fill=(255, 255, 255, int(255 * max(0.2, forca))))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    else:
        _estrelas(d, t, 140)
        tx, ty = W * 0.22, H * 0.58
        sx, sy = W * 0.74, H * 0.24
        _terra_bolinha(d, tx, ty, 130)
        _sonda(d, sx, sy, 190, t)
        for k in range(10):                                       # a distância pontilhada
            v = (k + 0.5) / 10
            x, y = tx + (sx - tx) * v, ty + (sy - ty) * v
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(120, 140, 190))
        if cena.get("onda", True):
            u = (t * 0.35) % 1
            ida = int(t * 0.35) % 2 == 0
            v = u if ida else 1 - u
            x, y = tx + (sx - tx) * v, ty + (sy - ty) * v
            cor = p["acento2"] if ida else p["acento"]
            for k in range(3):
                r = 26 + k * 30
                d.arc((x - r, y - r, x + r, y + r), 0, 360, fill=cor, width=6)
        _pessoa(d, tx + 20, ty - 120, 110, p["fig"], t, "parado", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.3, "?", _f(int(170 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"voyager": _voyager})


# ---------------------------------------------------------------- araponga-da-amazônia (o pássaro mais barulhento)
def _araponga_ave(d, x, y, s, t=0.0, olha=1, grita=0.0, cor=(246, 246, 250), femea=False):
    """Araponga pousada: corpo branco, cabeça, bico largo e a barbela preta pendurada. "olha" 1 = para a direita,
    -1 = de costas (para a esquerda). "grita" de 0 a 1 abre o bico. A fêmea é verde e sem barbela."""
    if femea:
        cor = (120, 160, 70)
    d.ellipse((x - s * 0.5, y - s * 0.35, x + s * 0.5, y + s * 0.45), fill=cor)                      # corpo
    d.polygon([(x - olha * s * 0.4, y + s * 0.1), (x - olha * s * 0.95, y + s * 0.45), (x - olha * s * 0.75, y + s * 0.55)], fill=cor)  # rabo
    hx, hy = x + olha * s * 0.35, y - s * 0.45
    d.ellipse((hx - s * 0.28, hy - s * 0.26, hx + s * 0.28, hy + s * 0.26), fill=cor)
    d.ellipse((hx + olha * s * 0.05 - s * 0.05, hy - s * 0.1, hx + olha * s * 0.05 + s * 0.05, hy), fill=(20, 20, 24))
    bx = hx + olha * s * 0.26
    ab = s * 0.22 * grita
    d.polygon([(bx, hy - s * 0.06 - ab * 0.4), (bx + olha * s * 0.28, hy - ab * 0.6), (bx, hy + s * 0.04)], fill=(40, 40, 46))
    d.polygon([(bx, hy + s * 0.04), (bx + olha * s * 0.26, hy + s * 0.06 + ab * 0.6), (bx, hy + s * 0.1 + ab * 0.3)], fill=(40, 40, 46))
    if not femea:                                                 # a barbela preta, balançando
        bal = math.sin(t * 5) * s * 0.06
        d.line((bx, hy + s * 0.08, bx + olha * s * 0.05 + bal, hy + s * 0.55), fill=(30, 30, 34), width=max(4, int(s * 0.07)))
    for k in (-0.12, 0.12):
        d.line((x + k * s, y + s * 0.42, x + k * s, y + s * 0.58), fill=(60, 60, 66), width=max(3, int(s * 0.04)))


def _galho(d, y, x0=0, x1=None, cor=(90, 60, 40)):
    x1 = W if x1 is None else x1
    d.rounded_rectangle((x0, y, x1, y + 34), radius=17, fill=cor)
    for k in range(5):
        x = x0 + (x1 - x0) * (k + 0.5) / 5
        d.ellipse((x - 50, y - 60, x + 50, y - 10), fill=(40, 120, 70))


def _mata_fundo(d, t):
    d.rectangle((0, 0, W, H), fill=(18, 60, 48))
    for k in range(9):
        rnd = random.Random(k + 300)
        x = rnd.random() * W
        r = 160 + rnd.random() * 160
        y = rnd.random() * H * 0.7
        d.ellipse((x - r, y - r, x + r, y + r), fill=(24 + k * 3, 84 + k * 4, 60))


def _araponga(img, cena, t, dur, n, p):
    """A araponga-da-amazônia. Sem modo: a ave num galho gritando para você, com anéis de som ("grita"; "pergunta").
    Modos: "montanha" (as montanhas com mata e o ponto pulsando; "medida"), "tamanho" (a araponga ao lado de um pombo,
    do mesmo tamanho), "medidor" (o aparelho de som com o número subindo; "medida"), "britadeira" (a britadeira
    tremendo de um lado e a ave gritando mais alto do outro), "casal" (macho e fêmea no galho com a régua; "vira": ele
    de costas; "grita": ele gira e grita; "foge": a fêmea voa; "medida") e "barriga" (a ave em raio-X com os músculos
    da barriga em vermelho). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "montanha":
        d.rectangle((0, 0, W, H), fill=(120, 180, 230))
        for k, (cx, alt, cor) in enumerate(((W * 0.2, 0.32, (50, 110, 80)), (W * 0.65, 0.22, (40, 96, 70)), (W * 1.0, 0.36, (34, 84, 60)))):
            d.polygon([(cx - W * 0.6, H * 0.72), (cx, H * alt), (cx + W * 0.6, H * 0.72)], fill=cor)
        d.rectangle((0, H * 0.7, W, H), fill=(26, 76, 50))
        for k in range(40):
            rnd = random.Random(k)
            x, y = rnd.random() * W, H * (0.5 + rnd.random() * 0.25)
            d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=(30, 110 + int(rnd.random() * 40), 60))
        mx, my = W * 0.62, H * 0.36
        r = 28 + 12 * math.sin(t * 5)
        d.ellipse((mx - r, my - r, mx + r, my + r), fill=(220, 30, 40))
        d.ellipse((mx - r * 2, my - r * 2, mx + r * 2, my + r * 2), outline=(220, 30, 40), width=6)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo == "tamanho":
        _mata_fundo(d, t)
        _galho(d, H * 0.52)
        _araponga_ave(d, W * 0.3, H * 0.52 - 150, 260, t, olha=1, grita=0.3 + 0.3 * math.sin(t * 6))
        px, py, s = W * 0.72, H * 0.52 - 150, 260                     # o pombo cinza
        d.ellipse((px - s * 0.5, py - s * 0.35, px + s * 0.5, py + s * 0.45), fill=(140, 146, 160))
        d.ellipse((px - s * 0.6, py - s * 0.75, px - s * 0.06, py - s * 0.2), fill=(120, 126, 140))
        d.polygon([(px - s * 0.6, py - s * 0.5), (px - s * 0.8, py - s * 0.45), (px - s * 0.6, py - s * 0.4)], fill=(60, 60, 66))
        d.ellipse((px - s * 0.42, py - s * 0.6, px - s * 0.34, py - s * 0.52), fill=(240, 120, 40))
        d.line((W * 0.12, H * 0.32, W * 0.88, H * 0.32), fill=p["acento"], width=8)
        _centro_texto(d, W / 2, H * 0.27, "=", _f(120), p["acento"])
    elif modo == "medidor":
        _mata_fundo(d, t)
        _galho(d, H * 0.3, x0=W * 0.4)
        _araponga_ave(d, W * 0.72, H * 0.3 - 150, 220, t, olha=-1, grita=0.5 + 0.5 * abs(math.sin(t * 4)))
        _anel_som(d, W * 0.55, H * 0.2, t, (255, 196, 36), n=4, vel=300, max_r=600, larg=8)
        cx, cy = W * 0.32, H * 0.48                                     # o aparelho
        d.rounded_rectangle((cx - 170, cy - 160, cx + 170, cy + 220), radius=30, fill=(30, 34, 44), outline=(200, 204, 214), width=6)
        d.rectangle((cx - 130, cy - 120, cx + 130, cy + 10), fill=(140, 220, 160))
        for k in range(8):                                              # barras do volume subindo (sem número)
            on = k < int(8 * (0.3 + 0.7 * abs(math.sin(t * 3))))
            d.rectangle((cx - 115 + k * 30, cy - 20 - k * 11, cx - 95 + k * 30, cy - 10), fill=(220, 40, 50) if on and k > 5 else ((20, 80, 40) if on else (110, 170, 130)))
        d.ellipse((cx - 60, cy + 70, cx + 60, cy + 190), fill=(80, 84, 96))
        d.line((cx, cy - 160, cx + 60, cy - 260), fill=(200, 204, 214), width=14)
        d.ellipse((cx + 40, cy - 300, cx + 110, cy - 230), fill=(60, 64, 76))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    elif modo == "britadeira":
        d.rectangle((0, 0, W, H), fill=(30, 36, 52))
        d.rectangle((0, H * 0.66, W, H), fill=(90, 90, 96))
        tr = math.sin(t * 60) * 8
        bx, by = W * 0.25 + tr, H * 0.4
        d.rectangle((bx - 40, by - 200, bx + 40, by + 120), fill=(240, 196, 40))
        d.rectangle((bx - 140, by - 220, bx + 140, by - 180), fill=(60, 60, 66))
        d.rectangle((bx - 12, by + 120, bx + 12, H * 0.66), fill=(180, 180, 190))
        _anel_som(d, bx, by, t, (150, 150, 160), n=3, vel=200, max_r=260, larg=6)
        _galho(d, H * 0.42, x0=W * 0.55)
        _araponga_ave(d, W * 0.76, H * 0.42 - 150, 230, t, olha=-1, grita=0.6 + 0.4 * abs(math.sin(t * 4)))
        _anel_som(d, W * 0.62, H * 0.3, t, (255, 196, 36), n=5, vel=360, max_r=700, larg=10)
    elif modo == "casal":
        _mata_fundo(d, t)
        _galho(d, H * 0.5)
        mx, fx = W * 0.68, W * 0.26
        vira, grita, foge = cena.get("vira"), cena.get("grita"), cena.get("foge")
        olha = 1 if vira else -1
        g = 0.0
        if grita:
            g = 0.6 + 0.4 * abs(math.sin(t * 5))
            olha = -1 if t > dur * 0.25 else 1
        _araponga_ave(d, mx, H * 0.5 - 150, 240, t, olha=olha, grita=g)
        if grita and olha == -1:
            _anel_som(d, mx - 220, H * 0.5 - 260, t, (255, 196, 36), n=5, vel=380, max_r=700, larg=10)
        fy = H * 0.5 - 140
        if foge:
            u = f_
            fy -= u * H * 0.3
            fxx = fx - u * W * 0.25
            for s_ in (-1, 1):                                           # asas batendo
                a = math.sin(t * 18) * 0.6
                d.polygon([(fxx, fy), (fxx + s_ * 150, fy - 60 - a * 80), (fxx + s_ * 120, fy + 20)], fill=(110, 150, 64))
            _araponga_ave(d, fxx, fy, 200, t, olha=-1, femea=True)
        else:
            _araponga_ave(d, fx, fy, 200, t, olha=1, femea=True)
        if cena.get("medida"):
            y = H * 0.6
            d.line((fx, y, mx, y), fill=p["acento"], width=8)
            for x in (fx, mx):
                d.line((x, y - 24, x, y + 24), fill=p["acento"], width=8)
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    elif modo == "barriga":
        d.rectangle((0, 0, W, H), fill=(10, 20, 40))
        cx, cy, s = W / 2, H * 0.42, 560
        _araponga_ave(d, cx, cy, s, t, olha=1, cor=(70, 110, 160))
        for k in range(6):                                              # costelas e os músculos da barriga
            y = cy - s * 0.1 + k * s * 0.07
            meia = s * 0.38 * math.sqrt(max(0.05, 1 - ((y - cy - s * 0.05) / (s * 0.42)) ** 2))
            d.line((cx - meia, y, cx + meia, y), fill=(230, 236, 250), width=8)
        pulsa = 0.5 + 0.5 * math.sin(t * 6)
        for k in range(4):
            y = cy + s * 0.1 + k * s * 0.07
            d.rounded_rectangle((cx - s * 0.22, y, cx + s * 0.22, y + s * 0.05), radius=12, fill=(220, 40, 50, int(150 + 100 * pulsa)))
    else:                                                                # a ave gritando para você
        _mata_fundo(d, t)
        _galho(d, H * 0.36, x0=W * 0.3)
        g = 0.5 + 0.5 * abs(math.sin(t * 4)) if cena.get("grita", True) else 0.1
        _araponga_ave(d, W * 0.7, H * 0.36 - 160, 280, t, olha=-1, grita=g)
        if cena.get("grita", True):
            _anel_som(d, W * 0.5, H * 0.26, t, (255, 196, 36), n=5, vel=380, max_r=900, larg=10)
        px, chao = W * 0.24, H * 0.7
        _pessoa(d, px, chao, 340, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.24, H * 0.42, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"araponga": _araponga})


# ---------------------------------------------------------------- o chão mais quente (deserto de Lut, Irã)
def _sol_forte(d, x, y, r, t):
    for k in range(12):
        a = k * math.pi / 6 + t * 0.3
        d.line((x + math.cos(a) * r * 1.2, y + math.sin(a) * r * 1.2, x + math.cos(a) * r * 1.7, y + math.sin(a) * r * 1.7), fill=(255, 210, 80), width=12)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 220, 90))


def _pedrinhas(d, y0, y1, seed=3, n=160, esc=1.0):
    for k in range(n):
        rnd = random.Random(k + seed)
        x, y = rnd.random() * W, y0 + rnd.random() * (y1 - y0)
        r = (10 + rnd.random() * 22) * esc * (0.6 + 0.6 * (y - y0) / max(1, y1 - y0))
        c = 34 + int(rnd.random() * 30)
        d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(c, c - 6, c - 10))


def _ondas_calor(d, y0, y1, t):
    for k in range(7):
        y = y0 + (y1 - y0) * k / 7
        pts = [(x, y + math.sin(x / 60 + t * 5 + k) * 10) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(255, 200, 140, 60), width=4)


def _quente(img, cena, t, dur, n, p):
    """O chão mais quente medido por satélite (deserto de Lut, Irã). Sem modo: o deserto de pedrinhas escuras com o sol
    forte, o ar tremendo e você em pé ("pergunta"). Modos: "mapa" (a Terra girando com o ponto vermelho no Irã;
    "medida"), "satelite" (o satélite passando e o chão ficando colorido de calor; "medida"), "termometro" (o termômetro
    subindo, vermelho; "medida"), "anos" (7 cartões de 2003 a 2009 e os 5 do Lut acendendo), "pedras" (as pedrinhas de
    perto com os raios do sol entrando e quase nenhum voltando) e "chao_ar" (você no deserto com um termômetro no chão
    e outro na altura da cabeça; "chao" e "ar": os textos de cada um, o do ar só aparece se vier). "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "mapa":
        _estrelas(d, t, 90)
        cx, cy, r = W / 2, H * 0.4, 330
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(40, 100, 190))
        d.polygon([(cx - 120, cy - 220), (cx + 160, cy - 260), (cx + 260, cy - 60), (cx + 140, cy + 140), (cx - 60, cy + 60), (cx - 220, cy - 40)], fill=(200, 160, 100))
        d.polygon([(cx - 260, cy + 40), (cx - 80, cy + 120), (cx - 120, cy + 280), (cx - 220, cy + 220)], fill=(190, 150, 90))
        mx, my = cx + 60, cy - 70
        rr = 26 + 12 * math.sin(t * 5)
        d.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(220, 30, 40))
        d.ellipse((mx - rr * 2, my - rr * 2, mx + rr * 2, my + rr * 2), outline=(220, 30, 40), width=6)
        _centro_texto(d, mx, my - 110, "IRÃ", _f(64), p["fig"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    elif modo == "satelite":
        _estrelas(d, t, 80)
        horiz = H * 0.56
        d.ellipse((-W * 0.6, horiz, W * 1.6, horiz + W * 1.4), fill=(190, 150, 100))
        sx = W * (0.15 + 0.7 * f_)
        sy = H * 0.24
        for k in range(16):                                        # o chão "esquentando" por onde passou
            x = W * k / 16
            if x < sx:
                q = 0.5 + 0.5 * math.sin(k * 1.7)
                d.rectangle((x, horiz + 40 + 30 * abs(math.sin(k)), x + W / 16, horiz + 160), fill=(255, int(80 + 120 * q), 40, 160))
        d.polygon([(sx - 20, sy + 30), (sx + 20, sy + 30), (sx + 180, horiz + 60), (sx - 180, horiz + 60)], fill=(255, 196, 36, 60))
        d.rectangle((sx - 40, sy - 30, sx + 40, sy + 30), fill=(200, 190, 120))
        for s_ in (-1, 1):
            d.rectangle((min(sx + s_ * 60, sx + s_ * 180), sy - 22, max(sx + s_ * 60, sx + s_ * 180), sy + 22), fill=(40, 70, 160), outline=(150, 180, 230), width=4)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.44, str(cena["medida"]).upper(), p)
    elif modo == "termometro":
        d.rectangle((0, 0, W, H), fill=(60, 30, 30))
        _sol_forte(d, W * 0.78, H * 0.2, 80, t)
        _ondas_calor(d, H * 0.3, H * 0.65, t)
        _termometro(d, W * 0.4, H * 0.14, 760, 0.1 + 0.85 * f_, p, cor=(230, 40, 40))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "anos":
        d.rectangle((0, 0, W, H), fill=(40, 24, 24))
        lut = {2004, 2005, 2006, 2007, 2009}
        for k, ano in enumerate(range(2003, 2010)):
            col, lin = k % 3, k // 3
            x, y = W * (0.2 + col * 0.3), H * (0.22 + lin * 0.15)
            if k == 6:
                x = W * 0.5
            on = ano in lut and f_ > (k / 7) * 0.9
            d.rounded_rectangle((x - 140, y - 90, x + 140, y + 90), radius=20, fill=(220, 60, 40) if on else (70, 60, 70))
            _centro_texto(d, x, y - 30, str(ano), _f(56, True), p["fig"])
            _centro_texto(d, x, y + 40, "LUT" if ano in lut and on else ("—" if ano not in lut else ""), _f(44), (255, 230, 160))
    elif modo == "pedras":
        d.rectangle((0, 0, W, H), fill=(130, 90, 60))
        _sol_forte(d, W * 0.2, H * 0.14, 70, t)
        sup = H * 0.4
        d.rectangle((0, sup, W, H), fill=(70, 56, 46))
        _pedrinhas(d, sup, H * 0.7, n=90, esc=2.4)
        for k in range(7):                                         # raios entrando
            x0 = W * (0.2 + k * 0.1)
            u = (t * 0.8 + k * 0.13) % 1
            xa, ya = W * 0.2 + (x0 + 200 - W * 0.2) * u, H * 0.14 + (sup + 60 - H * 0.14) * u
            d.line((W * 0.2 + (x0 + 200 - W * 0.2) * max(0, u - 0.25), H * 0.14 + (sup + 60 - H * 0.14) * max(0, u - 0.25), xa, ya), fill=(255, 220, 90), width=10)
        u = (t * 0.8) % 1                                          # um só voltando, fraco
        d.line((W * 0.8, sup, W * 0.8 + 120 * u, sup - 300 * u), fill=(255, 220, 90, 90), width=6)
        _ondas_calor(d, sup - 100, sup + 200, t)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    elif modo == "chao_ar":
        d.rectangle((0, 0, W, H), fill=(150, 100, 60))
        _sol_forte(d, W * 0.82, H * 0.16, 70, t)
        sup = H * 0.6
        d.rectangle((0, sup, W, H), fill=(80, 64, 50))
        _pedrinhas(d, sup, H, n=80)
        _ondas_calor(d, sup - 200, sup + 40, t)
        _pessoa(d, W * 0.2, sup + 30, 440, p["fig"], t, "parado", fundo=p["fundo"])
        x = W * 0.5
        def caixa(cx, cy, nome, valor, cor):
            d.rounded_rectangle((cx - 150, cy - 90, cx + 150, cy + 90), radius=24, fill=(8, 18, 46, 220))
            _centro_texto(d, cx, cy - 40, nome, _f(48), p["fig"])
            _centro_texto(d, cx, cy + 34, valor, _f(60, True), cor)
        if cena.get("ar"):
            _termometro(d, x, H * 0.2, 300, 0.2 + 0.4 * f_, p, cor=(255, 170, 40))
            caixa(W * 0.78, H * 0.27, "AR", str(cena["ar"]).upper(), (255, 196, 36))
        _termometro(d, x, sup - 260, 220, 0.2 + 0.8 * _suave(t / max(0.1, dur * 0.6)), p, cor=(230, 40, 40))
        if cena.get("chao"):
            caixa(W * 0.78, sup - 160, "CHÃO", str(cena["chao"]).upper(), (255, 90, 70))
    else:                                                          # você no deserto, ao sol
        d.rectangle((0, 0, W, H), fill=(170, 110, 60))
        _sol_forte(d, W * 0.74, H * 0.18, 90, t)
        sup = H * 0.52
        d.rectangle((0, sup, W, H), fill=(76, 60, 48))
        _pedrinhas(d, sup, H * 0.95, n=160)
        _ondas_calor(d, sup - 260, sup + 100, t)
        px, chao = W * 0.4, H * 0.7
        _pessoa(d, px, chao, 360, p["fig"], t, "tremendo", fundo=p["fundo"])
        for k in range(3):                                         # suor/vapor subindo do chão
            u = (t * 0.6 + k / 3) % 1
            x = px - 60 + k * 60
            d.ellipse((x - 10, chao - 10 - u * 120, x + 10, chao + 10 - u * 120), fill=(255, 220, 180, int(200 * (1 - u))))
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, px + 200, H * 0.4, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"quente": _quente})


# ---------------------------------------------------------------- Vredefort (a maior cratera da Terra)
def _chao_nu(d, sup, t, cor=(120, 84, 60)):
    """Chão de rocha nua, sem uma planta (há 2 bilhões de anos não havia árvores)."""
    d.rectangle((0, sup, W, H), fill=cor)
    for k in range(26):
        rnd = random.Random(k + 900)
        x, y = rnd.random() * W, sup + 30 + rnd.random() * (H - sup)
        r = 20 + rnd.random() * 50
        c = tuple(max(0, v - 30 + int(rnd.random() * 20)) for v in cor)
        d.ellipse((x - r, y - r * 0.4, x + r, y + r * 0.4), fill=c)
    for k in range(3):                                             # morros pelados no horizonte
        cx = W * (0.15 + k * 0.38)
        d.polygon([(cx - 260, sup + 2), (cx, sup - 120 - k * 30), (cx + 260, sup + 2)], fill=tuple(max(0, v - 25) for v in cor))


def _bola_fogo(d, x, y, r, t, ang=-2.3, cauda=9):
    """Rocha em brasa caindo com rastro (ang = direção de onde ela vem)."""
    for k in range(cauda, 0, -1):
        f = k / cauda
        cx, cy = x + math.cos(ang) * r * 0.9 * k, y + math.sin(ang) * r * 0.9 * k
        rr = r * (1 - 0.6 * f)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, int(230 - 150 * f), int(120 - 100 * f), int(220 * (1 - f) + 20)))
    _rocha(d, x, y, r * 0.85, ang=t * 0.6, cor=(140, 90, 70))
    d.ellipse((x - r * 1.15, y - r * 1.15, x + r * 1.15, y + r * 1.15), outline=(255, 160, 60, 150), width=max(4, int(r * 0.12)))


def _cratera(img, cena, t, dur, n, p):
    """Vredefort, a maior cratera da Terra. Sem modo: o chão pelado de 2 bilhões de anos atrás, a rocha em brasa vindo
    e você olhando ("batida": clarão no fim; "pergunta"). Modos: "mapa" (o sul da África com o ponto vermelho;
    "medida"), "tamanho" (duas rochas lado a lado, a dos dinossauros e a de Vredefort, quase o dobro; sem números),
    "vazio" (o chão sem árvores, com poeira e você), "clarao" (o impacto: clarão e anel de choque correndo pelo chão),
    "lista" (dezenas de crateras pequenas e o anel enorme acendendo; "medida"), "hoje" (vista de cima: o anel original
    some e sobra o arco de morros menor; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(30, 90, 160))
        af = [(W * 0.18, H * 0.1), (W * 0.62, H * 0.08), (W * 0.82, H * 0.22), (W * 0.9, H * 0.3), (W * 0.78, H * 0.42),
              (W * 0.72, H * 0.55), (W * 0.6, H * 0.66), (W * 0.42, H * 0.68), (W * 0.36, H * 0.56), (W * 0.3, H * 0.36),
              (W * 0.08, H * 0.26)]
        d.polygon(af, fill=(196, 160, 100))
        d.polygon([(W * 0.86, H * 0.5), (W * 0.92, H * 0.46), (W * 0.9, H * 0.6), (W * 0.84, H * 0.62)], fill=(186, 150, 92))
        mx, my = W * 0.55, H * 0.6
        rr = 24 + 10 * math.sin(t * 5)
        d.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(220, 30, 40))
        d.ellipse((mx - rr * 2.2, my - rr * 2.2, mx + rr * 2.2, my + rr * 2.2), outline=(220, 30, 40), width=6)
        _centro_texto(d, W * 0.5, H * 0.3, "ÁFRICA", _f(96), (120, 84, 50))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.5, str(cena["medida"]).upper(), p)
    elif modo == "tamanho":
        _estrelas(d, t, 90)
        u1 = _suave(t / max(0.1, dur * 0.35))
        u2 = _suave((t - dur * 0.25) / max(0.1, dur * 0.45))
        r1, r2 = 120 * u1, 230 * u2
        if r1 > 4:
            _rocha(d, W * 0.24, H * 0.42, r1, ang=t * 0.4, cor=(130, 118, 104))
            _centro_texto(d, W * 0.24, H * 0.62, "DINOSSAUROS", _f(52), p["fig"])
        if r2 > 4:
            _rocha(d, W * 0.66, H * 0.42, r2, ang=-t * 0.3, cor=(150, 100, 80))
            _centro_texto(d, W * 0.66, H * 0.66, "VREDEFORT", _f(60), p["acento"])
        if u2 > 0.9:
            _centro_texto(d, W * 0.45, H * 0.42, "×2", _f(110), p["acento"])
    elif modo == "vazio":
        d.rectangle((0, 0, W, H), fill=(150, 110, 90))
        sup = H * 0.58
        _chao_nu(d, sup, t)
        for k in range(9):                                         # poeira correndo
            u = (t * 0.25 + k / 9) % 1
            y = sup - 40 - (k % 3) * 70
            d.ellipse((W * u * 1.3 - 200, y - 26, W * u * 1.3, y + 26), fill=(200, 160, 120, 70))
        _pessoa(d, W * 0.5, H * 0.72, 380, p["fig"], t, "parado", fundo=p["fundo"])
        for s_ in (-1, 1):                                         # um "X" onde deveria ter árvore
            x = W * (0.5 + s_ * 0.3)
            y = sup - 120
            d.line((x - 50, y - 50, x + 50, y + 50), fill=(220, 30, 40), width=14)
            d.line((x - 50, y + 50, x + 50, y - 50), fill=(220, 30, 40), width=14)
    elif modo == "clarao":
        d.rectangle((0, 0, W, H), fill=(120, 60, 40))
        sup = H * 0.6
        _chao_nu(d, sup, t, cor=(100, 70, 50))
        cx = W * 0.5
        u = _suave(t / max(0.1, dur * 0.7))
        for k, a in enumerate((60, 110, 190)):
            rr = (300 + 700 * u) * (1 - k * 0.25)
            d.ellipse((cx - rr, sup - rr * 0.9, cx + rr, sup + rr * 0.9), fill=(255, 200 - k * 40, 120 - k * 40, a))
        rr = 200 + 900 * u
        d.ellipse((cx - rr, sup - rr * 0.18, cx + rr, sup + rr * 0.18), outline=(255, 240, 200), width=18)
        for k in range(14):                                        # pedras voando
            rnd = random.Random(k + 40)
            a = math.pi * (1.05 + rnd.random() * 0.9)
            dist = (200 + rnd.random() * 600) * u
            x, y = cx + math.cos(a) * dist, sup + math.sin(a) * dist * 1.2
            r = 10 + rnd.random() * 22
            d.ellipse((x - r, y - r, x + r, y + r), fill=(60, 40, 30))
    elif modo == "lista":
        d.rectangle((0, 0, W, H), fill=(110, 90, 70))
        for k in range(60):                                        # crateras pequenas
            rnd = random.Random(k + 7)
            x, y = W * (0.05 + rnd.random() * 0.9), H * (0.14 + rnd.random() * 0.58)
            r = 10 + rnd.random() * 26
            d.ellipse((x - r, y - r, x + r, y + r), fill=(80, 62, 48), outline=(160, 136, 110), width=4)
        cx, cy = W / 2, H * 0.44
        rr = 380 * _suave(t / max(0.1, dur * 0.6))
        if rr > 5:
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(70, 50, 40, 200), outline=p["acento"], width=16)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.44, str(cena["medida"]).upper(), p)
    elif modo == "hoje":
        d.rectangle((0, 0, W, H), fill=(120, 140, 80))
        for k in range(30):
            rnd = random.Random(k + 70)
            x, y = rnd.random() * W, H * (0.1 + rnd.random() * 0.65)
            r = 60 + rnd.random() * 90
            d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(110 + int(rnd.random() * 30), 128, 70))
        cx, cy = W / 2, H * 0.44
        apaga = 1 - f_
        R0 = 480
        d.ellipse((cx - R0, cy - R0, cx + R0, cy + R0), outline=(220, 30, 40, int(255 * max(0.25, apaga))), width=12)
        R1 = 290                                                   # o arco de morros que sobrou
        for k in range(26):
            a = math.pi * (0.75 + 1.5 * k / 25)
            x, y = cx + math.cos(a) * R1, cy + math.sin(a) * R1
            hh = 36 * _suave(f_ * 1.5 - k / 50)
            if hh > 2:
                d.polygon([(x - 34, y + 14), (x, y - hh), (x + 34, y + 14)], fill=(90, 80, 60))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.44, str(cena["medida"]).upper(), p)
    else:                                                          # a rocha vindo e você no chão pelado
        d.rectangle((0, 0, W, H), fill=(170, 100, 70))
        sup = H * 0.6
        _chao_nu(d, sup, t)
        u = _suave(t / max(0.1, dur * 0.9))
        bx, by = W * (0.92 - 0.3 * u), H * (0.08 + 0.26 * u)
        _bola_fogo(d, bx, by, 60 + 90 * u, t)
        _pessoa(d, W * 0.24, H * 0.72, 360, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("batida") and t > dur * 0.8:
            a = int(255 * min(1, (t - dur * 0.8) / max(0.05, dur * 0.15)))
            d.rectangle((0, 0, W, H), fill=(255, 240, 210, a))
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.24, H * 0.4, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"cratera": _cratera})


# ---------------------------------------------------------------- falcão-peregrino (o animal mais rápido)
def _falcao_ave(d, x, y, s, t=0.0, pose="pousado", olha=1):
    """Falcão-peregrino: costas cinza-azuladas, peito claro listrado, capuz preto com a 'costeleta', olho com anel
    amarelo e bico curvo. pose: pousado | voo (asas abertas, batendo) | mergulho (gota de cabeça para baixo)."""
    cinza, escuro, peito, amarelo = (92, 104, 124), (34, 38, 48), (236, 228, 210), (250, 196, 40)
    if pose == "mergulho":                                         # gota apontando para baixo, asas coladas
        d.polygon([(x, y + s * 0.9), (x - s * 0.32, y - s * 0.1), (x - s * 0.2, y - s * 0.7), (x, y - s * 0.95),
                   (x + s * 0.2, y - s * 0.7), (x + s * 0.32, y - s * 0.1)], fill=cinza)
        d.polygon([(x - s * 0.12, y - s * 0.2), (x, y + s * 0.5), (x + s * 0.12, y - s * 0.2)], fill=peito)
        d.ellipse((x - s * 0.2, y + s * 0.45, x + s * 0.2, y + s * 0.85), fill=escuro)
        d.polygon([(x - s * 0.06, y + s * 0.82), (x, y + s * 1.0), (x + s * 0.06, y + s * 0.82)], fill=amarelo)
        for s_ in (-1, 1):
            d.polygon([(x + s_ * s * 0.25, y - s * 0.2), (x + s_ * s * 0.42, y - s * 0.95), (x + s_ * s * 0.12, y - s * 0.6)], fill=escuro)
        return
    if pose == "voo":
        bat = math.sin(t * 9) * s * 0.35
        for k, c in ((0, (60, 66, 82)), (1, escuro)):            # asas pontudas batendo (a de trás mais clara)
            dx = -s * 0.15 if k == 0 else s * 0.05
            d.polygon([(x - s * 0.25 + dx, y - s * 0.05), (x + s * 0.25 + dx, y - s * 0.05),
                       (x - s * 0.2 + dx, y - s * 0.55 - bat), (x - s * 0.75 + dx, y - s * 0.95 - bat * 1.4)], fill=c)
    d.ellipse((x - s * 0.45, y - s * 0.32, x + s * 0.45, y + s * 0.42), fill=cinza)        # corpo
    d.ellipse((x - s * 0.1 + olha * s * 0.1, y - s * 0.2, x + s * 0.3 + olha * s * 0.1, y + s * 0.4), fill=peito)
    for k in range(4):                                             # listras do peito
        yy = y + s * (0.0 + k * 0.08)
        d.line((x + olha * s * 0.02, yy, x + olha * s * 0.28, yy), fill=(120, 120, 130), width=max(2, int(s * 0.025)))
    d.polygon([(x - olha * s * 0.35, y + s * 0.1), (x - olha * s * 0.9, y + s * 0.5), (x - olha * s * 0.7, y + s * 0.62)], fill=cinza)
    hx, hy = x + olha * s * 0.32, y - s * 0.42
    d.ellipse((hx - s * 0.26, hy - s * 0.24, hx + s * 0.26, hy + s * 0.24), fill=escuro)    # capuz preto
    d.ellipse((hx - s * 0.04 + olha * s * 0.06, hy + s * 0.02, hx + s * 0.18 + olha * s * 0.06, hy + s * 0.26), fill=peito)
    ex_ = hx + olha * s * 0.08
    d.ellipse((ex_ - s * 0.08, hy - s * 0.12, ex_ + s * 0.08, hy + s * 0.04), fill=amarelo)
    d.ellipse((ex_ - s * 0.045, hy - s * 0.085, ex_ + s * 0.045, hy + s * 0.005), fill=(10, 10, 12))
    bx = hx + olha * s * 0.24
    d.polygon([(bx, hy - s * 0.04), (bx + olha * s * 0.16, hy + s * 0.02), (bx + olha * s * 0.06, hy + s * 0.14), (bx, hy + s * 0.08)], fill=(60, 64, 76))
    d.ellipse((bx - s * 0.03, hy - s * 0.04, bx + s * 0.05, hy + s * 0.04), fill=amarelo)
    if pose == "pousado":
        for k in (-0.1, 0.12):
            d.line((x + k * s, y + s * 0.38, x + k * s, y + s * 0.56), fill=amarelo, width=max(4, int(s * 0.05)))


def _riscos(d, x0, y0, x1, y1, t, n=10, cor=(255, 255, 255, 120), larg=6, vert=True):
    for k in range(n):
        rnd = random.Random(k + 11)
        u = (t * 3 + rnd.random()) % 1
        if vert:
            x = x0 + rnd.random() * (x1 - x0)
            y = y1 - (y1 - y0) * u
            d.line((x, y, x, y + 120 + rnd.random() * 120), fill=cor, width=larg)
        else:
            y = y0 + rnd.random() * (y1 - y0)
            x = x1 - (x1 - x0) * u
            d.line((x, y, x + 140 + rnd.random() * 120, y), fill=cor, width=larg)


def _pombo(d, x, y, s, cor=(150, 156, 170)):
    d.ellipse((x - s * 0.5, y - s * 0.3, x + s * 0.5, y + s * 0.35), fill=cor)
    d.ellipse((x + s * 0.25, y - s * 0.55, x + s * 0.65, y - s * 0.15), fill=tuple(v - 20 for v in cor))
    d.polygon([(x + s * 0.64, y - s * 0.38), (x + s * 0.8, y - s * 0.34), (x + s * 0.64, y - s * 0.3)], fill=(60, 60, 66))


def _falcao(img, cena, t, dur, n, p):
    """Falcão-peregrino. Sem modo: você no alto de um prédio e o falcão passando em mergulho com riscos de velocidade
    ("pergunta"). Modos: "pousado" (o falcão grande numa pedra), "continentes" (cartões dos continentes acendendo e a
    Antártida riscada), "reto" (voando de lado, com riscos; "medida"), "mergulho" (de cabeça para baixo, as nuvens
    subindo depressa), "aviao" (o avião lá em cima e o falcão saindo dele, com a régua da altura; "medida"), "chip" (o
    rabo de perto com o chip piscando), "ataque" (o falcão acertando um pombo no ar com o pé; penas voando), "nariz" (a
    cabeça de perto, o ar batendo nas bolinhas da narina e desviando) e "rota" (as Américas com o caminho tracejado e o
    ponto indo e voltando; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    ceu = (120, 176, 230)
    if modo == "pousado":
        d.rectangle((0, 0, W, H), fill=ceu)
        d.polygon([(0, H * 0.58), (W * 0.7, H * 0.52), (W, H * 0.6), (W, H), (0, H)], fill=(110, 100, 92))
        _falcao_ave(d, W * 0.5, H * 0.52 - 300, 520, t, "pousado", olha=1 if math.sin(t * 1.5) > -0.6 else -1)
    elif modo == "continentes":
        d.rectangle((0, 0, W, H), fill=(14, 30, 64))
        nomes = ["AMÉRICAS", "EUROPA", "ÁFRICA", "ÁSIA", "OCEANIA", "ANTÁRTIDA"]
        for k, nome in enumerate(nomes):
            col, lin = k % 2, k // 2
            x, y = W * (0.28 + col * 0.44), H * (0.24 + lin * 0.16)
            on = f_ > k / 6 * 0.85
            ant = nome == "ANTÁRTIDA"
            d.rounded_rectangle((x - 210, y - 70, x + 210, y + 70), radius=22,
                                fill=((60, 64, 80) if ant else ((40, 140, 90) if on else (40, 50, 80))))
            _centro_texto(d, x, y, nome, _fit(d, nome, 52), p["fig"])
            if ant and on:
                d.line((x - 200, y - 60, x + 200, y + 60), fill=(220, 30, 40), width=14)
                d.line((x - 200, y + 60, x + 200, y - 60), fill=(220, 30, 40), width=14)
        _falcao_ave(d, W * 0.5, H * 0.08 + 60, 120, t, "voo")
    elif modo == "reto":
        d.rectangle((0, 0, W, H), fill=ceu)
        for k in range(5):
            u = (t * 0.15 + k / 5) % 1
            x = W * (1.2 - 1.5 * u)
            y = H * (0.2 + 0.12 * (k % 3))
            d.ellipse((x - 140, y - 40, x + 140, y + 40), fill=(245, 248, 252, 200))
        _falcao_ave(d, W * 0.5, H * 0.42, 260, t, "voo", olha=1)
        _riscos(d, 0, H * 0.34, W * 0.3, H * 0.5, t, n=6, vert=False)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    elif modo == "mergulho":
        d.rectangle((0, 0, W, H), fill=ceu)
        for k in range(7):                                         # nuvens passando para cima, rápido
            rnd = random.Random(k + 3)
            u = (t * 1.6 + rnd.random()) % 1
            y = H * (1.1 - 1.3 * u)
            x = rnd.random() * W
            d.ellipse((x - 180, y - 50, x + 180, y + 50), fill=(250, 250, 255, 210))
        _riscos(d, W * 0.25, 0, W * 0.75, H * 0.7, t, n=14, cor=(255, 255, 255, 170), larg=5)
        tr = math.sin(t * 30) * 4
        _falcao_ave(d, W * 0.5 + tr, H * 0.42, 300, t, "mergulho")
    elif modo == "aviao":
        d.rectangle((0, 0, W, H), fill=(100, 160, 220))
        ax = W * (0.75 - 0.3 * f_)
        ay = H * 0.16
        d.rounded_rectangle((ax - 230, ay - 34, ax + 230, ay + 34), radius=34, fill=(240, 242, 248))
        d.polygon([(ax - 40, ay), (ax + 60, ay), (ax - 20, ay + 140)], fill=(200, 206, 218))
        d.polygon([(ax + 170, ay - 30), (ax + 230, ay - 110), (ax + 240, ay - 20)], fill=(200, 206, 218))
        for k in range(4):
            d.ellipse((ax - 160 + k * 60, ay - 14, ax - 136 + k * 60, ay + 10), fill=(90, 140, 200))
        u = _suave((t - dur * 0.2) / max(0.1, dur * 0.7))
        _falcao_ave(d, W * 0.42, H * (0.24 + 0.4 * u), 140, t, "mergulho")
        rx = W * 0.1                                               # régua da altura
        d.line((rx, H * 0.16, rx, H * 0.7), fill=p["fig"], width=8)
        for k in range(9):
            y = H * 0.16 + k * (H * 0.54) / 8
            d.line((rx, y, rx + 40, y), fill=p["fig"], width=6)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.7, str(cena["medida"]).upper(), p)
    elif modo == "chip":
        d.rectangle((0, 0, W, H), fill=(100, 160, 220))
        cx, cy = W * 0.5, H * 0.4
        for k in range(7):                                         # penas do rabo em leque
            a = math.pi / 2 + (k - 3) * 0.12
            d.polygon([(cx, cy - 200), (cx + math.cos(a - 0.06) * 600, cy - 200 + math.sin(a - 0.06) * 600),
                       (cx + math.cos(a + 0.06) * 600, cy - 200 + math.sin(a + 0.06) * 600)], fill=(80 + k * 4, 92, 112))
            d.line((cx, cy - 200, cx + math.cos(a) * 600, cy - 200 + math.sin(a) * 600), fill=(50, 56, 70), width=4)
        d.rounded_rectangle((cx - 90, cy, cx + 90, cy + 110), radius=14, fill=(30, 40, 30), outline=(200, 206, 218), width=6)
        for k in range(4):
            d.line((cx - 60 + k * 40, cy + 110, cx - 60 + k * 40, cy + 140), fill=(200, 206, 218), width=6)
        on = (t % 0.6) < 0.3
        d.ellipse((cx + 40, cy + 20, cx + 70, cy + 50), fill=(60, 230, 90) if on else (20, 80, 30))
        for k in range(3):
            rr = 60 + ((t * 120 + k * 60) % 180)
            d.arc((cx - rr, cy + 55 - rr, cx + rr, cy + 55 + rr), 200, 340, fill=(60, 230, 90, int(220 * (1 - (rr - 60) / 180))), width=8)
    elif modo == "ataque":
        d.rectangle((0, 0, W, H), fill=ceu)
        u = _suave(t / max(0.1, dur * 0.5))
        px_, py_ = W * 0.56, H * 0.5
        fx, fy = W * (0.2 + 0.32 * u), H * (0.05 + 0.4 * u)
        if u < 0.98:
            _pombo(d, px_ + math.sin(t * 3) * 20, py_, 160)
            _falcao_ave(d, fx, fy, 200, t, "mergulho")
        else:
            v = (t - dur * 0.5) / max(0.1, dur * 0.5)
            _pombo(d, px_ + 40, py_ + 200 * v, 160, cor=(130, 134, 150))
            _falcao_ave(d, px_ - 60 + 200 * v, py_ - 80 + 100 * v, 220, t, "voo")
            for k in range(14):                                    # penas voando
                rnd = random.Random(k)
                a = rnd.random() * 2 * math.pi
                dist = 60 + 380 * v * (0.5 + rnd.random())
                x, y = px_ + math.cos(a) * dist, py_ + math.sin(a) * dist * 0.7
                d.ellipse((x - 18, y - 7, x + 18, y + 7), fill=(230, 232, 240, int(255 * (1 - v * 0.6))))
            d.ellipse((px_ - 80, py_ - 80, px_ + 80, py_ + 80), outline=(255, 240, 160, int(255 * max(0, 1 - v * 2))), width=16)
    elif modo == "nariz":
        d.rectangle((0, 0, W, H), fill=(60, 110, 170))
        s0, x0, y0 = 1000, W * 0.12, H * 0.62
        _falcao_ave(d, x0, y0, s0, t * 0.2, "pousado", olha=1)
        nx, ny = x0 + s0 * 0.56 + s0 * 0.03, y0 - s0 * 0.42 - s0 * 0.005   # a narina no bico, com as bolinhas
        d.ellipse((nx - 34, ny - 26, nx + 34, ny + 26), fill=(20, 20, 26), outline=(250, 196, 40), width=8)
        for k in range(3):
            d.ellipse((nx - 22 + k * 15, ny - 7, nx - 12 + k * 15, ny + 3), fill=(250, 196, 40))
        for k in range(6):                                         # o ar batendo e desviando
            u = (t * 1.5 + k / 6) % 1
            y = ny - 90 + k * 30
            x = W * 1.05 - (W * 1.05 - nx - 60) * min(1, u * 1.4)
            d.line((x, y, x + 120, y), fill=(255, 255, 255, 200), width=6)
            if u > 0.7:
                d.line((nx + 60, y, nx + 60 + 120 * (u - 0.7) * 3, y - 120 * (u - 0.7) * 3 * (1 if k < 3 else -1)), fill=(255, 255, 255, 160), width=6)
    elif modo == "rota":
        d.rectangle((0, 0, W, H), fill=(30, 90, 160))
        d.polygon([(W * 0.1, H * 0.1), (W * 0.62, H * 0.08), (W * 0.58, H * 0.2), (W * 0.42, H * 0.3), (W * 0.34, H * 0.36),
                   (W * 0.2, H * 0.3)], fill=(110, 160, 90))
        d.polygon([(W * 0.34, H * 0.36), (W * 0.42, H * 0.38), (W * 0.46, H * 0.42), (W * 0.4, H * 0.42)], fill=(110, 160, 90))
        d.polygon([(W * 0.42, H * 0.42), (W * 0.72, H * 0.46), (W * 0.76, H * 0.54), (W * 0.6, H * 0.64), (W * 0.52, H * 0.72),
                   (W * 0.46, H * 0.62), (W * 0.4, H * 0.5)], fill=(120, 170, 90))
        pts = [(W * (0.36 + 0.24 * math.sin(k / 30 * math.pi * 0.5)), H * (0.14 + 0.46 * k / 30)) for k in range(31)]
        for k in range(0, 30, 2):
            d.line((pts[k], pts[k + 1]), fill=p["acento"], width=10)
        u = (t / max(0.1, dur)) * 2
        u = u if u <= 1 else 2 - u
        i = min(29, int(u * 30))
        _falcao_ave(d, pts[i][0], pts[i][1], 60, t, "voo")
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    else:                                                          # você no alto do prédio e ele passando
        d.rectangle((0, 0, W, H), fill=ceu)
        d.rectangle((W * 0.05, H * 0.62, W * 0.45, H), fill=(70, 80, 100))
        for k in range(6):
            for j in range(3):
                d.rectangle((W * 0.08 + j * 130, H * 0.66 + k * 90, W * 0.08 + j * 130 + 80, H * 0.66 + k * 90 + 50), fill=(150, 180, 220))
        _pessoa(d, W * 0.25, H * 0.62, 300, p["fig"], t, "tremendo", fundo=p["fundo"])
        u = (t / max(0.1, dur * 0.7)) % 1.3
        y = H * (-0.15 + 1.0 * min(1.2, u))
        _riscos(d, W * 0.58, max(0, y - 700), W * 0.82, y, t, n=8, cor=(255, 255, 255, 190), larg=5)
        _falcao_ave(d, W * 0.7, y, 220, t, "mergulho")
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.25, H * 0.4, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"falcao": _falcao})


# ---------------------------------------------------------------- ameba de fogo (vida complexa a 63 °C)
def _ameba_forma(d, x, y, r, t, forma="lenta", cor=(120, 220, 170), alfa=220):
    """Ameba: um borrão com braços que se mexem e o núcleo. forma: lenta (redonda, cheia de braços) | rapida
    (alongada, um braço só na frente) | capa (bolinha fechada numa casca)."""
    if forma == "capa":
        d.ellipse((x - r * 0.62, y - r * 0.62, x + r * 0.62, y + r * 0.62), fill=(200, 150, 90), outline=(120, 80, 40), width=max(6, int(r * 0.1)))
        d.ellipse((x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4), fill=cor + (alfa,))
        d.ellipse((x - r * 0.13, y - r * 0.13, x + r * 0.13, y + r * 0.13), fill=(40, 110, 90))
        return
    pts = []
    for k in range(48):
        a = k / 48 * 2 * math.pi
        if forma == "rapida":
            rad = r * (0.55 + 0.55 * max(0, math.cos(a)) ** 3 + 0.05 * math.sin(a * 5 + t * 6))
            rx, ry = rad * 1.25, rad * 0.6
            pts.append((x + math.cos(a) * rx, y + math.sin(a) * ry))
        else:
            rad = r * (0.8 + 0.18 * math.sin(a * 3 + t * 2) + 0.12 * math.sin(a * 5 - t * 3))
            pts.append((x + math.cos(a) * rad, y + math.sin(a) * rad))
    d.polygon(pts, fill=cor + (alfa,))
    d.line(pts + [pts[0]], fill=(60, 160, 120), width=max(3, int(r * 0.04)))
    nx = x - (r * 0.25 if forma == "rapida" else 0)
    d.ellipse((nx - r * 0.18, y - r * 0.18, nx + r * 0.18, y + r * 0.18), fill=(40, 110, 90))
    for k in range(6):                                             # grãozinhos dentro
        rnd = random.Random(k + 5)
        a, dd = rnd.random() * 6.28, r * (0.25 + rnd.random() * 0.3)
        d.ellipse((x + math.cos(a + t) * dd - 6, y + math.sin(a + t) * dd * 0.6 - 6, x + math.cos(a + t) * dd + 6, y + math.sin(a + t) * dd * 0.6 + 6), fill=(70, 170, 130))


def _vapor(d, x0, x1, y, t, n=6):
    for k in range(n):
        u = (t * 0.35 + k / n) % 1
        x = x0 + (x1 - x0) * (k + 0.5) / n + math.sin(t * 2 + k) * 20
        r = 40 + 80 * u
        d.ellipse((x - r, y - u * 420 - r, x + r, y - u * 420 + r), fill=(255, 255, 255, int(110 * (1 - u))))


def _lente(img, cx, cy, r, desenha):
    """Círculo de microscópio: desenha dentro uma camada e recorta em círculo."""
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(cam, "RGBA")
    dc.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(200, 236, 220, 255))
    desenha(dc)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    img.paste(cam, (0, 0), mask)
    ImageDraw.Draw(img).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(30, 34, 44), width=24)


def _ameba(img, cena, t, dur, n, p):
    """A ameba de fogo (Incendiamoeba cascadensis). Sem modo: a fonte quente fumegando, você na beira e a lente com a
    ameba ("pergunta"). Modos: "fonte" (as montanhas de vulcão e a fonte fumegando, ponto vermelho; "medida"), "lab"
    (frascos com a água da fonte e bolhas; "medida"), "microscopio" (o microscópio e a lente com a ameba aparecendo),
    "divide" (a ameba se dividindo em duas, com o termômetro alto; "medida"), "capa" (ela se fecha numa casca e dorme,
    "zzz"; "medida"), "acorda" (a casca abre e ela sai; "medida"), "limite" (o termômetro estoura e ela se desfaz;
    "medida") e "formas" ("qual": lenta | rapida | as_duas; a lenta pega comida, a rápida foge do calor). "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    f_ = _suave(t / max(0.1, dur * 0.85))
    if modo == "fonte":
        d.rectangle((0, 0, W, H), fill=(130, 180, 230))
        for k, (cx, alt, cor) in enumerate(((W * 0.25, 0.24, (110, 110, 120)), (W * 0.75, 0.2, (96, 96, 108)))):
            d.polygon([(cx - W * 0.5, H * 0.56), (cx, H * alt), (cx + W * 0.5, H * 0.56)], fill=cor)
            d.polygon([(cx - 70, H * (alt + 0.04)), (cx, H * alt), (cx + 70, H * (alt + 0.04))], fill=(245, 245, 250))
        d.rectangle((0, H * 0.55, W, H), fill=(150, 120, 80))
        d.ellipse((W * 0.2, H * 0.6, W * 0.8, H * 0.7), fill=(60, 170, 190))
        d.ellipse((W * 0.26, H * 0.615, W * 0.74, H * 0.685), fill=(90, 200, 210))
        _vapor(d, W * 0.25, W * 0.75, H * 0.62, t)
        mx, my = W * 0.5, H * 0.65
        rr = 20 + 8 * math.sin(t * 5)
        d.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(220, 30, 40))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.45, str(cena["medida"]).upper(), p)
    elif modo == "lab":
        d.rectangle((0, 0, W, H), fill=(30, 40, 60))
        d.rectangle((0, H * 0.6, W, H), fill=(70, 80, 100))
        for k in range(3):
            x = W * (0.22 + k * 0.28)
            y = H * 0.6
            d.polygon([(x - 50, y - 340), (x + 50, y - 340), (x + 50, y - 240), (x + 150, y), (x - 150, y), (x - 50, y - 240)], fill=(220, 236, 246, 90), outline=(220, 236, 246), width=6)
            d.polygon([(x - 120, y - 70), (x + 120, y - 70), (x + 150, y), (x - 150, y)], fill=(90, 200, 160, 200))
            for j in range(4):
                u = (t * 0.8 + j / 4 + k * 0.3) % 1
                bx = x - 60 + j * 40
                d.ellipse((bx - 10, y - 20 - u * 140, bx + 10, y - u * 140), outline=(255, 255, 255, int(220 * (1 - u))), width=4)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.25, str(cena["medida"]).upper(), p)
    elif modo == "microscopio":
        d.rectangle((0, 0, W, H), fill=(24, 30, 48))
        mx, base = W * 0.24, H * 0.7
        d.rounded_rectangle((mx - 130, base - 40, mx + 130, base), radius=12, fill=(200, 206, 218))
        d.line((mx + 60, base - 40, mx + 60, base - 460), fill=(200, 206, 218), width=40)
        d.line((mx + 60, base - 460, mx - 20, base - 560), fill=(200, 206, 218), width=60)
        d.rectangle((mx - 110, base - 220, mx + 60, base - 200), fill=(200, 206, 218))
        u = _suave(t / max(0.1, dur * 0.6))
        def dentro(dc):
            for k in range(8):
                rnd = random.Random(k)
                x, y = W * 0.66 + (rnd.random() - 0.5) * 500, H * 0.38 + (rnd.random() - 0.5) * 500
                dc.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(150, 200, 180))
            if u > 0.05:
                _ameba_forma(dc, W * 0.66, H * 0.38, 160 * u, t)
        _lente(img, W * 0.66, H * 0.38, 290, dentro)
        d = ImageDraw.Draw(img, "RGBA")
        d.line((mx - 20, base - 560, W * 0.66 - 290, H * 0.38), fill=(200, 206, 218, 120), width=6)
        if u > 0.9:
            _centro_texto(d, W * 0.66, H * 0.64, "NOVA!", _f(80), p["acento"])
    elif modo == "divide":
        d.rectangle((0, 0, W, H), fill=(120, 40, 30))
        _termometro(d, W * 0.14, H * 0.14, 560, 0.85, p, cor=(230, 40, 40))
        sep = 200 * f_
        def dentro(dc):
            if f_ < 0.5:
                _ameba_forma(dc, W * 0.62, H * 0.4, 170, t)
            else:
                _ameba_forma(dc, W * 0.62 - sep * 0.6, H * 0.4 - sep * 0.3, 120, t)
                _ameba_forma(dc, W * 0.62 + sep * 0.6, H * 0.4 + sep * 0.3, 120, t + 1)
        _lente(img, W * 0.62, H * 0.4, 330, dentro)
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo in ("capa", "acorda"):
        d.rectangle((0, 0, W, H), fill=(140, 30, 20) if modo == "capa" else (40, 70, 110))
        u = f_
        def dentro(dc):
            if modo == "capa":
                if u < 0.5:
                    _ameba_forma(dc, W * 0.5, H * 0.4, 180 * (1 - u * 0.6), t)
                else:
                    _ameba_forma(dc, W * 0.5, H * 0.4, 200, t, "capa")
            else:
                if u < 0.4:
                    _ameba_forma(dc, W * 0.5, H * 0.4, 200, t, "capa")
                    dc.line((W * 0.5 - 40, H * 0.4 - 100, W * 0.5 + 10, H * 0.4 - 30), fill=(60, 30, 10), width=8)
                else:
                    dc.chord((W * 0.5 - 124, H * 0.4 - 124, W * 0.5 + 124, H * 0.4 + 124), 200, 340, fill=(200, 150, 90))
                    _ameba_forma(dc, W * 0.5 + 120 * (u - 0.4), H * 0.4 + 40, 150, t)
        _lente(img, W * 0.5, H * 0.4, 330, dentro)
        d = ImageDraw.Draw(img, "RGBA")
        if modo == "capa" and u >= 0.5:
            for k in range(3):
                z = (t * 0.8 + k / 3) % 1
                _centro_texto(d, W * 0.72 + z * 80, H * 0.24 - z * 160, "z", _f(int(60 + k * 20), True), (255, 255, 255, int(255 * (1 - z))))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "limite":
        d.rectangle((0, 0, W, H), fill=(150, 20, 16))
        _termometro(d, W * 0.14, H * 0.12, 600, 0.3 + 0.7 * f_, p, cor=(255, 60, 40))
        def dentro(dc):
            a = int(220 * max(0.0, 1 - f_ * 1.2))
            _ameba_forma(dc, W * 0.62, H * 0.4, 170 + 40 * f_, t, cor=(160, 200, 170), alfa=max(0, a))
            for k in range(12):
                rnd = random.Random(k)
                ang = rnd.random() * 6.28
                dd = 120 + 160 * f_
                x, y = W * 0.62 + math.cos(ang) * dd, H * 0.4 + math.sin(ang) * dd
                dc.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(140, 180, 150, int(200 * f_)))
        _lente(img, W * 0.62, H * 0.4, 330, dentro)
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "formas":
        d.rectangle((0, 0, W, H), fill=(30, 50, 70))
        qual = cena.get("qual", "as_duas")
        def lenta(dc, cx, cy):
            for k in range(5):                                     # comida
                rnd = random.Random(k + 9)
                x, y = cx + (rnd.random() - 0.5) * 380, cy + (rnd.random() - 0.5) * 380
                dc.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(230, 180, 60))
            _ameba_forma(dc, cx + math.sin(t) * 30, cy, 150, t)
        def rapida(dc, cx, cy):
            x = cx - 220 + ((t * 260) % 440)
            _ameba_forma(dc, x, cy, 120, t, "rapida")
            for k in range(4):
                dc.line((x - 220 - k * 30, cy - 40 + k * 26, x - 140 - k * 30, cy - 40 + k * 26), fill=(255, 255, 255, 140), width=6)
        if qual == "as_duas":
            _lente(img, W * 0.5, H * 0.24, 250, lambda dc: lenta(dc, W * 0.5, H * 0.24))
            _lente(img, W * 0.5, H * 0.57, 250, lambda dc: rapida(dc, W * 0.5, H * 0.57))
            d = ImageDraw.Draw(img, "RGBA")
            _centro_texto(d, W * 0.86, H * 0.24, "LENTA", _f(50), p["acento2"])
            _centro_texto(d, W * 0.86, H * 0.57, "RÁPIDA", _f(50), p["acento"])
        elif qual == "lenta":
            _lente(img, W * 0.5, H * 0.4, 330, lambda dc: lenta(dc, W * 0.5, H * 0.4))
            d = ImageDraw.Draw(img, "RGBA")
            _centro_texto(d, W * 0.5, H * 0.66, "COMER", _f(70), p["acento2"])
        else:
            _lente(img, W * 0.5, H * 0.4, 330, lambda dc: rapida(dc, W * 0.5, H * 0.4))
            d = ImageDraw.Draw(img, "RGBA")
            _centro_texto(d, W * 0.5, H * 0.66, "FUGIR", _f(70), p["acento"])
    else:                                                          # você na beira da fonte quente
        d.rectangle((0, 0, W, H), fill=(110, 150, 190))
        d.rectangle((0, H * 0.5, W, H), fill=(150, 120, 80))
        d.ellipse((W * 0.3, H * 0.56, W * 1.1, H * 0.74), fill=(60, 170, 190))
        _vapor(d, W * 0.35, W * 1.0, H * 0.62, t, n=7)
        _pessoa(d, W * 0.18, H * 0.7, 340, p["fig"], t, "parado", fundo=p["fundo"])
        _lente(img, W * 0.62, H * 0.3, 220, lambda dc: _ameba_forma(dc, W * 0.62, H * 0.3, 130, t))
        d = ImageDraw.Draw(img, "RGBA")
        d.line((W * 0.62, H * 0.3 + 220, W * 0.7, H * 0.62), fill=(255, 255, 255, 160), width=6)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.18, H * 0.42, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        d = ImageDraw.Draw(img, "RGBA")
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"ameba": _ameba})


# ---------------------------------------------------------------- Hoba (o maior meteorito da Terra)
def _hoba_bloco(d, x, y, w, t=0.0, enterrado=0.0):
    """O bloco de ferro do Hoba: chato e quase retangular, com o topo plano mais claro e a frente enferrujada.
    (x, y) = meio da base; w = largura; "enterrado" de 0 a 1 esconde a parte de baixo sob o chão."""
    h = w * 0.34
    topo = w * 0.16
    frente = [(x - w / 2, y - h), (x + w / 2, y - h * 1.04), (x + w / 2 + 6, y), (x - w / 2 - 4, y + 4)]
    cima = [(x - w / 2, y - h), (x - w / 2 + w * 0.12, y - h - topo), (x + w / 2 + w * 0.1, y - h - topo * 1.06), (x + w / 2, y - h * 1.04)]
    lado = [(x + w / 2, y - h * 1.04), (x + w / 2 + w * 0.1, y - h - topo * 1.06), (x + w / 2 + w * 0.1, y - topo * 0.6), (x + w / 2 + 6, y)]
    d.polygon(lado, fill=(54, 46, 42))
    d.polygon(frente, fill=(84, 66, 56))
    d.polygon(cima, fill=(122, 112, 104))
    for k in range(14):                                              # manchas de ferrugem e brilho do metal
        rnd = random.Random(k + 61)
        px_, py_ = x - w * 0.45 + rnd.random() * w * 0.9, y - h * (0.15 + rnd.random() * 0.7)
        r = w * (0.015 + rnd.random() * 0.03)
        d.ellipse((px_ - r * 1.6, py_ - r, px_ + r * 1.6, py_ + r), fill=(150, 80, 44, 150))
    br = 0.5 + 0.5 * math.sin(t * 2)
    d.line((x - w * 0.3, y - h - topo * 0.5, x + w * 0.2, y - h - topo * 0.55), fill=(220, 220, 225, int(90 + 90 * br)), width=max(3, int(w * 0.012)))
    if enterrado > 0:
        d.rectangle((x - w / 2 - 8, y - h * enterrado, x + w / 2 + w * 0.1 + 8, y + 10), fill=(140, 98, 60))


def _campo(d, sup, t, desliza=0.0):
    """Céu de fim de tarde e o campo arado, com os sulcos indo até o horizonte."""
    d.rectangle((0, 0, W, sup), fill=(240, 170, 110))
    d.rectangle((0, 0, W, sup * 0.5), fill=(200, 120, 110, 120))
    d.rectangle((0, sup, W, H), fill=(140, 98, 60))
    for k in range(-12, 13):                                         # sulcos convergindo
        x0 = W / 2 + k * 160 - desliza
        d.line((W / 2 + k * 14, sup, x0, H), fill=(110, 76, 46), width=10)
    for k in range(3):
        cx = W * (0.1 + k * 0.4)
        d.ellipse((cx - 160, sup - 60, cx + 160, sup + 40), fill=(150, 130, 70))


def _arado(d, x, chao, s, t, anda=True):
    """O boi puxando o arado (caixas arredondadas), em silhueta escura."""
    bal = math.sin(t * 8) * 4 if anda else 0
    d.rounded_rectangle((x + s * 0.1, chao - s * 0.75 + bal, x + s * 0.9, chao - s * 0.35 + bal), radius=int(s * 0.15), fill=(70, 50, 40))
    d.ellipse((x + s * 0.8, chao - s * 0.82 + bal, x + s * 1.12, chao - s * 0.52 + bal), fill=(70, 50, 40))
    d.line((x + s * 0.95, chao - s * 0.8 + bal, x + s * 1.0, chao - s * 0.95 + bal), fill=(220, 210, 190), width=8)
    for k in range(4):
        px_ = x + s * (0.2 + k * 0.2)
        pe = math.sin(t * 8 + k * 1.6) * s * 0.05 if anda else 0
        d.line((px_, chao - s * 0.4, px_ + pe, chao), fill=(70, 50, 40), width=max(6, int(s * 0.06)))
    d.line((x + s * 0.1, chao - s * 0.5, x - s * 0.45, chao - s * 0.15), fill=(90, 70, 50), width=max(6, int(s * 0.05)))
    d.line((x - s * 0.45, chao - s * 0.15, x - s * 0.6, chao - s * 0.5), fill=(90, 70, 50), width=max(6, int(s * 0.04)))
    d.polygon([(x - s * 0.35, chao - s * 0.25), (x - s * 0.6, chao - s * 0.05), (x - s * 0.4, chao + s * 0.05)], fill=(180, 180, 190))


def _hoba(img, cena, t, dur, n, p):
    """Hoba, o maior meteorito já achado (Namíbia). Sem modo: o campo arado com o bloco de ferro meio enterrado e você
    do lado ("pergunta"). Modos: "mapa" (a África com o ponto na Namíbia; "medida"), "arado" (o boi e o arado vindo
    e travando no bloco escondido: faíscas e "!"), "cava" (o chão em corte baixando e mostrando o bloco), "tamanho"
    (o bloco e você do lado, com a régua; "medida"), "queda" (a bola de fogo caindo no campo; "medida"), "cratera"
    (o bloco em cima do chão e a cratera que deveria existir, tracejada, com "?"), "hoje" (o bloco no meio da
    arquibancada de pedra, com gente pequena em volta). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    sup = H * 0.5
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(30, 90, 160))
        af = [(W * 0.18, H * 0.1), (W * 0.62, H * 0.08), (W * 0.82, H * 0.22), (W * 0.9, H * 0.3), (W * 0.78, H * 0.42),
              (W * 0.72, H * 0.55), (W * 0.6, H * 0.66), (W * 0.42, H * 0.68), (W * 0.36, H * 0.56), (W * 0.3, H * 0.36),
              (W * 0.08, H * 0.26)]
        d.polygon(af, fill=(196, 160, 100))
        mx, my = W * 0.44, H * 0.55
        rr = 24 + 10 * math.sin(t * 5)
        d.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(220, 30, 40))
        d.ellipse((mx - rr * 2.2, my - rr * 2.2, mx + rr * 2.2, my + rr * 2.2), outline=(220, 30, 40), width=6)
        _centro_texto(d, W * 0.5, H * 0.3, "ÁFRICA", _f(96), (120, 84, 50))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.44, str(cena["medida"]).upper(), p)
    elif modo == "arado":
        u = min(1.0, t / max(0.1, dur * 0.5))
        _campo(d, sup, t, desliza=0 if u >= 1 else t * 60)
        chao = H * 0.68
        x = W * (0.3 + 0.3 * _suave(u))
        _arado(d, x, chao, 380, t, anda=u < 1)
        if u >= 1:
            _hoba_bloco(d, x - 380 * 0.75, chao + 150, 300, t)          # o ferro aparecendo onde a lâmina bateu
            d.rectangle((0, chao + 60, W, chao + 160), fill=(140, 98, 60, 120))
            ponta = (x - 380 * 0.55, chao)
            for k in range(10):                                      # faíscas da lâmina batendo no ferro
                a = -math.pi * (0.1 + 0.8 * random.Random(k + n // 3).random())
                r = 40 + 80 * random.Random(k + 3 + n // 3).random()
                d.line((ponta[0], ponta[1], ponta[0] + math.cos(a) * r, ponta[1] + math.sin(a) * r), fill=(255, 220, 90), width=6)
            s = 1 + 0.1 * math.sin(t * 9)
            _centro_texto(d, W * 0.5, H * 0.36, "!", _f(int(220 * s)), (220, 30, 40))
    elif modo == "cava":
        d.rectangle((0, 0, W, H), fill=(240, 170, 110))
        u = _suave(t / max(0.1, dur * 0.8))
        topo = H * (0.36 + 0.14 * u)                                 # a terra vai baixando
        d.rectangle((0, topo, W, H), fill=(140, 98, 60))
        for k in range(5):
            d.line((0, topo + 140 + k * 120, W, topo + 140 + k * 120 + 20), fill=(120, 84, 50), width=8)
        _hoba_bloco(d, W * 0.52, H * 0.66, 560, t)
        d.rectangle((0, topo, W, H * 0.68), fill=(140, 98, 60, int(255 * (1 - u))))   # a terra some e o ferro aparece
        _pessoa(d, W * 0.14, topo + 4, 300, p["fig"], t, "parado", fundo=p["fundo"])
    elif modo == "tamanho":
        _campo(d, sup, t)
        chao = H * 0.7
        _hoba_bloco(d, W * 0.56, chao, 640, t)
        _pessoa(d, W * 0.13, chao, 330, p["fig"], t, "parado", fundo=p["fundo"])
        u = _suave(t / max(0.1, dur * 0.6))
        x0, x1 = W * 0.56 - 320, W * 0.56 - 320 + 640 * u
        y = chao - 640 * 0.34 - 140
        d.line((x0, y, x1, y), fill=p["acento"], width=10)
        d.line((x0, y - 26, x0, y + 26), fill=p["acento"], width=10)
        if u > 0.95:
            d.line((x1, y - 26, x1, y + 26), fill=p["acento"], width=10)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.36, str(cena["medida"]).upper(), p)
    elif modo == "queda":
        _campo(d, sup, t)
        u = _suave(t / max(0.1, dur * 0.85))
        bx, by = W * (0.9 - 0.4 * u), H * (0.1 + 0.42 * u)
        _bola_fogo(d, bx, by, 70 + 60 * u, t)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.62, str(cena["medida"]).upper(), p)
    elif modo == "cratera":
        _campo(d, sup, t)
        chao = H * 0.66
        R = 420
        tr = _suave(t / max(0.1, dur * 0.5))
        for k in range(36):                                          # a cratera que deveria existir, tracejada
            if k % 2 or k / 36 > tr:
                continue
            a0, a1 = math.pi * k / 36, math.pi * (k + 1) / 36
            d.line((W / 2 + math.cos(a0) * R, chao + math.sin(a0) * R * 0.45, W / 2 + math.cos(a1) * R, chao + math.sin(a1) * R * 0.45),
                   fill=(220, 30, 40), width=12)
        _hoba_bloco(d, W / 2, chao, 420, t)
        s = 1 + 0.08 * math.sin(t * 4)
        _centro_texto(d, W / 2, H * 0.34, "?", _f(int(200 * s)), p["acento"])
    elif modo == "hoje":
        d.rectangle((0, 0, W, H), fill=(150, 200, 240))
        d.rectangle((0, H * 0.34, W, H), fill=(196, 170, 120))
        cx, cy = W / 2, H * 0.56
        for k in range(4, 0, -1):                                    # arquibancada de pedra em volta
            rx, ry = 160 + k * 110, 60 + k * 44
            d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(170 + k * 8, 150 + k * 6, 110 + k * 4), outline=(130, 110, 80), width=6)
        _hoba_bloco(d, cx, cy + 50, 300, t)
        for k in range(7):                                           # gente pequena andando em volta
            a = t * 0.3 + k * 2 * math.pi / 7
            x, y = cx + math.cos(a) * 470, cy + math.sin(a) * 200
            _pessoa(d, x, y + 60, 110, (60, 70, 100), t + k, "andando", fundo=(196, 170, 120))
    else:                                                            # você no campo com o bloco meio enterrado
        _campo(d, sup, t)
        chao = H * 0.68
        if cena.get("cai") and t < dur * 0.6:
            u = _suave(t / max(0.1, dur * 0.6))
            _bola_fogo(d, W * (0.9 - 0.35 * u), H * (0.08 + 0.5 * u), 60 + 50 * u, t)
        else:
            _hoba_bloco(d, W * 0.6, chao, 560, t, enterrado=0.35)
        _pessoa(d, W * 0.2, chao + 40, 360, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.2, H * 0.4, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"hoba": _hoba})


# ---------------------------------------------------------------- camarão-pistola (o estalo mais alto que um tiro)
def _camarao_bicho(d, x, y, s, t=0.0, abre=0.3, olha=1):
    """O camarão-pistola de lado: corpo em gomos curvados, leque do rabo, antenas e a garra enorme na frente.
    (x, y) = centro do corpo; s = comprimento; "abre" de 0 (garra fechada) a 1 (aberta); olha = 1 (direita) ou -1."""
    cor, esc = (236, 120, 96), (196, 84, 70)
    for k in range(7):                                               # gomos do rabo para a cabeça
        u = k / 6
        cx = x - olha * s * (0.45 - 0.6 * u)
        cy = y + math.sin(u * math.pi) * -s * 0.08 + s * 0.06 * (1 - u)
        r = s * (0.07 + 0.06 * u)
        d.ellipse((cx - r * 1.2, cy - r, cx + r * 1.2, cy + r), fill=cor, outline=esc, width=3)
    rx = x - olha * s * 0.52                                         # leque do rabo
    d.polygon([(rx, y + s * 0.05), (rx - olha * s * 0.16, y - s * 0.06), (rx - olha * s * 0.18, y + s * 0.16)], fill=esc)
    hx = x + olha * s * 0.2
    d.ellipse((hx - s * 0.16, y - s * 0.14, hx + s * 0.16, y + s * 0.1), fill=cor, outline=esc, width=3)
    d.ellipse((hx + olha * s * 0.06 - 9, y - s * 0.12 - 9, hx + olha * s * 0.06 + 9, y - s * 0.12 + 9), fill=(20, 20, 30))
    for k in range(2):                                               # antenas balançando
        a = -0.5 - k * 0.3 + math.sin(t * 3 + k) * 0.1
        d.line((hx + olha * s * 0.12, y - s * 0.08, hx + olha * (s * 0.12 + math.cos(a) * s * 0.6), y - s * 0.08 + math.sin(a) * s * 0.4),
               fill=esc, width=4)
    for k in range(4):                                               # perninhas
        px_ = x - olha * s * (0.1 - k * 0.08)
        d.line((px_, y + s * 0.08, px_ + olha * math.sin(t * 6 + k) * 8, y + s * 0.2), fill=esc, width=4)
    gx, gy = hx + olha * s * 0.34, y + s * 0.02                      # a garra (quase metade do corpo)
    d.line((hx + olha * s * 0.1, y, gx - olha * s * 0.1, gy), fill=esc, width=max(6, int(s * 0.04)))
    d.ellipse((gx - s * 0.24, gy - s * 0.14, gx + s * 0.24, gy + s * 0.14), fill=cor, outline=esc, width=5)
    ang = -0.1 - 0.7 * abre                                          # o "dedo" que fecha e estala
    bx, by = gx + olha * s * 0.16, gy - s * 0.06
    ex, ey = bx + olha * math.cos(ang) * s * 0.3, by + math.sin(ang) * s * 0.3
    d.line((bx, by, ex, ey), fill=cor, width=max(14, int(s * 0.1)))
    d.line((bx, by, ex, ey), fill=esc, width=max(4, int(s * 0.02)))
    d.polygon([(gx + olha * s * 0.16, gy - s * 0.02), (gx + olha * s * 0.46, gy + s * 0.02), (gx + olha * s * 0.16, gy + s * 0.1)], fill=cor, outline=esc)
    return gx + olha * s * 0.48, gy


def _fundo_mar(d, t, areia=True):
    d.rectangle((0, 0, W, H), fill=(10, 60, 110))
    d.rectangle((0, 0, W, H * 0.3), fill=(30, 110, 160, 120))
    for k in range(6):                                               # raios de luz vindo de cima
        x = W * (0.1 + k * 0.17) + math.sin(t * 0.5 + k) * 30
        d.polygon([(x, 0), (x + 60, 0), (x + 220, H * 0.7), (x + 120, H * 0.7)], fill=(120, 200, 240, 22))
    for k in range(14):                                              # bolhinhas subindo
        rnd = random.Random(k + 300)
        u = (t * (0.08 + rnd.random() * 0.05) + rnd.random()) % 1
        x, y = rnd.random() * W, H * (0.95 - u)
        r = 5 + rnd.random() * 9
        d.ellipse((x - r, y - r, x + r, y + r), outline=(200, 240, 255, 150), width=3)
    if areia:
        d.rectangle((0, H * 0.66, W, H), fill=(200, 176, 120))
        for k in range(30):
            rnd = random.Random(k + 400)
            x, y = rnd.random() * W, H * (0.68 + rnd.random() * 0.3)
            d.ellipse((x - 14, y - 5, x + 14, y + 5), fill=(176, 150, 100))


def _bolha(d, x, y, r, quente=0.0):
    if r <= 1:
        return
    d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 240, 255, 90), outline=(230, 250, 255, 220), width=max(3, int(r * 0.08)))
    d.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.15, y - r * 0.3), fill=(255, 255, 255, 180))
    if quente > 0:
        for k, a in enumerate((70, 120, 200)):
            rr = r * (1 - k * 0.28)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 220 - k * 60, 120 - k * 50, int(a * quente)))


def _camarao(img, cena, t, dur, n, p):
    """O camarão-pistola. Sem modo: ele na areia estalando de tempo em tempo, com os anéis de som ("pergunta").
    Modos: "apresenta" (ele andando na areia), "garra" (as duas barras: o corpo e a garra, que cresce até a metade),
    "jato" (a garra fecha e sai o jato de água; "medida"), "bolha" (a bolha nasce na frente da garra, cresce e estoura),
    "tempo" (o cronômetro girando rápido e a bolha estourando; "medida"), "sol" (a bolha em brasa = o Sol),
    "luz" (no escuro, o clarão quando a bolha estoura), "presa" (o peixinho tonto com estrelinhas), "sonar" (o
    submarino com a tela do sonar cheia de chiado). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    ciclo = (t % 1.6) / 1.6                                          # abre devagar, fecha de estalo
    abre = 1.0 if ciclo < 0.8 else max(0.0, 1 - (ciclo - 0.8) / 0.05)
    estalo = ciclo >= 0.85
    if modo == "garra":
        _fundo_mar(d, t)
        _camarao_bicho(d, W * 0.5, H * 0.45, 640, t, 0.4)
        u = _suave(t / max(0.1, dur * 0.7))
        y1, y2 = H * 0.58, H * 0.64
        d.rounded_rectangle((W * 0.12, y1 - 22, W * 0.88, y1 + 22), radius=20, fill=p["fig"])
        d.rounded_rectangle((W * 0.12, y2 - 22, W * 0.12 + W * 0.38 * u, y2 + 22), radius=20, fill=p["acento"])
        d.text((W * 0.12, y1 - 100), "CORPO", font=_f(56), fill=p["fig"])
        if u > 0.6:
            d.text((W * 0.12 + W * 0.38 * u + 20, y2 - 34), "GARRA", font=_f(56), fill=p["acento"])
    elif modo == "jato":
        _fundo_mar(d, t)
        fecha = t > dur * 0.3
        px_, py_ = _camarao_bicho(d, W * 0.3, H * 0.5, 520, t, 0.0 if fecha else 1.0)
        if fecha:
            u = min(1.0, (t - dur * 0.3) / max(0.1, dur * 0.3))
            x1 = px_ + (W - px_) * u
            for k in range(5):
                yy = py_ + (k - 2) * 14
                d.line((px_, yy, x1 - k * 30, yy), fill=(220, 245, 255, 200 - k * 30), width=10 - k)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.36, str(cena["medida"]).upper(), p)
    elif modo in ("bolha", "tempo", "sol", "luz"):
        escuro = modo == "luz"
        if escuro:
            d.rectangle((0, 0, W, H), fill=(4, 10, 24))
        else:
            _fundo_mar(d, t, areia=modo != "sol")
        cx_b = W * 0.3 if modo == "sol" else W * 0.62
        cy_b = H * 0.48
        if modo != "sol":
            _camarao_bicho(d, W * 0.22, H * 0.5, 420, t, abre)
        c2 = (t % 1.6) / 1.6
        r = 160 * math.sin(min(1.0, c2 / 0.8) * math.pi) if modo != "sol" else 150
        quente = 1.0 if modo == "sol" else max(0.0, 1 - abs(c2 - 0.8) / 0.1) if c2 > 0.7 else 0.0
        if modo == "luz" and 0.75 < c2 < 0.9:                        # o clarão
            a = int(255 * (1 - abs(c2 - 0.82) / 0.08))
            d.ellipse((cx_b - 260, cy_b - 260, cx_b + 260, cy_b + 260), fill=(255, 250, 220, max(0, a // 2)))
            d.ellipse((cx_b - 90, cy_b - 90, cx_b + 90, cy_b + 90), fill=(255, 255, 255, max(0, a)))
        else:
            _bolha(d, cx_b, cy_b, max(r, 20 if modo == "sol" else 0), quente)
        if modo == "tempo":
            ox, oy, orr = W / 2, H * 0.24, 130                       # cronômetro com o ponteiro voando
            d.ellipse((ox - orr, oy - orr, ox + orr, oy + orr), fill=(245, 247, 252), outline=(30, 34, 44), width=12)
            a = t * 40
            d.line((ox, oy, ox + math.cos(a) * orr * 0.8, oy + math.sin(a) * orr * 0.8), fill=(220, 30, 40), width=10)
            if cena.get("medida"):
                _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
        if modo == "sol":
            _sol_forte(d, W * 0.72, H * 0.48, 150, t)
            _centro_texto(d, W * 0.51, H * 0.48, "=", _f(170), p["fig"])
            _centro_texto(d, W * 0.3, H * 0.62, "BOLHA", _f(60), p["fig"])
            _centro_texto(d, W * 0.72, H * 0.62, "SOL", _f(60), p["acento"])
    elif modo == "presa":
        _fundo_mar(d, t)
        _camarao_bicho(d, W * 0.25, H * 0.56, 400, t, abre)
        if estalo or ciclo < 0.3:
            _anel_som(d, W * 0.45, H * 0.56, t, (255, 255, 255), n=3, vel=500, max_r=500)
        fx, fy = W * 0.7, H * 0.44 + math.sin(t * 1.5) * 20             # peixinho tonto, de barriga meio virada
        ang = 0.4 + 0.3 * math.sin(t * 2)
        d.ellipse((fx - 110, fy - 60, fx + 110, fy + 60), fill=(250, 200, 70))
        d.polygon([(fx + 100, fy), (fx + 190, fy - 70 * math.cos(ang)), (fx + 190, fy + 70)], fill=(240, 170, 50))
        d.line((fx - 70, fy - 30, fx - 40, fy - 10), fill=(30, 30, 40), width=8)
        d.line((fx - 70, fy - 10, fx - 40, fy - 30), fill=(30, 30, 40), width=8)
        for k in range(3):                                           # estrelinhas girando
            a = t * 3 + k * 2.1
            sx, sy = fx - 40 + math.cos(a) * 110, fy - 110 + math.sin(a) * 30
            d.polygon([(sx, sy - 22), (sx + 7, sy - 7), (sx + 22, sy), (sx + 7, sy + 7), (sx, sy + 22), (sx - 7, sy + 7), (sx - 22, sy), (sx - 7, sy - 7)], fill=(255, 240, 120))
    elif modo == "sonar":
        _fundo_mar(d, t)
        for k in range(12):                                          # vários camarões no fundo
            _camarao_bicho(d, W * (0.05 + k * 0.09), H * 0.64 + (k % 2) * 24, 110, t + k, abre if k % 3 == 0 else 0.5)
            if (k + int(t * 5)) % 4 == 0:                            # fileira acima da faixa da legenda (75 a 86%)
                _anel_som(d, W * (0.05 + k * 0.09), H * 0.64, t + k * 0.3, (255, 255, 255), n=2, vel=300, max_r=180, larg=5)
        sx, sy = W * 0.5, H * 0.24                                   # submarino
        d.rounded_rectangle((sx - 300, sy - 70, sx + 300, sy + 70), radius=70, fill=(60, 70, 80))
        d.rounded_rectangle((sx - 60, sy - 140, sx + 60, sy - 60), radius=20, fill=(60, 70, 80))
        tx, ty, tr = W * 0.5, H * 0.47, 190                          # tela do sonar cheia de chiado
        d.ellipse((tx - tr, ty - tr, tx + tr, ty + tr), fill=(6, 30, 16), outline=(80, 220, 120), width=10)
        a = t * 3
        d.line((tx, ty, tx + math.cos(a) * tr, ty + math.sin(a) * tr), fill=(80, 220, 120), width=6)
        for k in range(70):
            rnd = random.Random(k + n)
            rr, aa = rnd.random() * tr * 0.92, rnd.random() * 6.3
            x, y = tx + math.cos(aa) * rr, ty + math.sin(aa) * rr
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(120, 255, 150, 200))
    else:                                                            # ele na areia estalando
        _fundo_mar(d, t)
        anda = modo == "apresenta"
        x = W * (0.3 + 0.12 * math.sin(t * 0.6)) if anda else W * 0.4
        px_, py_ = _camarao_bicho(d, x, H * 0.55, 560, t, 0.5 if anda else abre)
        if not anda and (estalo or ciclo < 0.25):
            _anel_som(d, px_, py_, t, (255, 255, 255), n=4, vel=700, max_r=800, larg=10)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.3, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"camarao": _camarao})


# ---------------------------------------------------------------- HD 189733 b (o planeta da chuva de vidro)
def _gigante(img, cx, cy, r, t, cor=(40, 90, 200), faixa=(70, 130, 230), noite=0.0, ventania=1.0):
    """Gigante de gás com faixas correndo (recortado em círculo). "noite" de 0 a 1 escurece a metade direita."""
    if r < 3:
        return
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(cam, "RGBA")
    dc.ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor + (255,))
    for k in range(9):
        y = cy - r + (k + 0.5) * 2 * r / 9
        desl = (t * 120 * ventania * (1 if k % 2 else -1)) % (2 * r)
        for j in range(-1, 3):
            x0 = cx - r + desl + (j - 1) * 2 * r
            dc.rounded_rectangle((x0, y - r * 0.05, x0 + r * 1.3, y + r * 0.05), radius=int(r * 0.05), fill=faixa + (150,))
    if noite > 0:
        dc.rectangle((cx, cy - r, cx + r, cy + r), fill=(4, 6, 20, int(230 * noite)))
    dc.ellipse((cx - r * 0.7, cy - r * 0.75, cx - r * 0.1, cy - r * 0.45), fill=tuple(min(255, v + 50) for v in cor) + (255,))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    img.paste(cam, (0, 0), mask)


def _cacos(d, t, n=40, vel=1.0, y0=0.0, y1=1.0, seed=500):
    """Cacos de vidro voando de lado, da esquerda para a direita, com rastro."""
    for k in range(n):
        rnd = random.Random(k + seed)
        u = (t * (0.6 + rnd.random() * 0.6) * vel + rnd.random()) % 1
        x = -150 + (W + 300) * u
        y = H * (y0 + (y1 - y0) * rnd.random()) + 40 * math.sin(t * 2 + k)
        s = 18 + rnd.random() * 22
        d.line((x - 160 * vel, y - 10, x, y), fill=(180, 240, 255, 90), width=3)
        d.polygon([(x, y - s), (x + s * 1.6, y), (x, y + s * 0.6), (x - s * 0.4, y)], fill=(210, 250, 255, 220))


def _vidro(img, cena, t, dur, n, p):
    """HD 189733 b, o planeta azul onde pode chover vidro de lado. Sem modo: o céu do planeta, você de pé e os cacos
    de vidro voando de lado ("pergunta"). Modos: "longe" (a Terra pequena e a estrela com o planeta lá longe, a linha
    pontilhada; "medida"), "tamanho" (Júpiter e ele lado a lado, ele um pouco maior), "estrela" (a estrela enorme e
    ele girando bem colado; "medida"), "dia_noite" (um lado sempre iluminado, o outro no escuro), "azul" (o ponto
    azul no círculo do telescópio, crescendo até o planeta), "nuvens" (as nuvens com os grãos; "gotas": os grãos
    viram gotinhas de vidro brilhando), "vento" (as faixas correndo e o vento em volta; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    if modo == "longe":
        _estrelas(d, t)
        _terra_bolinha(d, W * 0.2, H * 0.62, 40)
        _centro_texto(d, W * 0.2, H * 0.68, "TERRA", _f(46), p["acento2"])
        u = _suave(t / max(0.1, dur * 0.7))
        for k in range(int(24 * u)):
            x = W * 0.2 + (W * 0.55) * k / 24
            y = H * 0.62 - (H * 0.32) * k / 24
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 255, 255, 200))
        _sol_forte(d, W * 0.8, H * 0.28, 50, t)
        a = t * 2
        _gigante(img, W * 0.8 + math.cos(a) * 110, H * 0.28 + math.sin(a) * 40, 28, t)
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.47, str(cena["medida"]).upper(), p)
    elif modo == "tamanho":
        _estrelas(d, t)
        u = _suave(t / max(0.1, dur * 0.5))
        _gigante(img, W * 0.27, H * 0.45, 200 * u, t, cor=(200, 150, 100), faixa=(160, 110, 80))
        u2 = _suave((t - dur * 0.25) / max(0.1, dur * 0.4))
        _gigante(img, W * 0.72, H * 0.45, 222 * u2, t)
        d = ImageDraw.Draw(img, "RGBA")
        _centro_texto(d, W * 0.27, H * 0.62, "JÚPITER", _f(58), p["fig"])
        if u2 > 0.3:
            _centro_texto(d, W * 0.72, H * 0.62, "ELE", _f(64), p["acento"])
    elif modo == "estrela":
        _estrelas(d, t)
        sx, sy = -W * 0.1, H * 0.45
        for k, a in enumerate((50, 90, 255)):
            rr = 560 - k * 50
            d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(255, 190 + k * 20, 90 + k * 30, a))
        a = t * 1.6
        px_, py_ = W * 0.66 + math.cos(a) * W * 0.18, sy + math.sin(a) * 140
        _gigante(img, px_, py_, 90, t)
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    elif modo == "dia_noite":
        _estrelas(d, t)
        _sol_forte(d, W * 0.08, H * 0.45, 120, t)
        _gigante(img, W * 0.6, H * 0.45, 300, t, noite=_suave(t / max(0.1, dur * 0.4)))
        d = ImageDraw.Draw(img, "RGBA")
        _centro_texto(d, W * 0.45, H * 0.66, "DIA", _f(70), p["acento"])
        _centro_texto(d, W * 0.76, H * 0.66, "NOITE", _f(70), p["acento2"])
    elif modo == "azul":
        d.rectangle((0, 0, W, H), fill=(2, 4, 12))
        u = _suave(t / max(0.1, dur * 0.85))
        r = 20 + 280 * u
        _estrelas(d, t, 60)
        _gigante(img, W / 2, H * 0.45, r, t)
        d = ImageDraw.Draw(img, "RGBA")
        d.ellipse((W / 2 - 400, H * 0.45 - 400, W / 2 + 400, H * 0.45 + 400), outline=(200, 210, 230), width=18)
        d.line((W / 2 - 420, H * 0.45, W / 2 - 340, H * 0.45), fill=(200, 210, 230), width=6)
        d.line((W / 2 + 340, H * 0.45, W / 2 + 420, H * 0.45), fill=(200, 210, 230), width=6)
    elif modo == "nuvens":
        d.rectangle((0, 0, W, H), fill=(30, 60, 150))
        for k in range(8):                                           # nuvens altas correndo
            rnd = random.Random(k + 700)
            x = ((rnd.random() * W + t * 200 * (0.6 + rnd.random())) % (W + 600)) - 300
            y = H * (0.12 + rnd.random() * 0.55)
            d.ellipse((x - 260, y - 70, x + 260, y + 70), fill=(90, 140, 230, 140))
        gotas = cena.get("gotas")
        u = _suave(t / max(0.1, dur * 0.7)) if gotas else 0.0
        for k in range(60):                                          # grãos de silicato (viram gotinhas)
            rnd = random.Random(k + 800)
            x = ((rnd.random() * W + t * 160) % (W + 40)) - 20
            y = H * (0.12 + rnd.random() * 0.58)
            r = 9 + 8 * u
            if u > 0.2:
                d.polygon([(x, y - r * 1.6), (x + r, y), (x, y + r), (x - r, y)], fill=(220, 250, 255, 230))
                if (k + int(t * 8)) % 7 == 0:
                    d.line((x - r * 2, y, x + r * 2, y), fill=(255, 255, 255, 220), width=3)
            else:
                d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 200, 210, 220))
    elif modo == "vento":
        _estrelas(d, t)
        _gigante(img, W / 2, H * 0.45, 330, t, ventania=4.0)
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(10):                                          # setas do vento contornando
            a = t * 2.5 + k * 0.63
            x, y = W / 2 + math.cos(a) * 400, H * 0.45 + math.sin(a) * 140
            x2, y2 = W / 2 + math.cos(a + 0.25) * 400, H * 0.45 + math.sin(a + 0.25) * 140
            d.line((x, y, x2, y2), fill=(255, 255, 255, 200), width=8)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    else:                                                            # no céu do planeta: vidro voando de lado
        d.rectangle((0, 0, W, H), fill=(28, 52, 140))
        d.rectangle((0, 0, W, H * 0.35), fill=(16, 30, 90, 160))
        for k in range(6):
            y = H * (0.15 + k * 0.1)
            x = ((t * 300 + k * 260) % (W + 800)) - 400
            d.ellipse((x - 380, y - 50, x + 380, y + 50), fill=(70, 120, 210, 110))
        _cacos(d, t, n=46, vel=1.4, y0=0.05, y1=0.72)
        d.rectangle((0, H * 0.72, W, H), fill=(20, 30, 70))         # plataforma (o planeta não tem chão firme)
        _pessoa(d, W * 0.5, H * 0.72, 380, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.34, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"vidro": _vidro})


# ---------------------------------------------------------------- besouro-bombardeiro (jato a 100 °C)
def _el(d, x, y, rx, ry, **kw):
    """Elipse por centro e raios (nunca com coordenadas invertidas)."""
    rx, ry = abs(rx), abs(ry)
    if rx < 0.5 or ry < 0.5:
        return
    d.ellipse((x - rx, y - ry, x + rx, y + ry), **kw)


def _besouro_bicho(d, x, y, s, t=0.0, olha=1, ergue=0.0, anda=False, corte=False, de_costas=False):
    """O besouro-bombardeiro de lado: cabeça e tórax laranja, asas duras azul-escuras, 6 patas e antenas.
    (x, y) = centro do corpo; s = comprimento; "ergue" de 0 a 1 levanta a ponta do abdômen (mira).
    Devolve a ponta do abdômen (de onde sai o jato). "corte" desenha só o contorno (para mostrar o de dentro)."""
    lar, esc, asa, brilho = (236, 130, 40), (150, 70, 20), (30, 48, 96), (90, 130, 210)
    sinal = -1 if de_costas else 1
    for k in range(3):                                               # patas (atrás do corpo)
        px_ = x + olha * s * (0.12 - k * 0.16)
        mexe = math.sin(t * 12 + k * 2) * s * 0.04 if anda else 0
        d.line((px_, y + sinal * s * 0.1, px_ + olha * s * 0.08 + mexe, y + sinal * s * 0.26), fill=esc, width=max(4, int(s * 0.025)))
        d.line((px_ + olha * s * 0.08 + mexe, y + sinal * s * 0.26, px_ + olha * s * 0.14 + mexe, y + sinal * s * 0.32), fill=esc, width=max(3, int(s * 0.02)))
    ax, ay = x - olha * s * 0.12, y - s * 0.02                       # asas duras (o "casco")
    if not corte and not de_costas and d._image.mode != "RGBA":   # (em imagem RGBA a transparência apagaria o fundo)
        _el(d, x, y + s * 0.33, s * 0.5, s * 0.05, fill=(0, 0, 0, 80))                         # sombra no chão
    _el(d, ax, ay, s * 0.34, s * 0.19, fill=None if corte else asa, outline=(220, 230, 250) if corte else (14, 24, 56), width=max(3, int(s * 0.015)))
    if not corte:
        d.chord((ax - s * 0.34, ay - s * 0.19, ax + s * 0.34, ay + s * 0.19), 10, 170, fill=(18, 30, 66))   # metade de baixo escura
        for k in range(4):                                                                          # estrias da asa
            yy = ay - s * 0.12 + k * s * 0.05
            d.arc((ax - s * 0.3, yy - s * 0.04, ax + s * 0.3, yy + s * 0.04), 190, 350, fill=(60, 90, 160, 140), width=max(2, int(s * 0.008)))
        _el(d, ax - olha * s * 0.05, ay - s * 0.1, s * 0.18, s * 0.045, fill=brilho + (170,))
        _el(d, ax - olha * s * 0.1, ay - s * 0.11, s * 0.06, s * 0.018, fill=(230, 240, 255, 220))
        d.line((ax - olha * s * 0.32, ay, ax + olha * s * 0.3, ay), fill=(14, 24, 56), width=max(2, int(s * 0.01)))
    tx = x + olha * s * 0.26                                         # tórax e cabeça laranja
    _el(d, tx, y, s * 0.1, s * 0.12, fill=None if corte else lar, outline=(220, 230, 250) if corte else esc, width=max(3, int(s * 0.012)))
    hx = x + olha * s * 0.39
    _el(d, hx, y + s * 0.01, s * 0.075, s * 0.08, fill=None if corte else lar, outline=(220, 230, 250) if corte else esc, width=max(3, int(s * 0.012)))
    if not corte:
        _el(d, tx - olha * s * 0.02, y - s * 0.06, s * 0.05, s * 0.025, fill=(255, 200, 130, 200))   # brilho laranja
        _el(d, hx + olha * s * 0.03, y - s * 0.02, s * 0.022, s * 0.022, fill=(20, 20, 30))
        _el(d, hx + olha * s * 0.036, y - s * 0.028, s * 0.007, s * 0.007, fill=(255, 255, 255))
    for k in range(2):                                               # antenas
        a = -0.6 - k * 0.35 + math.sin(t * 3 + k) * 0.12
        d.line((hx + olha * s * 0.05, y - s * 0.04, hx + olha * (s * 0.05 + math.cos(a) * s * 0.3), y - s * 0.04 + math.sin(a) * s * 0.22),
               fill=esc, width=max(3, int(s * 0.012)))
    a = (math.pi + ergue * 1.3) if olha == 1 else -ergue * 1.3      # ponta do abdômen (gira para cima)
    bx, by = x - olha * s * 0.36, y + s * 0.06
    ex, ey = bx + math.cos(a) * s * 0.12, by + math.sin(a) * s * 0.12
    d.line((bx, by, ex, ey), fill=lar, width=max(8, int(s * 0.06)))
    return ex, ey


def _gradiente(cores, y0=0, y1=None):
    """Imagem W x (y1-y0) com degradê vertical entre as cores dadas (cacheado)."""
    y1 = H if y1 is None else y1
    k = ("grad", tuple(cores), int(y0), int(y1))
    if k not in _cache:
        n = max(1, int(y1 - y0))
        g = np.linspace(0, 1, n, dtype=np.float32)
        seg = (len(cores) - 1) * g
        i = np.minimum(seg.astype(int), len(cores) - 2)
        f = (seg - i)[:, None]
        c = np.array(cores, np.float32)
        linha = c[i] * (1 - f) + c[i + 1] * f
        _cache[k] = Image.fromarray(np.repeat(linha[:, None, :], W, axis=1).astype(np.uint8))
    return _cache[k]


def _brilho_sol(d, x, y, r, cor=(255, 226, 150), aneis=9):
    for k in range(aneis, 0, -1):
        rr = r * (1 + k * 0.32)
        _el(d, x, y, rr, rr, fill=cor + (14,))
    _el(d, x, y, r, r, fill=(255, 246, 210))


def _bokeh(d, t, n=16, seed=2000, cor=(255, 236, 150), y0=0.05, y1=0.6):
    """Bolinhas de luz desfocadas (cara de macro, de lente de perto)."""
    for k in range(n):
        rnd = random.Random(k + seed)
        x = (rnd.random() * W + t * 12 * (rnd.random() - 0.5)) % W
        y = H * (y0 + (y1 - y0) * rnd.random())
        r = 30 + rnd.random() * 70
        _el(d, x, y, r, r, fill=cor + (int(18 + rnd.random() * 30),))
        _el(d, x, y, r * 0.8, r * 0.8, fill=cor + (int(10 + rnd.random() * 14),))


def _jato_quente(d, x0, y0, ang, t, comp=600, pulsos=True, larg=60):
    """O jato em pulsos: nuvenzinhas quentes saindo da ponta na direção "ang" (radianos), com vapor."""
    n = 9
    for k in range(n):
        u = ((t * 3.2 + k / n) % 1) if pulsos else k / n
        if pulsos and int((t * 30 + k) % 3) == 0:
            continue                                                 # pisca: são disparos, não um jato contínuo
        r = larg * (0.3 + 0.9 * u)
        x, y = x0 + math.cos(ang) * comp * u, y0 + math.sin(ang) * comp * u
        _el(d, x, y, r, r, fill=(255, 240, 200, int(230 * (1 - u) + 20)))
        _el(d, x, y, r * 0.5, r * 0.5, fill=(255, 200, 90, int(200 * (1 - u))))
    _vapor(d, x0 + math.cos(ang) * comp * 0.4 - 80, x0 + math.cos(ang) * comp * 0.4 + 80, y0 + math.sin(ang) * comp * 0.4 - 40, t, n=4)


def _chao_folhas(d, sup, t):
    """O chão da mata visto de perto, como num documentário: céu de fim de tarde, sol baixo, bokeh, plantas
    escuras ao fundo, chão em degradê com folhas de duas cores (com nervura) e pedrinhas com brilho."""
    img = d._image
    img.paste(_gradiente([(18, 40, 62), (46, 92, 96), (190, 160, 100)], 0, int(sup)), (0, 0))
    _brilho_sol(d, W * 0.78, sup - H * 0.2, 90, aneis=10)
    _bokeh(d, t, n=18, y0=0.1, y1=(sup / H) - 0.05)
    for k in range(26):                                              # capim e folhas altas ao fundo
        rnd = random.Random(k + 950)
        x = W * k / 25 + (rnd.random() - 0.5) * 40
        h_ = H * (0.1 + rnd.random() * 0.18)
        bal = math.sin(t * 1.3 + k) * 14
        cor = (24 + int(rnd.random() * 20), 66 + int(rnd.random() * 30), 52)
        d.polygon([(x - 18, sup + 4), (x + 18, sup + 4), (x + bal + (rnd.random() - 0.5) * 60, sup - h_)], fill=cor)
    img.paste(_gradiente([(96, 70, 44), (58, 40, 26), (34, 24, 16)], 0, int(H - sup)), (0, int(sup)))
    d.rectangle((0, sup, W, sup + 8), fill=(150, 120, 70, 120))
    for k in range(46):
        rnd = random.Random(k + 900)
        x, y = rnd.random() * W, sup + 20 + rnd.random() * (H - sup - 20)
        perto = (y - sup) / (H - sup)
        lw, lh = (30 + rnd.random() * 26) * (0.7 + perto), 11 * (0.7 + perto)
        cor = ((150, 96, 40), (186, 124, 52), (110, 130, 52), (126, 70, 34))[k % 4]
        _el(d, x + 3, y + 4, lw, lh, fill=(20, 14, 8, 90))
        _el(d, x, y, lw, lh, fill=cor)
        d.line((x - lw * 0.85, y, x + lw * 0.85, y), fill=tuple(int(v * 0.7) for v in cor), width=2)
    for k in range(14):
        rnd = random.Random(k + 990)
        x, y, r = rnd.random() * W, sup + 30 + rnd.random() * (H - sup - 40), 8 + rnd.random() * 10
        _el(d, x, y, r * 1.3, r, fill=(120, 110, 100))
        _el(d, x - r * 0.4, y - r * 0.35, r * 0.4, r * 0.25, fill=(200, 190, 180))


def _formiga(d, x, chao, s, t, olha=-1, virada=0.0):
    """Formiga de lado; "virada" de 0 a 1 tomba ela de patas para cima."""
    cor = (40, 26, 22)
    y = chao - s * 0.25 + virada * s * 0.05
    for k, (dx, r) in enumerate(((0.0, 0.16), (0.24, 0.1), (0.42, 0.12))):
        _el(d, x + olha * s * dx, y, s * r * 1.2, s * r, fill=cor)
    sinal = -1 if virada > 0.5 else 1
    for k in range(3):
        px_ = x + olha * s * (0.18 + k * 0.08)
        mexe = math.sin(t * 14 + k) * s * 0.05 * (1 if virada > 0.5 else 0.5)
        d.line((px_, y, px_ + mexe - olha * s * 0.06, y + sinal * s * 0.22), fill=cor, width=max(3, int(s * 0.03)))
    d.line((x + olha * s * 0.5, y - s * 0.06, x + olha * s * 0.7, y - s * 0.24), fill=cor, width=max(3, int(s * 0.025)))


def _sapo(d, x, chao, s, t, boca=0.0, cor=(110, 140, 70)):
    """Sapo sentado de lado (olhando para a esquerda); "boca" de 0 a 1 abre a boca."""
    esc = (70, 96, 46)
    _el(d, x + s * 0.1, chao - s * 0.3, s * 0.42, s * 0.3, fill=cor)            # corpo
    _el(d, x + s * 0.3, chao - s * 0.12, s * 0.22, s * 0.14, fill=esc)           # perna de trás
    d.rounded_rectangle((x - s * 0.22, chao - s * 0.22, x - s * 0.12, chao), radius=int(s * 0.04), fill=esc)
    hy = chao - s * 0.48 - math.sin(t * 2) * s * 0.01
    _el(d, x - s * 0.18, hy, s * 0.26, s * 0.18, fill=cor)                       # cabeça
    _el(d, x - s * 0.18, hy - s * 0.16, s * 0.07, s * 0.07, fill=(230, 200, 60))
    _el(d, x - s * 0.19, hy - s * 0.16, s * 0.025, s * 0.045, fill=(20, 20, 20))
    for k in range(6):                                                           # pintas
        rnd = random.Random(k + 77)
        _el(d, x + s * (rnd.random() * 0.6 - 0.1), chao - s * (0.2 + rnd.random() * 0.3), s * 0.03, s * 0.03, fill=esc)
    if boca > 0:
        d.polygon([(x - s * 0.44, hy + s * 0.04), (x - s * 0.05, hy + s * 0.02), (x - s * 0.44, hy + s * 0.04 + s * 0.2 * boca)], fill=(150, 40, 50))
    else:
        d.line((x - s * 0.44, hy + s * 0.04, x - s * 0.05, hy + s * 0.02), fill=esc, width=max(3, int(s * 0.015)))
    return x - s * 0.44, hy + s * 0.06


def _besouro(img, cena, t, dur, n, p):
    """O besouro-bombardeiro. Sem modo: ele no chão de folhas disparando o jato quente na sua direção ("pergunta").
    Modos: "apresenta" (andando nas folhas), "tamanho" (ao lado de uma régua de 2 cm; "medida"), "tanques" (o corpo
    em corte com os dois líquidos separados), "mistura" (a válvula abre, os líquidos entram na câmara que fica em
    brasa), "ferve" (o jato e o termômetro subindo até perto de ferver; "medida"), "rajada" (os disparos piscando
    com o contador; "medida"), "mira" (a ponta gira e o jato varre quase tudo em volta), "formiga" (a formiga
    chega, leva o jato e tomba), "sapo" (o sapo abre a boca e engole), "vomita" (o sapo cospe o besouro, que sai
    andando; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    chao = H * 0.66
    if modo == "tamanho":
        _chao_folhas(d, chao, t)
        rx0, rx1, ry = W * 0.1, W * 0.9, H * 0.5                     # régua de 2 cm
        d.rounded_rectangle((rx0, ry, rx1, ry + 120), radius=10, fill=(240, 220, 150), outline=(120, 90, 40), width=4)
        for k in range(21):
            x = rx0 + 30 + (rx1 - rx0 - 60) * k / 20
            alt = 60 if k % 10 == 0 else 34 if k % 5 == 0 else 20
            d.line((x, ry, x, ry + alt), fill=(60, 40, 20), width=4)
        for k, txt in enumerate(("0", "1", "2")):
            _centro_texto(d, rx0 + 30 + (rx1 - rx0 - 60) * k / 2, ry + 90, txt, _f(40), (60, 40, 20))
        u = _suave(t / max(0.1, dur * 0.5))
        cm = (rx1 - rx0 - 60) / 2
        _besouro_bicho(d, rx0 + 30 + cm * 0.65 * u + cm * 0.0, ry - cm * 0.22, cm * 1.3, t, anda=u < 1)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    elif modo in ("tanques", "mistura"):
        img.paste(_gradiente([(6, 14, 34), (18, 40, 80), (6, 14, 34)]), (0, 0))
        for k in range(0, W, 60):                                    # quadriculado de prancheta
            d.line((k, 0, k, H), fill=(86, 214, 255, 18), width=2)
        for k in range(0, H, 60):
            d.line((0, k, W, k), fill=(86, 214, 255, 18), width=2)
        _el(d, W * 0.5, H * 0.45, 520, 360, fill=(86, 214, 255, 16))
        cx, cy, s = W * 0.5, H * 0.45, 900
        _besouro_bicho(d, cx, cy, s, t, corte=True)
        abre = modo == "mistura" and t > dur * 0.25
        u = _suave((t - dur * 0.25) / max(0.1, dur * 0.5)) if abre else 0.0
        a1 = (cx - s * 0.02, cy - s * 0.07)                           # os dois saquinhos
        a2 = (cx - s * 0.02, cy + s * 0.07)
        for (x, y), cor, nome in ((a1, (90, 180, 255), "LÍQUIDO 1"), (a2, (255, 220, 90), "LÍQUIDO 2")):
            r = s * 0.075 * (1 - 0.35 * u)
            _el(d, x, y, r * 1.3, r, fill=cor + (230,), outline=(230, 240, 255), width=4)
            if modo == "tanques":
                _centro_texto(d, x, y + (-1 if y < cy else 1) * s * 0.2, nome, _f(52), cor)
        kx, ky = cx - s * 0.3, cy + s * 0.02                         # a câmara no fim do abdômen
        quente = u if modo == "mistura" else 0.0
        _el(d, kx, ky, s * 0.07, s * 0.07, fill=(int(60 + 195 * quente), int(60 + 60 * quente), 60, 230), outline=(230, 240, 255), width=4)
        if abre:
            for k in range(8):                                       # gotas descendo até a câmara
                f = ((t * 1.5 + k / 8) % 1)
                for (x, y), cor in ((a1, (90, 180, 255)), (a2, (255, 220, 90))):
                    gx, gy = x + (kx - x) * f, y + (ky - y) * f
                    _el(d, gx, gy, 12, 12, fill=cor)
            if quente > 0.5:
                for k in range(6):
                    f = (t * 0.9 + k / 6) % 1
                    _el(d, kx + math.sin(k * 2 + t * 3) * 30, ky - f * 120, 10 + f * 16, 10 + f * 16, outline=(255, 255, 255, int(200 * (1 - f))), width=4)
            _centro_texto(d, kx, ky + s * 0.16, "CÂMARA", _f(52), p["acento"])
    elif modo == "ferve":
        _chao_folhas(d, chao, t)
        px_, py_ = _besouro_bicho(d, W * 0.68, chao - 90, 460, t)
        _jato_quente(d, px_, py_, math.pi, t, comp=W * 0.5, larg=50)
        u = _suave(t / max(0.1, dur * 0.7))
        _termometro(d, W * 0.2, H * 0.2, H * 0.3, 0.1 + 0.85 * u, p, cor=(230, 50, 40))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "rajada":
        img.paste(_gradiente([(4, 8, 20), (24, 30, 60), (4, 8, 20)]), (0, 0))
        _bokeh(d, t, n=10, cor=(255, 200, 120), y0=0.15, y1=0.7)
        d.rectangle((0, H * 0.55, W, H * 0.57), fill=(255, 255, 255, 20))
        px_, py_ = _besouro_bicho(d, W * 0.72, H * 0.48, 520, t)
        on = int(t * 18) % 2 == 0                                    # os disparos piscando
        for k in range(7):
            x = px_ - 70 - k * 90
            if (k + int(t * 18)) % 2 == 0:
                _el(d, x, py_, 34 + k * 4, 34 + k * 4, fill=(255, 236, 180, 230 - k * 25))
        if on:
            _el(d, px_ - 20, py_, 40, 40, fill=(255, 255, 255))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    elif modo == "mira":
        _chao_folhas(d, chao, t)
        e = 0.5 + 0.5 * math.sin(t * 2.2)
        px_, py_ = _besouro_bicho(d, W * 0.5, chao - 110, 520, t, ergue=e)
        ang = math.pi + e * 2.6                                      # varre de trás até por cima das costas
        _jato_quente(d, px_, py_, ang, t, comp=420, larg=46)
        for k in range(5):                                           # o leque de direções possíveis
            a = math.pi + k * 0.65
            d.line((px_ + math.cos(a) * 470, py_ + math.sin(a) * 470, px_ + math.cos(a) * 520, py_ + math.sin(a) * 520), fill=(255, 196, 36, 160), width=10)
    elif modo == "formiga":
        _chao_folhas(d, chao, t)
        px_, py_ = _besouro_bicho(d, W * 0.72, chao - 90, 440, t)
        u = t / max(0.1, dur)
        fx = W * 0.05 + W * 0.17 * min(1.0, u / 0.4)
        virada = _suave((u - 0.55) / 0.15)
        if 0.4 < u < 0.75:
            _jato_quente(d, px_, py_, math.pi, t, comp=px_ - fx, larg=44)
        _formiga(d, fx, chao, 260, t, olha=1, virada=virada)
    elif modo in ("sapo", "vomita"):
        _chao_folhas(d, chao, t)
        u = t / max(0.1, dur)
        if modo == "sapo":
            bx = W * 0.2 + W * 0.12 * min(1.0, u / 0.4)
            boca = 1.0 if 0.35 < u < 0.6 else 0.0
            mx, my = _sapo(d, W * 0.72, chao, 520, t, boca=boca)
            if u < 0.5:
                _besouro_bicho(d, bx, chao - 55, 220, t, olha=1, anda=True)
            if 0.4 < u < 0.55:                                       # a língua
                d.line((mx, my, bx + 60, chao - 40), fill=(220, 90, 110), width=16)
            if u > 0.55:
                _centro_texto(d, W * 0.72, H * 0.3, "GLUP", _f(110), p["acento"])
        else:
            boca = 1.0 if 0.2 < u < 0.45 else 0.0
            mx, my = _sapo(d, W * 0.72, chao, 520, t, boca=boca)
            if u > 0.25:
                f = _suave((u - 0.25) / 0.3)
                bx = mx + (W * 0.2 - mx) * f
                by = my + (chao - 40 - my) * f - math.sin(f * math.pi) * 120
                _besouro_bicho(d, bx, by, 220, t, olha=-1, anda=f >= 1)
                if f >= 1:
                    _vapor(d, bx - 40, bx + 40, by - 60, t, n=3)
            if cena.get("medida"):
                _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    else:                                                            # ele disparando o jato em você
        _chao_folhas(d, chao, t)
        anda = modo == "apresenta"
        x = W * (0.55 + 0.1 * math.sin(t * 0.7)) if anda else W * 0.68
        px_, py_ = _besouro_bicho(d, x, chao - 110, 560, t, anda=anda)
        if not anda:
            if (t % 1.8) > 0.7:
                _jato_quente(d, px_, py_, math.pi - 0.12, t, comp=px_ - W * 0.22, larg=54)
            _pessoa(d, W * 0.13, chao, 420, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.3, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"besouro": _besouro})


# ---------------------------------------------------------------- Hyperion (a árvore mais alta do mundo)
def _sequoia(d, x, chao, alt, t, larg=None, cor_tronco=(150, 70, 44), cor_copa=(30, 92, 56), destaque=False):
    """Sequoia-vermelha: tronco avermelhado afinando até o topo e a copa estreita em tufos na metade de cima."""
    larg = larg or alt * 0.05
    topo = chao - alt
    claro = tuple(min(255, int(v * 1.3)) for v in cor_tronco)
    escuro = tuple(int(v * 0.6) for v in cor_tronco)
    d.polygon([(x - larg / 2 - larg * 0.25, chao), (x + larg / 2 + larg * 0.25, chao), (x + larg * 0.5, chao - alt * 0.04),
               (x - larg * 0.5, chao - alt * 0.04)], fill=cor_tronco)                                 # pé alargado
    d.polygon([(x - larg / 2, chao), (x + larg / 2, chao), (x + larg * 0.08, topo + alt * 0.04), (x - larg * 0.08, topo + alt * 0.04)], fill=cor_tronco)
    d.polygon([(x + larg * 0.12, chao), (x + larg / 2, chao), (x + larg * 0.08, topo + alt * 0.04), (x + larg * 0.02, topo + alt * 0.04)], fill=escuro)
    d.polygon([(x - larg * 0.4, chao), (x - larg * 0.22, chao), (x - larg * 0.04, topo + alt * 0.1), (x - larg * 0.07, topo + alt * 0.1)], fill=claro)
    if larg > 20:                                                    # sulcos da casca
        for k in range(5):
            f = (k - 2) / 5
            d.line((x + f * larg * 0.8, chao, x + f * larg * 0.12, topo + alt * 0.3), fill=escuro + (150,), width=max(2, int(larg * 0.04)))
    escura_c = tuple(int(v * 0.7) for v in cor_copa)
    clara_c = tuple(min(255, int(v * 1.45)) for v in cor_copa)
    for k in range(16):                                              # tufos de folha, do meio até o topo
        u = k / 15
        y = chao - alt * (0.4 + 0.58 * u)
        w = alt * (0.13 - 0.08 * u) * (1 + 0.15 * math.sin(k * 2.3))
        bal = math.sin(t * 1.2 + k) * alt * 0.004
        lado = -1 if k % 2 else 1
        cx_ = x + lado * w * 0.35 + bal
        _el(d, cx_, y + alt * 0.008, w, alt * 0.032, fill=escura_c)
        _el(d, cx_ - w * 0.15, y - alt * 0.006, w * 0.78, alt * 0.022, fill=cor_copa)
        _el(d, cx_ - w * 0.3, y - alt * 0.012, w * 0.4, alt * 0.01, fill=clara_c)
    _el(d, x, topo + alt * 0.02, alt * 0.02, alt * 0.03, fill=cor_copa)
    if destaque:
        d.line((x + alt * 0.12, topo, x + alt * 0.12, chao), fill=(255, 196, 36), width=6)
        for yy in (topo, chao):
            d.line((x + alt * 0.09, yy, x + alt * 0.15, yy), fill=(255, 196, 36), width=6)


def _mata_sequoias(d, t, chao, n=7, seed=1100, alt0=0.5, alt1=0.75, cor=(18, 60, 40)):
    """A mata em camadas: as do fundo azuladas pela névoa (perspectiva do ar), as da frente mais escuras."""
    for k in range(n + 3):                                           # camada de longe, na névoa
        rnd = random.Random(k + seed + 50)
        x = W * (k + 0.2) / (n + 3)
        _sequoia(d, x, chao - H * 0.03, H * (alt0 + 0.1) * (0.8 + rnd.random() * 0.4), t,
                 cor_tronco=(96, 110, 130), cor_copa=(70, 104, 120))
    d.rectangle((0, chao - H * 0.5, W, chao), fill=(200, 220, 230, 40))
    for k in range(n):
        rnd = random.Random(k + seed)
        x = W * (k + 0.5) / n + (rnd.random() - 0.5) * 60
        _sequoia(d, x, chao, H * (alt0 + (alt1 - alt0) * rnd.random()), t, cor_tronco=(96, 50, 36), cor_copa=cor)


def _predio(d, x, chao, alt, larg, andares, mostra=1.0, cor=(70, 86, 120)):
    h = alt * mostra
    d.rectangle((x - larg / 2, chao - h, x + larg / 2, chao), fill=cor)
    for k in range(andares):
        y = chao - alt * (k + 0.5) / andares
        if y < chao - h:
            break
        for j in range(3):
            wx = x - larg / 2 + larg * (j + 0.5) / 3
            d.rectangle((wx - larg * 0.1, y - alt * 0.3 / andares, wx + larg * 0.1, y + alt * 0.15 / andares), fill=(255, 220, 120) if (k + j) % 3 else (40, 50, 70))


def _hyperion(img, cena, t, dur, n, p):
    """Hyperion, a sequoia mais alta do mundo. Sem modo: você pequeno lá embaixo olhando a árvore subir até o alto
    ("pergunta"). Modos: "apresenta" (a mata e ela mais alta que as outras, com a régua), "mapa" (o litoral do oeste
    dos EUA com o alfinete na Califórnia), "achado" (duas pessoas de mochila entre os troncos, a lanterna e a fita;
    "medida"), "predio" (o prédio de 35 andares e ela crescendo até passar dele; "medida"), "tronco" (o pé do tronco
    com você ao lado e a seta da largura; "medida"), "anos" (os anéis do tronco aparecendo; "medida"), "cortadas"
    (tocos em volta e só ela de pé; "medida"), "segredo" (o mapa com a mata, interrogações e um cadeado), "multa"
    (a placa de proibido, a cerca e você barrado; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    chao = H * 0.7
    def ceu():
        img.paste(_gradiente([(30, 70, 130), (90, 150, 190), (220, 220, 190)], 0, int(chao)), (0, 0))
        _brilho_sol(d, W * 0.2, H * 0.12, 70, aneis=10)
        for k in range(5):                                           # raios de sol atravessando a névoa
            a0 = 0.5 + k * 0.17
            d.polygon([(W * 0.2, H * 0.12), (W * 0.2 + math.cos(a0) * H, H * 0.12 + math.sin(a0) * H),
                       (W * 0.2 + math.cos(a0 + 0.05) * H, H * 0.12 + math.sin(a0 + 0.05) * H)], fill=(255, 240, 200, 22))
        for k in range(4):                                           # névoa da costa
            y = H * (0.3 + k * 0.08)
            x = ((t * 30 + k * 300) % (W + 600)) - 300
            _el(d, x, y, 420, 40, fill=(220, 230, 240, 50))
    def chao_mata():
        img.paste(_gradiente([(70, 54, 36), (40, 30, 20)], 0, int(H - chao)), (0, int(chao)))
        for k in range(14):                                          # samambaias
            rnd = random.Random(k + 1200)
            x, y = rnd.random() * W, chao + 20 + rnd.random() * (H - chao - 40)
            for j in range(7):
                a = -math.pi + j * math.pi / 6 + math.sin(t + k) * 0.05
                d.line((x, y, x + math.cos(a) * 70, y + math.sin(a) * 40), fill=(60, 120, 60), width=8)
                _el(d, x + math.cos(a) * 70, y + math.sin(a) * 40, 10, 6, fill=(80, 150, 70))
        d.rectangle((0, chao, W, chao + 10), fill=(110, 140, 80, 140))
    if modo == "mapa":
        img.paste(_gradiente([(14, 50, 110), (30, 90, 160), (14, 50, 110)]), (0, 0))
        for k in range(18):                                          # ondinhas no mar
            rnd = random.Random(k + 1250)
            x, y = (rnd.random() * W * 0.4 + t * 8) % (W * 0.45), H * (0.1 + rnd.random() * 0.6)
            d.arc((x - 30, y - 8, x + 30, y + 8), 200, 340, fill=(140, 200, 240, 120), width=4)
        costa = [(W * 0.42, H * 0.12), (W * 0.36, H * 0.22), (W * 0.33, H * 0.34), (W * 0.38, H * 0.46), (W * 0.46, H * 0.56),
                 (W * 0.56, H * 0.66), (W, H * 0.66), (W, H * 0.12)]
        d.polygon(costa, fill=(90, 140, 80))
        for k in range(70):                                          # a mata vista do alto e as serras
            rnd = random.Random(k + 1260)
            x, y = W * (0.45 + rnd.random() * 0.55), H * (0.13 + rnd.random() * 0.5)
            cor = (40, 100, 56) if y < H * 0.3 else (150, 150, 90)
            _el(d, x, y, 22, 16, fill=cor + (200,))
        d.polygon([(W * 0.8, H * 0.64), (W * 0.88, H * 0.5), (W * 0.96, H * 0.64)], fill=(120, 110, 90))
        d.polygon([(W * 0.86, H * 0.54), (W * 0.88, H * 0.5), (W * 0.9, H * 0.54)], fill=(240, 244, 250))
        d.line(costa[:6], fill=(150, 200, 235, 160), width=18)       # espuma da costa
        d.line(costa[:6], fill=(230, 240, 250), width=6)
        _centro_texto(d, W * 0.7, H * 0.5, "EUA", _f(56), (230, 240, 250))
        pulo = abs(math.sin(t * 3)) * 30
        px_, py_ = W * 0.44, H * 0.22 - pulo
        _centro_texto(d, W * 0.66, H * 0.36, "CALIFÓRNIA", _f(64), p["fig"])
        _el(d, px_, py_, 36, 36, fill=p["acento"])
        d.polygon([(px_ - 30, py_ + 14), (px_ + 30, py_ + 14), (px_, py_ + 80)], fill=p["acento"])
        _el(d, px_, py_, 14, 14, fill=(255, 255, 255))
        _sequoia(d, px_, H * 0.22 + 90 + 220, 200, t)
    elif modo == "achado":
        ceu()
        _mata_sequoias(d, t, chao, n=6, alt0=0.6, alt1=0.75)
        chao_mata()
        for k, x in enumerate((W * 0.38, W * 0.58)):
            _pessoa(d, x + math.sin(t) * 20, chao + 20, 300, p["fig"], t + k, "andando", fundo=p["fundo"])
        lx, ly = W * 0.58 + 60, chao - 170                           # lanterna
        d.polygon([(lx, ly), (lx + 420, ly - 160), (lx + 420, ly + 60)], fill=(255, 240, 170, 70))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.24, str(cena["medida"]).upper(), p)
    elif modo == "predio":
        ceu()
        chao_mata()
        alt = H * 0.58
        u = _suave(t / max(0.1, dur * 0.7))
        _predio(d, W * 0.28, chao, alt * 0.74, W * 0.26, 35)
        _sequoia(d, W * 0.7, chao, alt * (0.3 + 0.7 * u), t, larg=60)
        _centro_texto(d, W * 0.28, chao - alt * 0.74 - 50, "35 ANDARES", _f(50), p["fig"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.08 + 60, str(cena["medida"]).upper(), p)
    elif modo == "tronco":
        ceu()
        chao_mata()
        tw = W * 0.62
        d.rectangle((W * 0.5 - tw / 2, 0, W * 0.5 + tw / 2, chao), fill=(150, 70, 44))
        for k in range(9):                                           # sulcos da casca
            x = W * 0.5 - tw / 2 + tw * (k + 0.5) / 9
            d.line((x, 0, x + math.sin(k) * 20, chao), fill=(110, 48, 30), width=10)
        _pessoa(d, W * 0.5, chao + 10, 240, p["fig"], t, "parado", fundo=p["fundo"])
        u = _suave(t / max(0.1, dur * 0.5))
        y = chao - 360
        x0, x1 = W * 0.5 - tw / 2 * u, W * 0.5 + tw / 2 * u
        d.line((x0, y, x1, y), fill=p["acento"], width=12)
        for xx, s_ in ((x0, 1), (x1, -1)):
            d.polygon([(xx, y), (xx + s_ * 40, y - 26), (xx + s_ * 40, y + 26)], fill=p["acento"])
        if cena.get("medida"):
            _rotulo_caixa(d, chao - 480, str(cena["medida"]).upper(), p)
    elif modo == "anos":
        d.rectangle((0, 0, W, H), fill=(40, 30, 24))
        cx, cy, R = W / 2, H * 0.45, 420
        u = _suave(t / max(0.1, dur * 0.75))
        _el(d, cx, cy, R + 30, R + 30, fill=(120, 60, 40))
        _el(d, cx, cy, R, R, fill=(214, 160, 110))
        nr = int(2 + 36 * u)
        for k in range(nr):
            rr = R * (1 - k / 38)
            _el(d, cx + math.sin(k) * 4, cy, rr, rr * 0.97, outline=(160, 100, 64), width=4)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "cortadas":
        ceu()
        chao_mata()
        u = _suave(t / max(0.1, dur * 0.6))
        for k in range(10):                                          # as outras somem e viram tocos
            rnd = random.Random(k + 1300)
            x = W * (k + 0.5) / 10 + (rnd.random() - 0.5) * 40
            if abs(x - W * 0.5) < 90:
                continue
            if u < 0.5:
                _sequoia(d, x, chao, H * 0.45 * (1 - u * 2) + 60, t, cor_tronco=(96, 50, 36), cor_copa=(18, 60, 40))
            d.rectangle((x - 34, chao - 50, x + 34, chao), fill=(150, 100, 70))
            _el(d, x, chao - 50, 34, 12, fill=(220, 180, 130))
        _sequoia(d, W * 0.5, chao, H * 0.6, t, larg=50)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.08 + 60, str(cena["medida"]).upper(), p)
    elif modo == "segredo":
        d.rectangle((0, 0, W, H), fill=(20, 60, 40))
        for k in range(60):                                          # a mata vista de cima
            rnd = random.Random(k + 1400)
            _el(d, rnd.random() * W, H * (0.1 + rnd.random() * 0.62), 50, 50, fill=(30 + int(rnd.random() * 30), 100, 60))
        for k in range(5):
            rnd = random.Random(k + 1500)
            a = (math.sin(t * 3 + k) + 1) / 2
            _centro_texto(d, W * (0.15 + rnd.random() * 0.7), H * (0.2 + rnd.random() * 0.45), "?", _f(120), p["acento"] + (int(120 + 135 * a),))
        cx, cy = W / 2, H * 0.44                                     # cadeado
        d.arc((cx - 90, cy - 190, cx + 90, cy - 10), 180, 360, fill=(230, 236, 246), width=34)
        d.rounded_rectangle((cx - 140, cy - 90, cx + 140, cy + 130), radius=30, fill=(255, 196, 36))
        _el(d, cx, cy + 10, 24, 24, fill=(60, 50, 20))
        d.rectangle((cx - 10, cy + 10, cx + 10, cy + 80), fill=(60, 50, 20))
    elif modo == "multa":
        ceu()
        _mata_sequoias(d, t, chao, n=5, alt0=0.55, alt1=0.7)
        chao_mata()
        for k in range(9):                                           # cerca
            x = W * (k + 0.5) / 9
            d.rectangle((x - 10, chao - 150, x + 10, chao), fill=(200, 170, 120))
        d.rectangle((0, chao - 130, W, chao - 110), fill=(200, 170, 120))
        d.rectangle((0, chao - 60, W, chao - 40), fill=(200, 170, 120))
        sx, sy = W * 0.7, chao - 300                                 # placa de proibido
        d.rectangle((sx - 10, sy, sx + 10, chao), fill=(120, 90, 60))
        _el(d, sx, sy, 110, 110, fill=(255, 255, 255), outline=(220, 30, 40), width=26)
        d.line((sx - 70, sy - 70, sx + 70, sy + 70), fill=(220, 30, 40), width=26)
        _pessoa(d, W * 0.28, chao + 30, 300, p["fig"], t, "parado", fundo=p["fundo"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.22, str(cena["medida"]).upper(), p)
    else:                                                            # você pequeno embaixo dela
        ceu()
        apresenta = modo == "apresenta"
        if apresenta:
            _mata_sequoias(d, t, chao, n=6, alt0=0.42, alt1=0.52)
        chao_mata()
        alt = H * (0.6 if apresenta else 0.66)
        _sequoia(d, W * 0.5, chao, alt, t, larg=70, destaque=apresenta)
        if not apresenta:
            _pessoa(d, W * 0.7, chao + 10, 150, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.22, H * 0.34, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"hyperion": _hyperion})


# ---------------------------------------------------------------- estrela de nêutrons (uma colher pesa 1 bilhão de t)
def _nebulosa(d, t, seed=3000, cores=((120, 70, 200), (40, 120, 220), (200, 80, 160))):
    """Nuvens de cor no fundo do espaço, bem suaves, mexendo devagar, e estrelas com duas profundidades."""
    for k in range(9):
        rnd = random.Random(k + seed)
        x = W * rnd.random() + math.sin(t * 0.2 + k) * 30
        y = H * (0.05 + 0.7 * rnd.random())
        r = 260 + rnd.random() * 320
        cor = cores[k % len(cores)]
        for j in range(4):
            _el(d, x, y, r * (1 - j * 0.2), r * 0.7 * (1 - j * 0.2), fill=cor + (9,))
    _estrelas(d, t, 140)
    for k in range(10):                                              # estrelas grandes com cruz de brilho
        rnd = random.Random(k + seed + 99)
        x, y = rnd.random() * W, rnd.random() * H * 0.72
        b = 0.6 + 0.4 * math.sin(t * 2 + k)
        L = 14 + 10 * b
        d.line((x - L, y, x + L, y), fill=(220, 230, 255, int(160 * b)), width=2)
        d.line((x, y - L, x, y + L), fill=(220, 230, 255, int(160 * b)), width=2)
        _el(d, x, y, 4, 4, fill=(255, 255, 255))


def _crosta(d, cx, sup, t, larg=None, curva=True):
    """A superfície da estrela de nêutrons: crosta escura azulada com rachaduras brilhando e a borda acesa."""
    if curva:
        R_ = 1400
        _el(d, cx, sup + R_, R_ + 40, R_ + 40, fill=(120, 190, 255, 60))
        _el(d, cx, sup + R_, R_, R_, fill=(34, 48, 86))
    else:
        d.rectangle((0, sup, W, H), fill=(34, 48, 86))
        d.rectangle((0, sup - 20, W, sup), fill=(120, 190, 255, 70))
    for k in range(26):                                              # rachaduras que acendem e apagam
        rnd = random.Random(k + 3100)
        x = rnd.random() * W
        y = sup + 30 + rnd.random() * (H * 0.3)
        a = 0.5 + 0.5 * math.sin(t * 2.5 + k)
        pts = [(x, y)]
        for j in range(4):
            pts.append((pts[-1][0] + (rnd.random() - 0.5) * 120, pts[-1][1] + (rnd.random() - 0.3) * 50))
        d.line(pts, fill=(120, 210, 255, int(80 + 150 * a)), width=4)
    d.line([(0, sup + 2), (W, sup + 2)] if not curva else [(0, 0), (0, 0)], fill=(200, 235, 255), width=4)


def _neutrons_bola(d, x, y, r, t, feixes=True, giro=1.0):
    """A estrela de nêutrons: bola branco-azulada com brilho e os dois feixes girando (pulsar)."""
    if feixes:
        a = t * 3.0 * giro
        for s_ in (0, math.pi):
            ang = a + s_
            L = r * 9
            for k, larg in enumerate((r * 1.2, r * 0.7, r * 0.3)):
                dx, dy = math.cos(ang) * L, math.sin(ang) * L
                px_, py_ = -math.sin(ang) * larg, math.cos(ang) * larg
                d.polygon([(x, y), (x + dx + px_, y + dy + py_), (x + dx - px_, y + dy - py_)], fill=(150, 210, 255, 40 + k * 30))
    for k in range(8, 0, -1):
        rr = r * (1 + k * 0.35)
        _el(d, x, y, rr, rr, fill=(140, 200, 255, int(30 * (1 - k / 9))))
    _el(d, x, y, r, r, fill=(225, 240, 255))
    _el(d, x - r * 0.3, y - r * 0.3, r * 0.4, r * 0.4, fill=(255, 255, 255))


def _colher(d, x, y, s, ang=0.0, brilho=True, t=0.0):
    """Colher de lado com uma bolinha brilhando na concha; (x, y) = a concha."""
    ca, sa = math.cos(ang), math.sin(ang)
    d.line((x + ca * s * 0.15, y + sa * s * 0.15, x + ca * s * 0.95, y + sa * s * 0.95), fill=(200, 205, 215), width=max(8, int(s * 0.06)))
    _el(d, x, y, s * 0.18, s * 0.11, fill=(210, 215, 225), outline=(150, 155, 170), width=4)
    if brilho:
        _el(d, x, y - s * 0.04, s * 0.2, s * 0.2, fill=(140, 200, 255, 70))
        _el(d, x, y - s * 0.03, s * 0.09, s * 0.07, fill=(230, 245, 255))


def _balanca(d, cx, cy, larg, incl):
    """Balança de dois pratos; "incl" (-1 a 1) inclina o braço (positivo desce o prato da direita).
    Devolve os centros dos pratos (esquerda, direita)."""
    d.polygon([(cx - 80, cy + 340), (cx + 80, cy + 340), (cx + 20, cy), (cx - 20, cy)], fill=(200, 170, 90))
    a = incl * 0.35
    lx, ly = cx - math.cos(a) * larg / 2, cy - math.sin(a) * larg / 2
    rx, ry = cx + math.cos(a) * larg / 2, cy + math.sin(a) * larg / 2
    d.line((lx, ly, rx, ry), fill=(220, 190, 100), width=16)
    _el(d, cx, cy, 22, 22, fill=(240, 210, 120))
    out = []
    for px_, py_ in ((lx, ly), (rx, ry)):
        d.line((px_, py_, px_ - 90, py_ + 160), fill=(220, 190, 100), width=5)
        d.line((px_, py_, px_ + 90, py_ + 160), fill=(220, 190, 100), width=5)
        d.chord((px_ - 130, py_ + 110, px_ + 130, py_ + 210), 0, 180, fill=(220, 190, 100))
        out.append((px_, py_ + 160))
    return out


def _neutrons(img, cena, t, dur, n, p):
    """A estrela de nêutrons. Sem modo: você segurando a colher brilhando, que puxa seu braço para baixo e afunda
    no chão ("pergunta"). Modos: "apresenta" (ela girando com os feixes), "explode" (a estrela gigante vermelha
    explode em anéis e sobra o pontinho), "desaba" (o miolo encolhe com as setas para dentro), "tamanho" (a bola do
    tamanho de uma cidade, com a régua; "medida"), "massa" (a balança: o Sol de um lado e a bolinha do outro, que
    pesa mais; "medida"), "colher" (a colher na balança gigante com o ponteiro voando; "medida"), "everest" (a colher
    num prato e a montanha no outro, equilibrados), "gravidade" (setas esmagando o chão e uma maçã caindo como bala;
    "medida"), "gira" (os feixes girando cada vez mais rápido; "medida"), "marshmallow" (o marshmallow caindo e o
    clarão; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    if modo == "explode":
        _nebulosa(d, t)
        u = t / max(0.1, dur)
        cx, cy = W / 2, H * 0.45
        if u < 0.4:
            r = 300 + 20 * math.sin(t * 8)
            _brilho_sol(d, cx, cy, r, cor=(255, 120, 60), aneis=8)
            _el(d, cx, cy, r, r, fill=(230, 90, 50))
            for k in range(14):                                      # manchas fervendo na superfície
                rnd = random.Random(k + 3200)
                a = rnd.random() * 6.3 + t * 0.3
                rr = r * 0.75 * rnd.random()
                _el(d, cx + math.cos(a) * rr, cy + math.sin(a) * rr, 40 + rnd.random() * 40, 30, fill=(255, 150, 70, 120))
            d.chord((cx - r, cy - r, cx + r, cy + r), -40, 140, fill=(170, 50, 40, 150))
        else:
            f = (u - 0.4) / 0.6
            for k in range(4):
                rr = 200 + f * (900 + k * 120)
                _el(d, cx, cy, rr, rr, outline=(255, 200 - k * 40, 120, int(220 * (1 - f))), width=30 - k * 5)
            if f < 0.3:
                _el(d, cx, cy, 500 * (1 - f), 500 * (1 - f), fill=(255, 255, 230, int(255 * (1 - f / 0.3))))
            _neutrons_bola(d, cx, cy, 26, t, feixes=f > 0.4)
    elif modo == "desaba":
        _nebulosa(d, t)
        cx, cy = W / 2, H * 0.45
        u = _suave(t / max(0.1, dur * 0.8))
        r = 380 * (1 - u) + 40 * u
        _el(d, cx, cy, r, r, fill=(int(255 - 30 * u), int(150 + 90 * u), int(80 + 175 * u)))
        for k in range(8):
            a = k * math.pi / 4
            r0 = r + 180 - ((t * 200) % 120)
            x0, y0 = cx + math.cos(a) * r0, cy + math.sin(a) * r0
            x1, y1 = cx + math.cos(a) * (r + 40), cy + math.sin(a) * (r + 40)
            d.line((x0, y0, x1, y1), fill=p["acento"], width=14)
            d.polygon([(x1, y1), (x1 + math.cos(a + 0.5) * 40, y1 + math.sin(a + 0.5) * 40), (x1 + math.cos(a - 0.5) * 40, y1 + math.sin(a - 0.5) * 40)], fill=p["acento"])
    elif modo == "tamanho":
        d.rectangle((0, 0, W, H), fill=(10, 16, 40))
        _nebulosa(d, t)
        chao = H * 0.68
        for k in range(14):                                          # a cidade
            rnd = random.Random(k + 1600)
            x = W * 0.08 + W * 0.84 * k / 13
            h = 80 + rnd.random() * 240
            d.rectangle((x - 30, chao - h, x + 30, chao), fill=(50, 66, 100))
            for j in range(int(h // 50)):
                d.rectangle((x - 14, chao - h + 20 + j * 50, x + 14, chao - h + 36 + j * 50), fill=(255, 220, 120))
        r = W * 0.42 * _suave(t / max(0.1, dur * 0.5))
        _neutrons_bola(d, W / 2, chao - 360 - r * 0.2, max(4, r * 0.5), t, feixes=False)
        d.line((W * 0.08, chao + 30, W * 0.92, chao + 30), fill=p["acento"], width=10)
        for xx in (W * 0.08, W * 0.92):
            d.line((xx, chao + 10, xx, chao + 50), fill=p["acento"], width=10)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo in ("massa", "everest", "colher"):
        _nebulosa(d, t)
        cx, cy = W / 2, H * 0.36
        u = _suave(t / max(0.1, dur * 0.6))
        incl = {"massa": 1.0 * u, "everest": 0.15 * math.sin(t * 3) * (1 - u), "colher": 1.0 * u}[modo]
        (lx, ly), (rx, ry) = _balanca(d, cx, cy, W * 0.56, incl)
        if modo == "massa":
            _brilho_sol(d, lx, ly - 70, 62, cor=(255, 200, 90), aneis=6)
            _neutrons_bola(d, rx, ry - 50, 26, t, feixes=False)
            _centro_texto(d, lx, ly + 110, "SOL", _f(54), p["acento"])
            _centro_texto(d, rx, ry + 110, "ELA", _f(54), p["acento2"])
        elif modo == "everest":
            d.polygon([(lx - 120, ly), (lx + 120, ly), (lx + 10, ly - 220), (lx - 20, ly - 180)], fill=(120, 110, 104))
            d.polygon([(lx - 30, ly - 165), (lx + 10, ly - 220), (lx + 44, ly - 150)], fill=(240, 244, 250))
            _colher(d, rx - 40, ry - 40, 300, ang=-0.3, t=t)
            _centro_texto(d, lx, ly + 110, "EVEREST", _f(50), p["fig"])
            _centro_texto(d, rx, ry + 110, "1 COLHER", _f(50), p["acento2"])
        else:
            _colher(d, rx - 40, ry - 40, 300, ang=-0.3, t=t)
            for k in range(4):                                       # pesos de tonelada empilhados do outro lado
                d.polygon([(lx - 90 + k * 8, ly - k * 60), (lx + 90 - k * 8, ly - k * 60), (lx + 70 - k * 8, ly - 55 - k * 60), (lx - 70 + k * 8, ly - 55 - k * 60)], fill=(80, 84, 96))
                _centro_texto(d, lx, ly - 28 - k * 60, "1 T", _f(30), p["fig"])
            if cena.get("medida"):
                _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
        if modo == "massa" and cena.get("medida"):
            _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    elif modo == "gravidade":
        d.rectangle((0, 0, W, H), fill=(6, 10, 26))
        _nebulosa(d, t)
        sup = H * 0.66
        _crosta(d, W / 2, sup, t, curva=False)
        mx_ = W * 0.5                                                # a maçã despencando como bala
        my_ = H * 0.2 + ((t * 2.2) % 1) ** 2 * (sup - H * 0.2 - 40)
        d.line((mx_, my_ - 260, mx_, my_ - 30), fill=(255, 255, 255, 90), width=10)
        _el(d, mx_, my_, 40, 38, fill=(220, 40, 50))
        _el(d, mx_ - 12, my_ - 14, 10, 8, fill=(255, 160, 160))
        d.line((mx_, my_ - 38, mx_ + 6, my_ - 60), fill=(90, 60, 30), width=6)
        for k in range(6):                                           # setas esmagando
            x = W * (0.1 + k * 0.16)
            y = sup - 380 + ((t * 600 + k * 70) % 260)
            d.line((x, y, x, y + 150), fill=p["acento"], width=16)
            d.polygon([(x - 34, y + 150), (x + 34, y + 150), (x, y + 200)], fill=p["acento"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.22, str(cena["medida"]).upper(), p)
    elif modo == "gira":
        _nebulosa(d, t)
        u = t / max(0.1, dur)
        giro = 1 + 30 * u * u
        _neutrons_bola(d, W / 2, H * 0.45, 70, t * (1 + 6 * u), giro=giro / (1 + 6 * u))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "marshmallow":
        d.rectangle((0, 0, W, H), fill=(6, 10, 26))
        _nebulosa(d, t)
        cx, sup = W / 2, H * 0.62
        _crosta(d, cx, sup, t)
        u = t / max(0.1, dur)
        if u < 0.5:
            y = H * 0.12 + (sup - H * 0.12) * (u / 0.5) ** 2
            d.rounded_rectangle((cx - 50, y - 60, cx + 50, y + 20), radius=26, fill=(255, 245, 240))
            d.line((cx, y - 200, cx, y - 80), fill=(255, 255, 255, 120), width=6)
        else:
            f = (u - 0.5) / 0.5
            _el(d, cx, sup, 200 + 700 * f, 200 + 700 * f, fill=(255, 250, 220, int(240 * (1 - f))))
            _el(d, cx, sup, 120 + 300 * f, 120 + 300 * f, fill=(255, 255, 255, int(255 * (1 - f))))
            if cena.get("medida") and f > 0.2:
                _rotulo_caixa(d, H * 0.28, str(cena["medida"]).upper(), p)
    elif modo == "apresenta":
        _nebulosa(d, t)
        _neutrons_bola(d, W / 2, H * 0.45, 110, t)
    else:                                                            # você segurando a colher pesada
        _nebulosa(d, t)
        chao = H * 0.7
        from .planetas import planeta
        k_ = ("terra_ceu", int(t * 4))
        if k_ not in _cache:
            _cache[k_] = planeta("terra", 150, t)
        terra_sp = _cache[k_]
        img.paste(terra_sp, (int(W * 0.24 - terra_sp.width / 2), int(H * 0.22 - terra_sp.height / 2)), terra_sp)
        d = ImageDraw.Draw(img, "RGBA")
        _neutrons_bola(d, W * 0.8, H * 0.14, 26, t)
        r_ = random.Random(5)
        pts = [(0, H)] + [(k, chao - 50 - r_.random() * 70 - 40 * math.sin(k / 260)) for k in range(0, W + 80, 80)] + [(W, H)]
        d.polygon(pts, fill=(70, 78, 98))                            # morros de pedra ao fundo
        img.paste(_gradiente([(110, 116, 134), (64, 70, 88)], 0, int(H - chao)), (0, int(chao)))
        for k in range(16):                                          # crateras e pedras
            rr = random.Random(k * 3 + 7)
            x_, y_, s_ = rr.random() * W, chao + 30 + rr.random() * (H - chao - 40), 20 + rr.random() * 50
            _el(d, x_, y_, s_, s_ * 0.3, fill=(80, 86, 104))
            _el(d, x_, y_ - s_ * 0.06, s_ * 0.8, s_ * 0.2, fill=(60, 66, 82))
        afunda = min(1.0, t / max(0.1, dur)) * 40
        _pessoa(d, W * 0.36, chao + afunda, 460, p["fig"], t, "segurando", fundo=p["fundo"])
        mx, my = _ESTILO.get("mao", (W * 0.5, chao - 200))
        my += 40 + afunda                                            # a colher puxando o braço para baixo
        _colher(d, mx + 120, my + 40, 260, ang=math.pi + 0.35, t=t)
        for k in range(4):                                           # rachaduras no chão
            d.line((mx + 120, chao + 4, mx + 120 + (k - 1.5) * 90, chao + 60 + k * 10), fill=(20, 24, 34), width=7)
        _anel_som(d, mx + 120, my + 40, t, (140, 200, 255), n=2, vel=200, max_r=200, larg=5)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.72, H * 0.4, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"neutrons": _neutrons})


# ---------------------------------------------------------------- tardígrado (o bicho que voltou do espaço)
def _tardigrado_bicho(d, x, y, s, t=0.0, olha=1, tun=0.0, anda=False, cor=(198, 150, 112), queimado=0.0):
    """O tardígrado (urso-d'água) de lado: corpo gordinho em gomos, 8 patinhas (4 de cada lado; aparecem as de cá)
    com garrinhas, focinho redondo. "tun" de 0 a 1 encolhe tudo numa bolinha seca e enrugada (as patas somem)."""
    cor = tuple(int(c * (1 - 0.35 * queimado)) for c in cor)
    esc = tuple(int(c * 0.72) for c in cor)
    clr = tuple(min(255, int(c * 1.12)) for c in cor)
    comp = s * (1 - 0.55 * tun)
    alt = s * (0.42 + 0.1 * tun)
    if d._image.mode != "RGBA":
        _el(d, x, y + alt * 0.6, comp * 0.55, alt * 0.1, fill=(0, 0, 0, 80))
    if tun < 0.9:                                                    # patinhas (atrás e na frente)
        for k in range(4):
            px_ = x - olha * comp * 0.36 + olha * k * comp * 0.24
            mexe = math.sin(t * 9 + k * 1.7) * s * 0.035 if anda else 0
            pl = alt * 0.5 * (1 - tun)
            pw = s * 0.07 * (1 - tun * 0.6)
            d.rounded_rectangle((px_ - pw + mexe, y + alt * 0.1, px_ + pw + mexe, y + alt * 0.1 + pl), radius=int(pw), fill=esc)
            for g in (-1, 0, 1):                                     # garrinhas
                gx = px_ + mexe + g * pw * 0.6
                d.line((gx, y + alt * 0.1 + pl, gx + olha * pw * 0.7, y + alt * 0.1 + pl + pw * 0.7), fill=(60, 40, 34), width=max(2, int(s * 0.014)))
    _el(d, x, y, comp * 0.5, alt * 0.5, fill=cor)                    # corpo
    d.chord((x - comp * 0.5, y - alt * 0.5, x + comp * 0.5, y + alt * 0.5), 15, 165, fill=esc)   # barriga na sombra
    for k in range(1, 5):                                            # gomos
        gx = x - comp * 0.5 + comp * k / 5
        d.arc((gx - comp * 0.08, y - alt * 0.48, gx + comp * 0.08, y + alt * 0.48), 280 if olha > 0 else 100, 80 if olha > 0 else 260,
              fill=esc, width=max(2, int(s * 0.012)))
    if tun > 0.3:                                                    # rugas de bolinha seca
        for k in range(7):
            rnd = random.Random(k + 4100)
            a0 = rnd.random() * 6.28
            rr = comp * 0.3 * rnd.random()
            d.arc((x + math.cos(a0) * rr - 30, y + math.sin(a0) * rr * 0.6 - 14, x + math.cos(a0) * rr + 30, y + math.sin(a0) * rr * 0.6 + 14),
                  200, 340, fill=esc + (int(220 * tun),), width=max(2, int(s * 0.01)))
    _el(d, x - olha * comp * 0.05, y - alt * 0.26, comp * 0.3, alt * 0.12, fill=clr + (170,))   # brilho de cima
    hx = x + olha * comp * 0.46                                      # cabeça e focinho
    hr = alt * (0.36 - 0.2 * tun)
    _el(d, hx, y - alt * 0.04, hr, hr * 0.95, fill=cor)
    _el(d, hx + olha * hr * 0.75, y + alt * 0.02, hr * 0.32, hr * 0.3, fill=esc)
    if tun < 0.6:
        _el(d, hx + olha * hr * 0.75, y + alt * 0.02, hr * 0.14, hr * 0.14, fill=(110, 60, 60))   # boquinha
        ex_, ey_ = hx + olha * hr * 0.2, y - alt * 0.16                                               # olhinho
        pisca = ((t + 0.7) % 3.3) < 0.12
        if pisca:
            d.line((ex_ - hr * 0.12, ey_, ex_ + hr * 0.12, ey_), fill=(40, 30, 30), width=max(2, int(s * 0.01)))
        else:
            _el(d, ex_, ey_, hr * 0.12, hr * 0.12, fill=(30, 24, 24))
            _el(d, ex_ - hr * 0.04, ey_ - hr * 0.04, hr * 0.04, hr * 0.04, fill=(255, 255, 255))


def _musgo(d, t, sup=None, seco=0.0):
    """O musgo molhado visto de muito perto (macro): fundo verde desfocado com bokeh, hastes de musgo ao fundo com
    gotas penduradas e, de "sup" para baixo, o tapete de musgo em tufos (escurecendo para baixo) onde o bicho pisa.
    "seco" de 0 a 1 amarela tudo e some com as gotas."""
    img = d._image
    sup = H * 0.6 if sup is None else sup
    mix = lambda c, v: tuple(int(a * (1 - seco) + b * seco) for a, b in zip(c, v))
    img.paste(_gradiente([mix((8, 34, 26), (60, 50, 20)), mix((26, 84, 56), (150, 120, 50)), mix((70, 140, 84), (200, 170, 80))], 0, int(sup)), (0, 0))
    _bokeh(d, t, n=20, seed=4200, cor=(200, 255, 200) if seco < 0.5 else (255, 230, 160), y0=0.05, y1=(sup / H) - 0.05)
    for camada, (alt, cor, n_) in enumerate(((0.3, (22, 66, 40), 14), (0.22, (34, 98, 52), 18))):
        cor = mix(cor, (140, 120, 64))
        for k in range(n_):
            rnd = random.Random(k + 4300 + camada * 50)
            x = W * k / (n_ - 1) + (rnd.random() - 0.5) * 50
            h_ = H * alt * (0.7 + rnd.random() * 0.6)
            bal = math.sin(t * 1.2 + k + camada) * 10
            topo = sup - h_
            d.line((x, sup + 20, x + bal, topo), fill=cor, width=8 + camada * 4)
            for j in range(7):                                       # folhinhas em espiral
                yy = topo + (sup - topo) * j / 7
                lado = 1 if j % 2 else -1
                xx = x + bal * (1 - j / 7)
                d.polygon([(xx, yy), (xx + lado * (30 + camada * 8), yy - 16), (xx, yy + 12)], fill=cor)
            if seco < 0.4 and k % 3 == 0:                            # gota d'água pendurada com brilho
                gx, gy, gr = x + bal + 14, topo + 26, 12 + camada * 6
                _el(d, gx, gy, gr, gr * 1.15, fill=(190, 240, 255, int(150 * (1 - seco * 2))))
                _el(d, gx - gr * 0.35, gy - gr * 0.4, gr * 0.3, gr * 0.3, fill=(255, 255, 255, 220))
    img.paste(_gradiente([mix((40, 96, 50), (130, 110, 56)), mix((14, 40, 24), (60, 46, 24)), (6, 16, 10)], 0, int(H - sup)), (0, int(sup)))
    for k in range(90):                                              # o tapete: tufos em fileiras, de trás para a frente
        rnd = random.Random(k + 4400)
        f = k / 90
        y = sup + (H - sup) * (f ** 1.3) + rnd.random() * 20
        x = rnd.random() * W
        r = 30 + 70 * f
        luz = 1.0 - 0.6 * f
        base = mix((46, 120, 60), (160, 136, 70))
        cor = tuple(int(c * luz) for c in base)
        _el(d, x, y, r * 1.3, r * 0.7, fill=cor)
        _el(d, x - r * 0.3, y - r * 0.3, r * 0.6, r * 0.25, fill=tuple(min(255, int(c * 1.3)) for c in cor))
        for j in range(5):
            a_ = -2.6 + j * 0.5
            d.line((x, y, x + math.cos(a_) * r * 1.1, y + math.sin(a_) * r * 0.9), fill=tuple(min(255, int(c * 1.2)) for c in cor), width=4)
        if seco < 0.4 and k % 7 == 0 and f < 0.6:
            _el(d, x + r * 0.4, y - r * 0.5, 9 + r * 0.12, 9 + r * 0.12, fill=(200, 245, 255, 170))
    d.rectangle((0, sup - 4, W, sup + 4), fill=(255, 255, 220, 30))


def _espaco_orbita(img, d, t, terra_r=560, terra_y=1.18):
    """Espaço com nebulosa, estrelas e a Terra de verdade embaixo (curva do planeta)."""
    _nebulosa(d, t, seed=3100)
    _estrelas(d, t)
    from .planetas import planeta
    tr = planeta("terra", terra_r, t * 0.3)
    _cola(img, tr, (int(W / 2 - tr.width / 2), int(H * terra_y - tr.height / 2)))
    _el(d, W / 2, H * terra_y, terra_r * 1.04, terra_r * 1.04, outline=(120, 200, 255, 90), width=14)   # atmosfera


def _capsula(d, x, y, s, t, abre=0.0):
    """A cápsula de experimentos em órbita: corpo cinza com painéis e uma tampa que abre ("abre" de 0 a 1)."""
    _el(d, x, y, s * 0.5, s * 0.42, fill=(170, 176, 190))
    d.chord((x - s * 0.5, y - s * 0.42, x + s * 0.5, y + s * 0.42), -60, 60, fill=(120, 126, 140))
    for k in range(-2, 3):
        d.line((x + k * s * 0.16, y - s * 0.4, x + k * s * 0.16, y + s * 0.4), fill=(140, 146, 160), width=3)
    _el(d, x - s * 0.18, y - s * 0.2, s * 0.12, s * 0.06, fill=(240, 244, 255, 200))
    d.rectangle((x - s * 0.95, y - s * 0.08, x - s * 0.5, y + s * 0.08), fill=(40, 70, 150))      # painéis solares
    d.rectangle((x + s * 0.5, y - s * 0.08, x + s * 0.95, y + s * 0.08), fill=(40, 70, 150))
    for k in range(4):
        d.line((x - s * 0.95 + k * s * 0.15, y - s * 0.08, x - s * 0.95 + k * s * 0.15, y + s * 0.08), fill=(90, 130, 220), width=2)
        d.line((x + s * 0.5 + k * s * 0.15, y - s * 0.08, x + s * 0.5 + k * s * 0.15, y + s * 0.08), fill=(90, 130, 220), width=2)
    if abre > 0:                                                     # a tampa abre e mostra a bandeja
        d.rectangle((x - s * 0.22, y - s * 0.44, x + s * 0.22, y - s * 0.36), fill=(60, 60, 70))
        a = abre * 1.2
        d.line((x + s * 0.22, y - s * 0.42, x + s * 0.22 - math.cos(a) * s * 0.44, y - s * 0.42 - math.sin(a) * s * 0.44), fill=(200, 206, 220), width=int(s * 0.05))
    return x, y - s * 0.44


def _tardigrado(img, cena, t, dur, n, p):
    """O tardígrado. Sem modo: ele flutuando no espaço sobre a Terra, inteiro, e você de capacete olhando com medo
    ("pergunta"). Modos: "apresenta" (andando no musgo molhado), "tamanho" (sobre uma régua de 2 mm; "medida"),
    "patas" (de perto, as 8 patinhas contadas), "seca" (o musgo seca e ele encolhe), "tun" (a bolinha seca com o
    coração parando), "foguete" (o foguete subindo com a cápsula; "medida" = ano), "orbita" (a cápsula aberta em
    órbita com as bolinhas na bandeja, frio e radiação batendo; "medida"), "gota" (de volta: uma gota d'água cai e
    ele incha e acorda), "acorda" (várias bolinhas virando bichos e andando), "uv" (a luz forte do Sol: a maioria
    escurece e poucas acordam; "medida"), "ovos" (ele com os ovinhos chocando). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.6
    if modo == "apresenta":
        _musgo(d, t, chao)
        x = W * (0.42 + 0.12 * math.sin(t * 0.5))
        _tardigrado_bicho(d, x, chao - 620 * 0.26, 620, t, anda=True)
    elif modo == "tamanho":
        _musgo(d, t, chao)
        rx0, rx1, ry = W * 0.08, W * 0.92, chao - 40
        d.rounded_rectangle((rx0, ry, rx1, ry + 120), radius=10, fill=(240, 220, 150), outline=(120, 90, 40), width=4)
        for k in range(21):
            x = rx0 + 30 + (rx1 - rx0 - 60) * k / 20
            alt = 60 if k % 10 == 0 else 34 if k % 5 == 0 else 20
            d.line((x, ry, x, ry + alt), fill=(60, 40, 20), width=4)
        for k, txt in enumerate(("0", "1 mm", "2 mm")):
            _centro_texto(d, rx0 + 30 + (rx1 - rx0 - 60) * k / 2, ry + 90, txt, _f(38), (60, 40, 20))
        mm = (rx1 - rx0 - 60) / 2
        a = _suave(u / 0.5)
        _tardigrado_bicho(d, rx0 + 30 + mm * 0.7 + mm * 0.05 * a, ry - mm * 0.26, mm * 1.35, t, anda=a < 1)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    elif modo == "patas":
        _musgo(d, t, chao)
        _tardigrado_bicho(d, W * 0.5, chao - 860 * 0.26, 860, t, anda=True)
        s, alt = 860, 860 * 0.42
        vis = min(4, int(u * 6) + 1)
        for k in range(vis):                                         # conta as patinhas da frente
            px_ = W * 0.5 - s * 0.36 + k * s * 0.24
            _el(d, px_, chao + 70, 42, 42, fill=p["acento"])
            _centro_texto(d, px_, chao + 70, str(k + 1), _f(44), (20, 20, 30))
        if u > 0.7:
            _rotulo_caixa(d, H * 0.24, "+ 4 DO OUTRO LADO", p)
    elif modo in ("seca", "tun"):
        seco = _suave(u / 0.7) if modo == "seca" else 1.0
        _musgo(d, t, chao, seco=seco)
        tun = _suave((u - 0.3) / 0.6) if modo == "seca" else 1.0
        _tardigrado_bicho(d, W * 0.5, chao - 640 * 0.26, 640, t, tun=tun)
        if modo == "seca":
            _ondas_calor(d, H * 0.25, chao, t)
        else:
            bat = 1 + 0.15 * max(0.0, math.sin(t * (6 - 5 * _suave(u))))       # o "coração" desacelerando
            d.line((W * 0.12, H * 0.3, W * 0.35, H * 0.3), fill=p["acento2"], width=8)
            pico = 120 * (1 - _suave(u)) * (bat - 1) / 0.15
            d.line((W * 0.35, H * 0.3, W * 0.42, H * 0.3 - pico, W * 0.48, H * 0.3 + pico * 0.6, W * 0.54, H * 0.3), fill=p["acento2"], width=8)
            d.line((W * 0.54, H * 0.3, W * 0.88, H * 0.3), fill=p["acento2"], width=8)
    elif modo == "foguete":
        img.paste(_gradiente([(6, 12, 40), (40, 70, 140), (240, 160, 110)]), (0, 0))
        _estrelas(d, t, n=40)
        sobe = _suave(u) * H * 0.35
        fx, fy = W * 0.5, H * 0.62 - sobe
        for k in range(14):                                          # fogo e fumaça
            f = (t * 2 + k / 14) % 1
            _el(d, fx + math.sin(k * 3) * 60 * f, fy + 260 + f * 600, 60 + 160 * f, 60 + 160 * f, fill=(240, 236, 230, int(200 * (1 - f))))
        _el(d, fx, fy + 260, 50, 110, fill=(255, 200, 80))
        _el(d, fx, fy + 240, 26, 60, fill=(255, 250, 220))
        d.rounded_rectangle((fx - 70, fy - 200, fx + 70, fy + 230), radius=30, fill=(236, 238, 244))
        d.rectangle((fx + 20, fy - 180, fx + 70, fy + 230), fill=(196, 204, 222))
        d.polygon([(fx - 70, fy - 190), (fx, fy - 330), (fx + 70, fy - 190)], fill=(230, 60, 50))
        for sx in (-1, 1):
            d.polygon([(fx + sx * 70, fy + 120), (fx + sx * 140, fy + 240), (fx + sx * 70, fy + 230)], fill=(230, 60, 50))
        d.rectangle((0, H * 0.9, W, H), fill=(30, 30, 40))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo in ("orbita", "uv"):
        _espaco_orbita(img, d, t)
        if modo == "uv":
            _brilho_sol(d, W * 0.85, H * 0.2, 90, aneis=12)
            for k in range(7):                                       # raios do Sol varrendo
                f = (t * 0.8 + k / 7) % 1
                y = H * 0.22 + k * 60
                d.line((W * 0.85, H * 0.2, W * 0.85 - W * 0.9 * f, y + 300 * f), fill=(200, 140, 255, int(160 * (1 - f))), width=10)
        cx, cy = W * 0.5, H * 0.44
        _capsula(d, cx, cy + 170, 380, t, abre=1.0)
        d.rounded_rectangle((cx - 300, cy - 110, cx + 300, cy + 40), radius=20, fill=(60, 66, 80), outline=(160, 170, 190), width=6)
        for k in range(6):                                           # as bolinhas secas na bandeja
            bx = cx - 225 + k * 90
            queimado = 0.0
            if modo == "uv":
                queimado = _suave((u - 0.2) / 0.5) * (0.0 if k == 2 else 1.0)
            _tardigrado_bicho(d, bx, cy - 35, 120, t, tun=1.0, queimado=queimado)
        if modo == "orbita":
            for k in range(10):                                      # radiação cósmica cruzando
                rnd = random.Random(k + 4500)
                f = (t * 0.7 + rnd.random()) % 1
                x0 = rnd.random() * W
                d.line((x0, f * H - 120, x0 + 60, f * H), fill=(150, 230, 255, 200), width=5)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo == "gota":
        _musgo(d, t, chao, seco=0.3)
        gy = H * 0.05 + (H * 0.4) * _suave(u / 0.35)
        if u < 0.38:
            _el(d, W * 0.5, gy, 50, 64, fill=(170, 230, 255, 230))
            _el(d, W * 0.48, gy - 20, 14, 14, fill=(255, 255, 255))
        else:
            f = (u - 0.38) / 0.62
            _el(d, W * 0.5, chao, 200 + 260 * min(1, f * 3), 30, fill=(170, 230, 255, int(140 * (1 - f))))
        tun = 1.0 - _suave((u - 0.4) / 0.45)
        _tardigrado_bicho(d, W * 0.5, chao - 640 * 0.26, 640, t, tun=tun, anda=tun < 0.1)
    elif modo == "acorda":
        _musgo(d, t, chao)
        for k in range(5):
            rnd = random.Random(k + 4600)
            x, y = W * (0.18 + 0.16 * k), chao - 60 + (k % 2) * 110
            tun = 1.0 - _suave((u - 0.1 - k * 0.1) / 0.3)
            _tardigrado_bicho(d, x + (1 - tun) * 30 * math.sin(t + k), y, 230, t + k, tun=tun, anda=tun < 0.1, olha=1 if k % 2 else -1)
    elif modo == "ovos":
        _musgo(d, t, chao)
        _tardigrado_bicho(d, W * 0.34, chao - 520 * 0.26, 520, t)
        for k in range(6):
            ox, oy = W * 0.64 + (k % 3) * 120, chao + 30 + (k // 3) * 90
            choca = _suave((u - 0.3 - k * 0.06) / 0.3)
            if choca < 1:
                _el(d, ox, oy, 46, 52, fill=(245, 236, 200), outline=(200, 180, 140), width=4)
                _el(d, ox - 14, oy - 16, 12, 12, fill=(255, 255, 255))
            if choca > 0:
                _tardigrado_bicho(d, ox + choca * 20, oy - 20, 150 * choca + 20, t + k, anda=True)
    else:                                                            # ele flutuando no espaço, e você
        _espaco_orbita(img, d, t)
        bx = W * 0.6 + math.sin(t * 0.6) * 30
        by = H * 0.36 + math.sin(t * 0.9) * 24
        _tardigrado_bicho(d, bx, by, 600, t, anda=True)
        for k in range(5):                                           # bolhas de vácuo/brilho em volta
            a = t * 0.6 + k * 1.25
            _el(d, bx + math.cos(a) * 380, by + math.sin(a) * 200, 8, 8, fill=(200, 240, 255, 180))
        _pessoa(d, W * 0.26, H * 0.74 + math.sin(t * 1.1) * 14, 470, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.8, H * 0.6, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"tardigrado": _tardigrado})


# ---------------------------------------------------------------- piche (o experimento da gota mais lenta)
def _laboratorio(d, t, chao=None, luz=1.0):
    """Um laboratório antigo de universidade: parede em degradê quente, janela com luz entrando, prateleira com
    frascos, armário de madeira ao fundo e a bancada. "luz" de 0 a 1 apaga tudo (queda de energia)."""
    img = d._image
    chao = H * 0.64 if chao is None else chao
    k_ = 0.18 + 0.82 * luz
    m = lambda c: tuple(int(v * k_) for v in c)
    img.paste(_gradiente([m((40, 46, 66)), m((96, 88, 92)), m((150, 120, 96))], 0, int(chao)), (0, 0))
    jx0, jy0, jx1, jy1 = W * 0.62, H * 0.1, W * 0.94, H * 0.36         # janela
    d.rectangle((jx0, jy0, jx1, jy1), fill=m((150, 196, 230)))
    d.rectangle((jx0, jy0 + (jy1 - jy0) * 0.6, jx1, jy1), fill=m((90, 150, 100)))
    for x in (jx0, (jx0 + jx1) / 2, jx1):
        d.line((x, jy0, x, jy1), fill=m((70, 50, 40)), width=14)
    for y in (jy0, (jy0 + jy1) / 2, jy1):
        d.line((jx0, y, jx1, y), fill=m((70, 50, 40)), width=14)
    if luz > 0.5:                                                   # feixe de luz com poeira
        d.polygon([(jx0, jy0), (jx1, jy0), (W * 0.7, chao), (W * 0.2, chao)], fill=(255, 236, 190, 22))
        for k in range(14):
            rnd = random.Random(k + 5000)
            x = W * (0.25 + 0.5 * rnd.random()) + math.sin(t * 0.5 + k) * 20
            y = H * (0.2 + 0.4 * rnd.random()) + math.cos(t * 0.4 + k) * 20
            _el(d, x, y, 4, 4, fill=(255, 246, 220, 140))
    d.rectangle((W * 0.04, H * 0.22, W * 0.5, H * 0.235), fill=m((110, 76, 50)))   # prateleira com frascos
    for k, cor in enumerate(((90, 170, 220), (220, 120, 70), (120, 200, 130), (230, 200, 90), (170, 120, 210))):
        x = W * 0.08 + k * W * 0.085
        alt = 70 + (k % 3) * 26
        d.rounded_rectangle((x, H * 0.22 - alt, x + 54, H * 0.22), radius=10, fill=m(cor) + (200,), outline=m((230, 236, 240)), width=3)
        d.rectangle((x + 16, H * 0.22 - alt - 18, x + 38, H * 0.22 - alt), fill=m((80, 60, 50)))
    img.paste(_gradiente([m((120, 80, 52)), m((70, 44, 28)), m((30, 20, 14))], 0, int(H - chao)), (0, int(chao)))
    d.rectangle((0, chao, W, chao + 26), fill=m((150, 104, 66)))
    for k in range(10):                                             # veios da madeira da bancada
        y = chao + 60 + k * (H - chao) / 10
        d.arc((-200 + k * 37 % 200, y - 20, W + 200, y + 30), 190, 350, fill=m((90, 58, 36)), width=4)


def _funil_piche(d, cx, top, s, t, gota=0.3, cai=0.0, cupula=True, cortado=True, k_=1.0):
    """O funil de vidro com o piche preto e brilhante, no suporte, com o béquer embaixo e a cúpula de vidro.
    "gota" de 0 a 1 é o quanto a gota já desceu do bico; "cai" de 0 a 1 é a gota soltando e caindo no béquer.
    Devolve (x, y) da ponta da gota."""
    m = lambda c: tuple(int(v * k_) for v in c)
    fw, fh = s * 0.5, s * 0.42
    bico_y = top + fh + s * 0.2
    base = top + s * 1.45
    d.rectangle((cx - s * 0.5, base, cx + s * 0.5, base + s * 0.05), fill=m((70, 60, 54)))     # base do suporte
    d.rectangle((cx + s * 0.38, top - s * 0.1, cx + s * 0.42, base), fill=m((90, 90, 96)))      # haste
    d.rectangle((cx - fw * 0.6, top + fh * 0.3, cx + s * 0.42, top + fh * 0.36), fill=m((90, 90, 96)))   # braçadeira
    by0 = base - s * 0.42                                           # béquer com as gotas antigas
    d.rounded_rectangle((cx - s * 0.22, by0, cx + s * 0.22, base), radius=int(s * 0.04), fill=(200, 230, 255, 50), outline=m((210, 230, 240)), width=4)
    nivel = s * 0.12
    d.rounded_rectangle((cx - s * 0.2, base - nivel, cx + s * 0.2, base - 4), radius=int(s * 0.03), fill=m((14, 12, 12)))
    for k in range(4):
        _el(d, cx - s * 0.12 + k * s * 0.08, base - nivel, s * 0.05, s * 0.025, fill=m((22, 20, 20)))
    d.polygon([(cx - fw, top), (cx + fw, top), (cx + s * 0.035, top + fh), (cx - s * 0.035, top + fh)], fill=m((10, 9, 10)))   # piche no funil
    _el(d, cx, top, fw, s * 0.05, fill=m((24, 22, 24)))
    d.line((cx - fw * 0.75, top + s * 0.03, cx - s * 0.06, top + fh * 0.9), fill=(255, 255, 255, 70), width=max(3, int(s * 0.02)))   # brilho
    if cortado:
        d.rectangle((cx - s * 0.035, top + fh, cx + s * 0.035, bico_y), fill=m((10, 9, 10)))   # haste do funil (cortada)
    d.polygon([(cx - fw - 6, top - 6), (cx + fw + 6, top - 6), (cx + s * 0.05, top + fh + 4), (cx - s * 0.05, top + fh + 4)], outline=m((220, 236, 246)))
    d.line((cx - fw - 6, top - 6, cx - s * 0.05, top + fh + 4), fill=(220, 236, 246, 200), width=5)
    d.line((cx + fw + 6, top - 6, cx + s * 0.05, top + fh + 4), fill=(220, 236, 246, 200), width=5)
    d.rectangle((cx - s * 0.05, top + fh, cx + s * 0.05, bico_y), outline=(220, 236, 246, 200), width=4)
    gx, gy = cx, bico_y
    if cortado:
        if cai <= 0:
            comp = s * (0.04 + 0.3 * gota)                          # a gota esticando
            r = s * (0.03 + 0.05 * gota)
            d.polygon([(cx - s * 0.035, bico_y), (cx + s * 0.035, bico_y), (cx + r * 0.6, bico_y + comp - r), (cx - r * 0.6, bico_y + comp - r)], fill=m((10, 9, 10)))
            _el(d, cx, bico_y + comp - r * 0.3, r, r * 1.1, fill=m((10, 9, 10)))
            _el(d, cx - r * 0.35, bico_y + comp - r * 0.6, r * 0.25, r * 0.3, fill=(255, 255, 255, 90))
            gy = bico_y + comp + r * 0.8
        else:
            yy = bico_y + s * 0.3 + (base - nivel - bico_y - s * 0.3) * _suave(cai)
            r = s * 0.08
            _el(d, cx, yy, r * 0.9, r * 1.2, fill=m((10, 9, 10)))
            gy = yy
    if cupula:                                                      # cúpula de vidro por cima de tudo
        d.rounded_rectangle((cx - s * 0.62, top - s * 0.3, cx + s * 0.62, base + 4), radius=int(s * 0.3), outline=(220, 240, 255, 110), width=6, fill=(200, 230, 255, 18))
        d.line((cx - s * 0.5, top - s * 0.1, cx - s * 0.5, base - s * 0.2), fill=(255, 255, 255, 70), width=10)
    return gx, gy


def _relogio_parede(d, x, y, r, t, vel=1.0, p=None):
    _el(d, x, y, r + 10, r + 10, fill=(70, 50, 40))
    _el(d, x, y, r, r, fill=(246, 240, 226))
    for k in range(12):
        a = k / 12 * 6.283
        d.line((x + math.cos(a) * r * 0.82, y + math.sin(a) * r * 0.82, x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95), fill=(60, 50, 40), width=5)
    a1, a2 = t * vel * 6.283 - 1.57, t * vel / 12 * 6.283 - 1.57
    d.line((x, y, x + math.cos(a1) * r * 0.8, y + math.sin(a1) * r * 0.8), fill=(40, 30, 30), width=6)
    d.line((x, y, x + math.cos(a2) * r * 0.55, y + math.sin(a2) * r * 0.55), fill=(40, 30, 30), width=9)
    _el(d, x, y, 10, 10, fill=(200, 50, 40))


def _calendario(d, x, y, w, ano, t, voando=True):
    """Bloco de calendário com o ano; as folhas arrancadas voam."""
    d.rounded_rectangle((x - w / 2, y - w * 0.6, x + w / 2, y + w * 0.6), radius=14, fill=(250, 248, 240), outline=(80, 70, 60), width=4)
    d.rectangle((x - w / 2, y - w * 0.6, x + w / 2, y - w * 0.3), fill=(220, 50, 50))
    _centro_texto(d, x, y + w * 0.12, str(ano), _f(int(w * 0.32)), (40, 30, 30))
    if voando:
        for k in range(3):
            f = (t * 1.5 + k / 3) % 1
            fx, fy = x + f * w * 1.6, y - w * 0.3 - f * w * 1.2 + math.sin(f * 9) * 20
            d.polygon([(fx, fy), (fx + w * 0.4, fy - 10), (fx + w * 0.42, fy + w * 0.4), (fx + 6, fy + w * 0.44)], fill=(250, 248, 240, int(230 * (1 - f))))


def _piche(img, cena, t, dur, n, p):
    """O experimento da gota de piche (Austrália, desde 1927). Sem modo: o funil na cúpula de vidro e você
    esperando do lado, com o relógio voando ("pergunta"). Modos: "mapa" (a Terra virando até a Austrália com o
    alvo), "funil" (o funil de perto, o piche parecendo pedra), "compara" (a água pingando rápido de um lado e o
    piche parado do outro; "medida"), "corta" (a ponta do funil é cortada e o piche começa a descer; "medida" =
    ano), "gota" (a gota esticando enquanto o calendário corre; "medida"), "ninguem" (você cochila e a gota cai
    quando ninguém olha), "apagao" (a câmera gravando, a luz apaga e a gota cai no escuro; "medida"), "recorde"
    (a cúpula no pódio com a medalha; "medida"), "proxima" (a gota gorda quase soltando, você de olho). "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.64
    if modo == "mapa":
        _nebulosa(d, t, seed=5100)
        _estrelas(d, t)
        from .globo import terra
        R = 440
        tr = terra(R, lon=1.2 + 1.1 * _suave(u / 0.7), inclina=-0.3)
        _cola(img, tr, (int(W / 2 - tr.width / 2), int(H * 0.46 - tr.height / 2)))
        if u > 0.7:
            px_, py_ = W / 2 + R * 0.14, H * 0.46 + R * 0.18
            pul = 30 + 20 * abs(math.sin(t * 4))
            _el(d, px_, py_, pul, pul, outline=p["acento"], width=8)
            _el(d, px_, py_, 12, 12, fill=p["acento"])
            _rotulo_caixa(d, H * 0.16, "AUSTRÁLIA", p)
    elif modo == "funil":
        _laboratorio(d, t, chao)
        _funil_piche(d, W / 2, H * 0.24, 820, t, gota=0.2, cupula=False)
        for k in range(3):                                           # "parece pedra": as rachaduras de brilho
            d.line((W / 2 - 200 + k * 140, H * 0.25, W / 2 - 160 + k * 140, H * 0.29), fill=(255, 255, 255, 60), width=4)
    elif modo == "compara":
        _laboratorio(d, t, chao)
        gx, gy = _funil_piche(d, W * 0.27, H * 0.33, 420, t, gota=0.05, cupula=False, cortado=True)
        for k in range(3):                                           # água: gotas caindo sem parar
            f = (t * 2.2 + k / 3) % 1
            _el(d, W * 0.73, H * 0.33 + 260 + f * 300, 16, 20, fill=(150, 220, 255, 230))
        d.polygon([(W * 0.73 - 210, H * 0.33), (W * 0.73 + 210, H * 0.33), (W * 0.73 + 15, H * 0.33 + 176), (W * 0.73 - 15, H * 0.33 + 176)], fill=(110, 190, 240, 200))
        d.rectangle((W * 0.73 - 15, H * 0.33 + 176, W * 0.73 + 15, H * 0.33 + 250), fill=(110, 190, 240, 200))
        _centro_texto(d, W * 0.27, H * 0.28, "PICHE", _f(56), p["fig"])
        _centro_texto(d, W * 0.73, H * 0.28, "ÁGUA", _f(56), p["acento2"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo == "corta":
        _laboratorio(d, t, chao)
        corte = u > 0.4
        _funil_piche(d, W / 2, H * 0.24, 760, t, gota=0.15 * _suave((u - 0.5) / 0.5), cupula=False, cortado=corte)
        bico = H * 0.24 + 760 * 0.62
        if not corte:                                                # a haste comprida ainda fechada
            d.rectangle((W / 2 - 27, bico, W / 2 + 27, bico + 120), fill=(30, 30, 34), outline=(220, 236, 246), width=4)
        sx = W / 2 + 120 - 40 * _suave(u / 0.4)                      # a serrinha
        d.rectangle((sx, bico - 10, sx + 220, bico + 12), fill=(200, 204, 214))
        d.rectangle((sx + 220, bico - 26, sx + 300, bico + 28), fill=(170, 60, 40))
        if corte and u < 0.75:                                       # o pedaço cortado caindo
            f = (u - 0.4) / 0.35
            d.rectangle((W / 2 - 27, bico + 20 + f * 400, W / 2 + 27, bico + 140 + f * 400), fill=(30, 30, 34), outline=(220, 236, 246), width=4)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "gota":
        _laboratorio(d, t, chao)
        _funil_piche(d, W * 0.4, H * 0.24, 700, t, gota=_suave(u))
        _calendario(d, W * 0.82, H * 0.5, 190, 1931 + int(_suave(u) * 7), t)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "ninguem":
        _laboratorio(d, t, chao)
        cai = _suave((u - 0.5) / 0.3)
        _funil_piche(d, W * 0.62, H * 0.24, 640, t, gota=0.95, cai=cai)
        _pessoa(d, W * 0.2, H * 0.73, 480, p["fig"], t, "parado", fundo=p["fundo"])
        for k in range(3):                                           # cochilando: Zzz
            f = (t * 0.6 + k / 3) % 1
            _centro_texto(d, W * 0.3 + f * 90, H * 0.42 - f * 160, "Z", _f(int(50 + 40 * f)), (230, 236, 255, int(255 * (1 - f))))
        if cai > 0.95:
            _centro_texto(d, W * 0.62, H * 0.82, "PLOC", _f(80), p["acento"])
    elif modo == "apagao":
        luz = 1.0 if u < 0.4 else 0.0
        _laboratorio(d, t, chao, luz=luz)
        cai = _suave((u - 0.55) / 0.3)
        _funil_piche(d, W * 0.36, H * 0.24, 620, t, gota=0.95, cai=cai, k_=1.0 if luz else 0.4)
        cx_, cy_ = W * 0.8, H * 0.5                                  # a câmera no tripé
        for a in (-0.3, 0.0, 0.3):
            d.line((cx_, cy_ + 60, cx_ + math.sin(a) * 260, chao + 160), fill=(40, 40, 46), width=10)
        d.rounded_rectangle((cx_ - 110, cy_ - 70, cx_ + 90, cy_ + 70), radius=16, fill=(30, 32, 40))
        _el(d, cx_ - 130, cy_, 50, 50, fill=(20, 20, 24), outline=(90, 110, 150), width=8)
        if luz and int(t * 2) % 2 == 0:
            _el(d, cx_ + 60, cy_ - 40, 14, 14, fill=(240, 40, 40))
            _centro_texto(d, cx_ - 10, cy_ - 120, "REC", _f(46), (240, 60, 60))
        if not luz:
            _centro_texto(d, W / 2, H * 0.205, "SEM ENERGIA", _f(58), p["acento"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.14, str(cena["medida"]).upper(), p)
    elif modo == "recorde":
        _laboratorio(d, t, chao)
        d.rectangle((W * 0.2, H * 0.66, W * 0.8, H * 0.74), fill=(220, 180, 60))
        d.rectangle((W * 0.2, H * 0.66, W * 0.8, H * 0.675), fill=(255, 226, 120))
        _funil_piche(d, W / 2, H * 0.66 - 520 * 1.45, 520, t, gota=0.6)
        for k in range(16):                                          # confete
            rnd = random.Random(k + 5200)
            f = (t * 0.4 + rnd.random()) % 1
            x = rnd.random() * W
            cor = ((255, 196, 36), (86, 214, 255), (240, 80, 80), (120, 220, 140))[k % 4]
            d.rectangle((x, f * H, x + 18, f * H + 30), fill=cor)
        mx, my = W * 0.5, H * 0.715
        d.polygon([(mx - 60, my - 140), (mx - 20, my - 60), (mx + 20, my - 60), (mx + 60, my - 140)], fill=(40, 90, 200))
        _el(d, mx, my, 64, 64, fill=(255, 200, 40), outline=(200, 140, 20), width=8)
        _centro_texto(d, mx, my, "1º", _f(56), (120, 70, 10))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.14, str(cena["medida"]).upper(), p)
    else:                                                            # você esperando a gota
        _laboratorio(d, t, chao)
        prox = modo == "proxima"
        gota = 0.97 + 0.03 * math.sin(t * 3) if prox else 0.55 + 0.1 * _suave(u)
        _funil_piche(d, W * 0.62, H * 0.22, 660, t, gota=gota)
        _relogio_parede(d, W * 0.2, H * 0.12, 80, t, vel=3.0)
        _pessoa(d, W * 0.22, H * 0.73, 460, p["fig"], t, "apontando" if prox else "tremendo", fundo=p["fundo"])
        if prox:
            pul = 1 + 0.1 * math.sin(t * 6)
            _el(d, W * 0.62, H * 0.22 + 660 * 0.95, 90 * pul, 90 * pul, outline=p["acento"], width=8)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.86, H * 0.42, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"piche": _piche})


# ---------------------------------------------------------------- Monte Olimpo (o maior vulcão do Sistema Solar)
def _ceu_marte(d, chao, t, poeira=True):
    """Céu de Marte de dia (caramelo, mais claro no horizonte), Sol pequeno e pálido, poeira no ar e chão
    avermelhado com pedras e sombra, escurecendo para baixo."""
    img = d._image
    img.paste(_gradiente([(70, 46, 40), (168, 112, 80), (226, 176, 132)], 0, int(chao)), (0, 0))
    _brilho_sol(d, W * 0.8, H * 0.12, 34, cor=(255, 236, 210), aneis=8)
    if poeira:
        for k in range(10):
            rnd = random.Random(k + 6000)
            x = (rnd.random() * W + t * 30 * (0.5 + rnd.random())) % (W + 400) - 200
            y = chao - H * (0.03 + 0.2 * rnd.random())
            _el(d, x, y, 200 + 160 * rnd.random(), 40 + 30 * rnd.random(), fill=(240, 200, 160, 26))
    img.paste(_gradiente([(176, 96, 60), (120, 60, 38), (54, 28, 20)], 0, int(H - chao)), (0, int(chao)))
    for k in range(70):                                              # pedras com sombra
        rnd = random.Random(k + 6100)
        f = k / 70
        y = chao + (H - chao) * (f ** 1.2) + 10
        x = rnd.random() * W
        r = 6 + 40 * f * rnd.random() + 4
        _el(d, x + r * 0.4, y + r * 0.35, r * 1.2, r * 0.4, fill=(30, 14, 10, 90))
        _el(d, x, y, r * 1.1, r * 0.7, fill=(110 - int(40 * f), 58 - int(20 * f), 40 - int(14 * f)))
        _el(d, x - r * 0.3, y - r * 0.3, r * 0.5, r * 0.25, fill=(190, 120, 84, 160))


def _olimpo_perfil(d, cx, base, larg, alt, cor=(150, 82, 56), penhasco=0.12, caldeira=0.1, lava=0.0, t=0.0):
    """O Monte Olimpo de lado: escudo largo e baixo, com o paredão nas bordas e a caldeira afundada no topo.
    Lado esquerdo iluminado, direito na sombra. "lava" de 0 a 1 acende rios de lava na encosta."""
    pc = alt * penhasco / 0.12 * 0.4                                  # altura do paredão (fração da altura)
    pts_e, pts_d = [], []
    n = 30
    for k in range(n + 1):
        f = k / n                                                    # 0 = borda, 1 = topo
        x = cx - larg / 2 + (larg / 2 - larg * caldeira) * f
        y = base - pc - (alt - pc) * (1 - (1 - f) ** 2.2)
        pts_e.append((x, y))
        pts_d.append((2 * cx - x, y))
    topo = pts_e[-1][1]
    clar = tuple(min(255, int(c * 1.18)) for c in cor)
    som = tuple(int(c * 0.66) for c in cor)
    poli = [(cx - larg / 2 - 10, base), (cx - larg / 2, base - pc)] + pts_e + [(cx, topo + alt * 0.05)] + pts_d[::-1] + [(cx + larg / 2, base - pc), (cx + larg / 2 + 10, base)]
    d.polygon(poli, fill=cor)
    d.polygon([(cx, topo + alt * 0.05)] + pts_d[::-1] + [(cx + larg / 2, base - pc), (cx + larg / 2 + 10, base), (cx, base)], fill=som)
    d.polygon([(cx - larg / 2 - 10, base), (cx - larg / 2, base - pc), pts_e[0], (pts_e[0][0] + larg * 0.02, base)], fill=clar)   # paredão no sol
    for k in range(1, 6):                                            # camadas de lava antigas na encosta
        f = k / 6
        i = int(f * n)
        d.line(pts_e[i:] + [(cx, topo + alt * 0.05)], fill=tuple(int(c * (0.86 + 0.04 * k)) for c in cor), width=3)
    if lava > 0:
        for k in range(3):
            i = 8 + k * 7
            x0, y0 = pts_e[min(n, i + 6)]
            x1, y1 = pts_e[i]
            br = 0.6 + 0.4 * math.sin(t * 4 + k)
            d.line((x0, y0 + 4, (x0 + x1) / 2, (y0 + y1) / 2 + 8, x1, y1 + 10), fill=(255, int(120 + 80 * br), 40, int(255 * lava)), width=max(10, int(larg * 0.014)))
    d.ellipse((cx - larg * caldeira, topo - alt * 0.02, cx + larg * caldeira, topo + alt * 0.08), fill=som)   # caldeira
    return topo, pc


def _olimpo(img, cena, t, dur, n, p):
    """O Monte Olimpo, em Marte. Sem modo: você no pé do paredão olhando para cima, a montanha sumindo no céu
    ("pergunta"). Modos: "apresenta" (Marte girando, o vulcão marcado), "everest" (o Everest e o Olimpo lado a lado,
    em escala; "medida"), "largura" (o escudo inteiro com a régua de ponta a ponta; "medida"), "paredao" (o paredão
    de perto, com você minúsculo embaixo; "medida"), "rampa" (você subindo a encosta quase plana), "caldeira" (o topo
    visto de cima, as crateras afundando uma dentro da outra; "medida"), "crosta" (corte: a crosta parada sobre o
    ponto quente; "empilha": a lava saindo e empilhando camada por camada), "volume" (os vulcõezinhos enchendo o
    Olimpo; "medida"), "lava" (rios de lava acesos e depois apagando; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.66
    if modo == "apresenta":
        _nebulosa(d, t, seed=6200, cores=((160, 70, 60), (60, 80, 180), (200, 110, 80)))
        _estrelas(d, t)
        from .planetas import planeta
        R = 420 + 60 * _suave(u)
        mr = planeta("marte", R, t * 0.4)
        _cola(img, mr, (int(W / 2 - mr.width / 2), int(H * 0.46 - mr.height / 2)))
        vx, vy = W / 2 - R * 0.3, H * 0.46 - R * 0.2                 # o vulcão: um disco marcado
        _el(d, vx, vy, R * 0.16, R * 0.12, fill=(200, 140, 110, 140))
        _el(d, vx, vy, R * 0.04, R * 0.03, fill=(90, 50, 40))
        pul = 1 + 0.12 * math.sin(t * 4)
        _el(d, vx, vy, R * 0.22 * pul, R * 0.18 * pul, outline=p["acento"], width=8)
    elif modo == "everest":
        _ceu_marte(d, chao, t)
        u2 = _suave(u / 0.6)
        esc = H * 0.5 / 25.0                                         # pixels por km
        ex = W * 0.2                                                 # Everest (8,8 km)
        ea = 8.8 * esc * u2
        d.polygon([(ex - 150, chao), (ex - 20, chao - ea), (ex + 10, chao - ea * 0.92), (ex + 150, chao)], fill=(120, 120, 136))
        d.polygon([(ex - 50, chao - ea * 0.7), (ex - 20, chao - ea), (ex + 10, chao - ea * 0.92), (ex + 40, chao - ea * 0.7)], fill=(240, 244, 250))
        _olimpo_perfil(d, W * 1.05, chao, W * 1.3, 25 * esc * u2, t=t)
        _centro_texto(d, ex, chao + 50, "EVEREST", _f(44), p["fig"])
        _centro_texto(d, W * 0.72, chao + 50, "MONTE OLIMPO", _f(44), p["acento"])
        if cena.get("medida") and u > 0.6:
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "largura":
        _ceu_marte(d, chao, t)
        topo, _ = _olimpo_perfil(d, W / 2, chao, W * 1.1, H * 0.2, t=t)
        ab = _suave(u / 0.6)
        y = chao + 90
        meia = W * 0.47 * ab
        d.line((W / 2 - meia, y, W / 2 + meia, y), fill=p["acento"], width=12)
        for s_ in (-1, 1):
            d.line((W / 2 + s_ * meia, y - 34, W / 2 + s_ * meia, y + 34), fill=p["acento"], width=12)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo == "paredao":
        img.paste(_gradiente([(120, 80, 60), (200, 150, 110), (230, 184, 140)], 0, int(chao)), (0, 0))
        topo_p = H * 0.08 + H * 0.02 * math.sin(t * 0.3)
        for k in range(9):                                           # o paredão em camadas, enchendo a tela
            y0 = topo_p + (chao - topo_p) * k / 9
            y1 = topo_p + (chao - topo_p) * (k + 1) / 9
            cor = (150 - k * 5 + (k % 2) * 12, 82 - k * 3, 56 - k * 2)
            d.polygon([(W * 0.18 - k * 6, y0), (W, y0), (W, y1), (W * 0.18 - (k + 1) * 6, y1)], fill=cor)
            d.line((W * 0.18 - k * 6, y0, W, y0 + 6), fill=(90, 48, 34), width=4)
        d.polygon([(W * 0.18, topo_p), (W * 0.26, topo_p), (W * 0.2, chao), (W * 0.12, chao)], fill=(196, 120, 84))
        _ceu_marte_chao = _gradiente([(176, 96, 60), (120, 60, 38), (54, 28, 20)], 0, int(H - chao))
        img.paste(_ceu_marte_chao, (0, int(chao)))
        _pessoa(d, W * 0.12, chao + 30, 170, p["fig"], t, "tremendo", fundo=p["fundo"])
        ab = _suave(u / 0.6)
        x = W * 0.04
        d.line((x, chao, x, chao - (chao - topo_p) * ab), fill=p["acento"], width=10)
        d.line((x - 24, chao, x + 24, chao), fill=p["acento"], width=10)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.3, str(cena["medida"]).upper(), p)
    elif modo == "rampa":
        img.paste(_gradiente([(70, 46, 40), (168, 112, 80), (226, 176, 132)], 0, int(H * 0.5)), (0, 0))
        _brilho_sol(d, W * 0.8, H * 0.14, 34, cor=(255, 236, 210), aneis=8)
        inc = 0.05                                                   # a encosta: sobe só um pouco
        y_e, y_d = H * 0.5 + W * inc * 0.5, H * 0.5 - W * inc * 0.5
        d.polygon([(0, y_e), (W, y_d), (W, H), (0, H)], fill=(150, 84, 56))
        for k in range(40):
            rnd = random.Random(k + 6300)
            x, f = (rnd.random() * W - t * 60 * (0.3 + rnd.random())) % W, rnd.random()
            y = y_e + (y_d - y_e) * x / W + 20 + f * (H - H * 0.5)
            r = 6 + f * 30
            _el(d, x, y, r * 1.2, r * 0.6, fill=(110, 58, 40))
        yy = y_e + (y_d - y_e) * 0.35
        _pessoa(d, W * 0.35, yy + 40, 420, p["fig"], t, "andando", fundo=p["fundo"])
    elif modo == "caldeira":
        img.paste(_gradiente([(150, 84, 56), (120, 64, 44), (150, 84, 56)]), (0, 0))
        for k in range(60):
            rnd = random.Random(k + 6400)
            _el(d, rnd.random() * W, rnd.random() * H, 10 + rnd.random() * 30, 8 + rnd.random() * 20, fill=(110, 58, 40, 120))
        cs = ((0.5, 0.45, 0.36), (0.38, 0.38, 0.2), (0.62, 0.36, 0.18), (0.55, 0.56, 0.16), (0.42, 0.52, 0.13), (0.5, 0.42, 0.1))
        vis = 1 + int(_suave(u / 0.7) * 5.99)
        for k, (fx, fy, fr) in enumerate(cs[:vis]):                 # as seis crateras afundando
            r = W * fr
            _el(d, W * fx, H * fy, r, r * 0.9, fill=(96 - k * 6, 50 - k * 3, 36 - k * 2), outline=(190, 120, 84), width=8)
            d.chord((W * fx - r, H * fy - r * 0.9, W * fx + r, H * fy + r * 0.9), 200, 340, fill=(60, 30, 22, 120))
        _pessoa(d, W * 0.5, H * 0.8, 160, p["fig"], t, "parado", fundo=p["fundo"])
        if cena.get("medida"):
            ab = _suave(u / 0.6)
            r = W * 0.36 * ab
            d.line((W * 0.5 - r, H * 0.45 + W * 0.36 * 0.9 + 50, W * 0.5 + r, H * 0.45 + W * 0.36 * 0.9 + 50), fill=p["acento"], width=10)
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "crosta":
        empilha = bool(cena.get("empilha"))
        sup = H * 0.42
        img.paste(_gradiente([(70, 46, 40), (168, 112, 80), (226, 176, 132)], 0, int(sup)), (0, 0))
        _brilho_sol(d, W * 0.8, H * 0.14, 34, cor=(255, 236, 210), aneis=8)
        img.paste(_gradiente([(150, 84, 56), (100, 54, 38)], 0, int(H * 0.16)), (0, int(sup)))   # crosta
        img.paste(_gradiente([(210, 90, 36), (150, 50, 30), (70, 20, 14)], 0, int(H - sup - H * 0.16)), (0, int(sup + H * 0.16)))   # manto (escurece para baixo)
        for k in range(6):                                           # o manto se mexendo
            x = (k * 220 + t * 40) % (W + 200) - 100
            _el(d, x, H * 0.64 + math.sin(t + k) * 30, 140, 40, fill=(255, 200, 90, 50))
        hx, hy = W / 2, H * 0.68                                     # o ponto quente e a pluma (acima da legenda)
        _el(d, hx, hy, 120, 60, fill=(255, 220, 130))
        d.polygon([(hx - 50, hy), (hx + 50, hy), (hx + 26, sup + H * 0.16), (hx - 26, sup + H * 0.16)], fill=(255, 210, 100))
        d.rectangle((hx - 18, sup, hx + 18, sup + H * 0.16), fill=(255, 150, 50))
        camadas = 1 + int(_suave(u) * 5) if empilha else 2
        for k in range(camadas):                                     # o vulcão crescendo no mesmo lugar
            a_ = 40 + k * 34
            l_ = 110 + k * 70
            cor = (170 - k * 8, 90 - k * 4, 60) if k < camadas - 1 or not empilha else (255, 140, 50)
            d.polygon([(hx - l_, sup), (hx - l_ * 0.25, sup - a_), (hx + l_ * 0.25, sup - a_), (hx + l_, sup)], fill=cor)
        if empilha:
            for k in range(4):
                f = (t * 0.8 + k / 4) % 1
                _el(d, hx + (k - 1.5) * 40 * f, sup - (40 + (camadas - 1) * 34) - 20 - f * 60, 14, 14, fill=(255, 200, 80, int(255 * (1 - f))))
        else:
            for s_ in (-1, 1):                                       # a crosta não anda: cadeado/X nas setas
                x0 = W / 2 + s_ * W * 0.3
                d.line((x0, sup + H * 0.08, x0 + s_ * 120, sup + H * 0.08), fill=(255, 255, 255, 160), width=12)
                d.line((x0 + s_ * 40 - 30, sup + H * 0.08 - 30, x0 + s_ * 40 + 30, sup + H * 0.08 + 30), fill=p["acento"], width=12)
                d.line((x0 + s_ * 40 - 30, sup + H * 0.08 + 30, x0 + s_ * 40 + 30, sup + H * 0.08 - 30), fill=p["acento"], width=12)
            _centro_texto(d, W / 2, sup + H * 0.04, "CROSTA PARADA", _f(56), p["fig"])
    elif modo == "volume":
        _ceu_marte(d, chao, t)
        _olimpo_perfil(d, W / 2, chao, W * 1.1, H * 0.16, t=t)
        vis = int(_suave(u / 0.8) * 100)
        d.rounded_rectangle((W * 0.1, H * 0.26, W * 0.9, H * 0.5), radius=24, fill=(30, 16, 14, 150))
        for k in range(vis):                                         # 100 vulcões do Havaí, um por um
            col, lin = k % 10, k // 10
            x = W * 0.15 + col * W * 0.078
            y = H * 0.28 + 40 + lin * H * 0.022
            d.polygon([(x - 26, y), (x - 6, y - 30), (x + 6, y - 30), (x + 26, y)], fill=(120, 110, 104))
            _el(d, x, y - 30, 6, 3, fill=(255, 120, 40))
        _centro_texto(d, W * 0.5, H * 0.54, f"{vis}", _f(80), p["acento"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.18, str(cena["medida"]).upper(), p)
    elif modo == "lava":
        _ceu_marte(d, chao, t)
        lava = 1.0 - _suave((u - 0.6) / 0.35)
        _olimpo_perfil(d, W / 2, chao, W * 1.2, H * 0.24, lava=lava, t=t)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.2, str(cena["medida"]).upper(), p)
    else:                                                            # você no pé do paredão, olhando para cima
        _ceu_marte(d, chao, t)
        _olimpo_perfil(d, W * 1.15, chao, W * 1.7, H * 0.58, t=t)
        for k in range(40):                                          # névoa de altitude: a montanha some no céu
            y = H * k * 0.007
            d.rectangle((0, y, W, y + H * 0.007 + 1), fill=(226, 176, 132, int(150 * (1 - k / 40) ** 1.5)))
        _pessoa(d, W * 0.22, H * 0.72, 380, p["fig"], t, "tremendo" if not cena.get("pergunta") else "apontando", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.22, H * 0.38, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"olimpo": _olimpo})


# ---------------------------------------------------------------- vento (a rajada recorde de 408 km/h)
def _ceu_tempestade(img, d, chao, t, escuro=0.0):
    """Céu de ciclone: degradê chumbo, nuvens baixas correndo para o lado e clarão de raio de vez em quando."""
    c0 = tuple(int(v * (1 - 0.4 * escuro)) for v in (40, 52, 70))
    c1 = tuple(int(v * (1 - 0.4 * escuro)) for v in (92, 108, 124))
    img.paste(_gradiente([c0, c1, (128, 140, 150)], 0, int(chao)), (0, 0))
    for k in range(14):                                              # nuvens rasgadas correndo
        rnd = random.Random(k + 7000)
        x = (rnd.random() * (W + 600) + t * 520 * (0.6 + rnd.random())) % (W + 600) - 300
        y = chao * (0.05 + 0.7 * rnd.random())
        _el(d, x, y, 260 + 200 * rnd.random(), 46 + 30 * rnd.random(), fill=(30, 38, 52, 90))
        _el(d, x + 60, y - 18, 180, 30, fill=(170, 180, 190, 40))
    if (t * 0.9) % 3 < 0.08:                                         # clarão
        d.rectangle((0, 0, W, chao), fill=(230, 236, 255, 90))


def _chuva_lado(d, t, forca=1.0, n=90, y0=0.0, y1=1.0):
    """Chuva quase na horizontal (o vento empurra da esquerda para a direita)."""
    for k in range(n):
        rnd = random.Random(k + 7100)
        x = (rnd.random() * (W + 400) + t * 2600 * (0.7 + 0.5 * rnd.random()) * forca) % (W + 400) - 200
        y = H * (y0 + (y1 - y0) * rnd.random()) + (t * 300) % 40
        comp = 90 + 80 * rnd.random()
        d.line((x, y, x + comp * forca, y + comp * 0.18), fill=(210, 225, 240, 120), width=3)


def _mar_bravo(d, y, t, cor=(34, 70, 92)):
    """Faixa de mar com ondas e espuma."""
    d.rectangle((0, y, W, y + H * 0.08), fill=cor)
    for k in range(9):
        x = (k * 150 + t * 260) % (W + 200) - 100
        yy = y + 10 + (k % 3) * 22
        d.arc((x - 80, yy - 26, x + 80, yy + 26), 200, 340, fill=(220, 236, 240, 200), width=6)


def _palmeira_vento(d, x, chao, alt, t, verga=1.0):
    """Palmeira envergada pelo vento: tronco curvo para a direita e folhas esticadas como bandeiras."""
    pts = []
    for k in range(13):
        f = k / 12
        bal = math.sin(t * 9 + x) * 10 * verga
        pts.append((x + (alt * 0.38 * verga + bal) * f * f, chao - alt * f * (1 - 0.18 * verga * f)))
    for k in range(len(pts) - 1):
        d.line(pts[k] + pts[k + 1], fill=(96, 70, 48), width=int(alt * 0.07 * (1 - k / 16)))
        d.line((pts[k][0] - 4, pts[k][1], pts[k + 1][0] - 4, pts[k + 1][1]), fill=(130, 98, 70), width=4)
    tx, ty = pts[-1]
    for j in range(6):                                               # folhas todas para o lado do vento
        ang = -0.5 + j * 0.2 + math.sin(t * 14 + j) * 0.08
        comp = alt * (0.42 + 0.06 * (j % 2))
        ex_, ey_ = tx + math.cos(ang) * comp * (0.6 + 0.4 * verga), ty + math.sin(ang) * comp * 0.6 + comp * 0.15
        mx, my = (tx + ex_) / 2, (ty + ey_) / 2 - 18
        d.polygon([(tx, ty), (mx, my - 22), (ex_, ey_), (mx, my + 16)], fill=(34 + j * 6, 110 + j * 4, 60))
        d.line((tx, ty, mx, my, ex_, ey_), fill=(20, 70, 40), width=3)


def _anemometro(d, x, chao, alt, t, vel=1.0, cor=(226, 230, 236)):
    """Anemômetro de três conchas num mastro. "vel" controla o giro."""
    topo = chao - alt
    d.line((x, chao, x, topo), fill=(150, 156, 166), width=max(8, int(alt * 0.025)))
    d.line((x + 5, chao, x + 5, topo), fill=(200, 206, 214), width=3)
    for s_ in (-1, 1):                                               # estais
        d.line((x, topo + alt * 0.3, x + s_ * alt * 0.3, chao), fill=(120, 126, 136, 160), width=3)
    r = alt * 0.16
    for k in range(3):
        a = t * 22 * vel + k * 2.094
        cx_, cy_ = x + math.cos(a) * r, topo + math.sin(a) * r * 0.32
        d.line((x, topo, cx_, cy_), fill=cor, width=6)
        cr = alt * 0.05
        lado = math.sin(a)
        _el(d, cx_, cy_, cr, cr * 0.8, fill=(250, 250, 252) if lado > 0 else (150, 156, 170))
    _el(d, x, topo, alt * 0.03, alt * 0.03, fill=(255, 196, 36))
    if vel > 0.6:                                                    # borrão do giro
        _el(d, x, topo, r * 1.1, r * 0.36, outline=(255, 255, 255, 70), width=10)


def _mostrador(d, cx, cy, r, frac, p, txt=None):
    """Mostrador de velocidade de 0 a 1 ("frac"), com zona vermelha no fim."""
    _el(d, cx, cy, r + 14, r + 14, fill=(12, 20, 40, 230))
    d.arc((cx - r, cy - r, cx + r, cy + r), 150, 330, fill=(90, 110, 150), width=26)
    d.arc((cx - r, cy - r, cx + r, cy + r), 290, 330, fill=(230, 50, 50), width=26)
    for k in range(11):
        a = math.radians(150 + 180 * k / 10)
        d.line((cx + math.cos(a) * (r - 40), cy + math.sin(a) * (r - 40), cx + math.cos(a) * (r - 16), cy + math.sin(a) * (r - 16)), fill=(240, 240, 250), width=6)
    a = math.radians(150 + 180 * min(1.0, frac) + (math.sin(frac * 60) * 2 if frac > 0.95 else 0))
    d.line((cx, cy, cx + math.cos(a) * (r - 30), cy + math.sin(a) * (r - 30)), fill=p["acento"], width=14)
    _el(d, cx, cy, 22, 22, fill=p["acento"])
    if txt:
        _centro_texto(d, cx, cy + r * 0.5, txt, _f(int(r * 0.32), True), p["fig"])


def _ciclone_cima(d, cx, cy, r, t, brilho=1.0):
    """Ciclone visto do satélite: braços em espiral girando e o olho no meio."""
    for braco in range(4):
        for k in range(46):
            f = k / 46
            a = -t * 0.9 + braco * 1.5708 + f * 5.2
            rr = r * (0.12 + 0.9 * f)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.92
            s = r * (0.2 - 0.12 * f)
            _el(d, x, y, s, s * 0.7, fill=(235, 240, 248, int(70 * brilho * (1 - 0.6 * f))))
    _el(d, cx, cy, r * 0.36, r * 0.34, fill=(240, 244, 250, int(150 * brilho)))
    _el(d, cx, cy, r * 0.09, r * 0.085, fill=(20, 50, 80))


def _australia(d, ox, oy, s, cor=(196, 150, 96)):
    """Contorno simples da Austrália (só a forma reconhecível), com "s" = largura em pixels."""
    pts = [(0.02, 0.38), (0.1, 0.27), (0.2, 0.22), (0.26, 0.12), (0.36, 0.1), (0.42, 0.04), (0.5, 0.08), (0.56, 0.05),
           (0.6, 0.12), (0.66, 0.2), (0.7, 0.0), (0.76, 0.08), (0.8, 0.22), (0.9, 0.32), (0.97, 0.46), (0.99, 0.6),
           (0.92, 0.76), (0.84, 0.86), (0.74, 0.88), (0.68, 0.8), (0.6, 0.72), (0.52, 0.7), (0.4, 0.74), (0.26, 0.8),
           (0.12, 0.84), (0.04, 0.78), (0.0, 0.6)]
    poli = [(ox + x * s, oy + y * s * 0.86) for x, y in pts]
    d.polygon([(x + 10, y + 12) for x, y in poli], fill=(10, 30, 50, 140))
    d.polygon(poli, fill=cor)
    d.line(poli + [poli[0]], fill=(240, 220, 170), width=5)
    return lambda fx, fy: (ox + fx * s, oy + fy * s * 0.86)


def _ilha_chao(d, chao, t):
    """Chão da ilha: terra avermelhada com capim deitado pelo vento."""
    img = d._image
    img.paste(_gradiente([(150, 96, 60), (100, 60, 40), (50, 30, 22)], 0, int(H - chao)), (0, int(chao)))
    for k in range(80):
        rnd = random.Random(k + 7200)
        x, f = rnd.random() * W, rnd.random()
        y = chao + 6 + f * (H - chao) * 0.6
        bal = math.sin(t * 12 + k) * 6
        d.line((x, y, x + 30 + bal, y - 12), fill=(150, 150, 70), width=4)


def _vento(img, cena, t, dur, n, p):
    """A rajada de vento mais forte já medida (Ilha Barrow, Austrália, 1996). Sem modo: você na ilha no meio do
    ciclone, palmeiras deitadas e chuva de lado ("pergunta"). Modos: "mapa" (a Austrália e a ilha piscando; "ciclone":
    a espiral chegando), "ciclone" (vista de satélite girando sobre a costa), "anemometro" (o mastro com as conchas
    girando e o mostrador subindo; "medida"), "escala" (barras sobre o céu de tempestade; "itens": [[nome, valor]]),
    "redemoinho" (o ciclone visto de cima com um redemoinho menor rodando na parede do olho), "checagem" (o aparelho
    com o visto verde), "estrago" (casa perdendo o telhado), "sonda" (avião soltando a sonda dentro do furacão),
    "recorde" (o mastro com a medalha). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.66
    if modo == "mapa":
        img.paste(_gradiente([(10, 40, 80), (20, 70, 120), (10, 40, 80)]), (0, 0))
        for k in range(30):
            y = (k * 70 + t * 20) % H
            d.line((0, y, W, y + 20), fill=(255, 255, 255, 10), width=2)
        pos = _australia(d, W * 0.1, H * 0.32, W * 0.86)
        ix, iy = pos(0.13, 0.27)                                     # Ilha Barrow, na costa noroeste
        if cena.get("ciclone"):
            cx_ = ix - 260 + 260 * _suave(u / 0.8)
            _ciclone_cima(d, cx_, iy - 60 + 60 * _suave(u / 0.8), 200, t)
        pul = 1 + 0.25 * math.sin(t * 6)
        _el(d, ix, iy, 46 * pul, 46 * pul, outline=p["acento"], width=10)
        _el(d, ix, iy, 14, 14, fill=(230, 50, 50))
        d.line((ix, iy - 50, ix + 40, iy - 170), fill=p["acento"], width=6)
        _centro_texto(d, min(W * 0.8, ix + 200), iy - 210, "ILHA BARROW", _f(56), p["acento"])
        _centro_texto(d, W * 0.55, H * 0.52, "AUSTRÁLIA", _f(70), (90, 60, 36))
    elif modo == "ciclone":
        img.paste(_gradiente([(6, 30, 60), (12, 50, 90)]), (0, 0))
        d.polygon([(W * 0.62, 0), (W, 0), (W, H), (W * 0.7, H), (W * 0.66, H * 0.6), (W * 0.74, H * 0.3)], fill=(150, 120, 80))
        _ciclone_cima(d, W * 0.42, H * 0.36, W * 0.46, t)
    elif modo == "anemometro":
        _ceu_tempestade(img, d, chao, t)
        _mar_bravo(d, chao - H * 0.05, t)
        _ilha_chao(d, chao, t)
        _chuva_lado(d, t, 1.0, 60)
        vel = 0.3 + 0.7 * _suave(u / 0.7)
        _anemometro(d, W * 0.28, chao + 40, H * 0.5, t, vel)
        _mostrador(d, W * 0.7, H * 0.36, 210, _suave(u / 0.7), p, cena.get("medida"))
    elif modo == "escala":
        _ceu_tempestade(img, d, H, t, escuro=0.6)
        _chuva_lado(d, t, 1.0, 50)
        itens = cena.get("itens") or []
        maior = max([float(v) for _, v in itens] or [1])
        y = H * 0.2
        for k, (nome, v) in enumerate(itens):
            cresce = _suave((t - k * 0.15) / max(0.2, min(0.8, dur * 0.45)))   # termina rápido mesmo em cena curta
            w_ = W * 0.76 * float(v) / maior * cresce
            cor = p["acento"] if k == len(itens) - 1 else (150, 170, 210)
            d.rounded_rectangle((W * 0.1, y - 10, W * 0.9, y + 230), radius=30, fill=(8, 18, 46, 170))
            d.text((W * 0.12, y), str(nome).upper(), font=_f(44), fill=p["fig"])
            d.rounded_rectangle((W * 0.12, y + 66, W * 0.12 + max(20, w_), y + 140), radius=20, fill=cor)
            num = f"{float(v) * cresce:,.0f}".replace(",", ".") + " KM/H"
            d.text((W * 0.12, y + 152), num, font=_f(52, True), fill=cor)
            y += 300
    elif modo == "redemoinho":
        img.paste(_gradiente([(6, 30, 60), (12, 50, 90)]), (0, 0))
        cx_, cy_ = W * 0.5, H * 0.38
        _ciclone_cima(d, cx_, cy_, W * 0.48, t, brilho=0.8)
        a = t * 2.2
        rx, ry = cx_ + math.cos(a) * W * 0.17, cy_ + math.sin(a) * W * 0.16
        for k in range(18):                                          # o redemoinho menor
            f = k / 18
            aa = -t * 8 + f * 9
            rr = 90 * (1 - f) + 8
            _el(d, rx + math.cos(aa) * rr, ry + math.sin(aa) * rr, 18, 14, fill=(255, 220, 120, 170))
        pul = 1 + 0.12 * math.sin(t * 6)
        _el(d, rx, ry, 120 * pul, 120 * pul, outline=p["acento"], width=10)
    elif modo == "checagem":
        _ceu_tempestade(img, d, chao, t, escuro=0.3)
        _ilha_chao(d, chao, t)
        _anemometro(d, W * 0.5, chao + 40, H * 0.46, t, 0.4)
        _pessoa(d, W * 0.2, chao + 60, 340, p["fig"], t, "apontando", fundo=p["fundo"])
        if u > 0.45:
            k_ = _suave((u - 0.45) / 0.25)
            cx_, cy_ = W * 0.74, H * 0.3
            _el(d, cx_, cy_, 120 * k_, 120 * k_, fill=(40, 180, 90))
            d.line((cx_ - 60 * k_, cy_, cx_ - 14 * k_, cy_ + 46 * k_, cx_ + 64 * k_, cy_ - 50 * k_), fill=(255, 255, 255), width=24, joint="curve")
    elif modo == "estrago":
        _ceu_tempestade(img, d, chao, t, escuro=0.4)
        _ilha_chao(d, chao, t)
        for k, x in enumerate((W * 0.1, W * 0.86)):
            _palmeira_vento(d, x, chao + 20, 420, t + k)
        _casa(d, W * 0.48, chao + 30, 170, cor=(190, 160, 120), telhado=(110, 60, 50), luz=False)
        voa = _suave(u / 0.7)
        tx, ty = W * 0.48 + voa * W * 0.5, chao + 30 - 170 * 1.1 - voa * H * 0.25
        ang = voa * 1.2
        pts = [(-204, 0), (204, 0), (0, -136)]
        d.polygon([(tx + x * math.cos(ang) - y * math.sin(ang), ty + x * math.sin(ang) + y * math.cos(ang)) for x, y in pts], fill=(110, 60, 50))
        for k in range(12):                                          # destroços voando
            rnd = random.Random(k + 7300)
            x = (rnd.random() * W + t * 1400 * (0.5 + rnd.random())) % (W + 200) - 100
            y = H * (0.15 + 0.45 * rnd.random())
            a2 = t * 8 + k
            d.polygon([(x + 20 * math.cos(a2), y + 20 * math.sin(a2)), (x - 20 * math.cos(a2), y - 20 * math.sin(a2)), (x + 8, y + 10)], fill=(120, 90, 60))
        _chuva_lado(d, t, 1.2, 70)
    elif modo == "sonda":
        _ceu_tempestade(img, d, H, t, escuro=0.5)
        for k in range(9):                                           # topo das nuvens do furacão
            y = H * (0.42 + k * 0.07)
            for j in range(8):
                x = (j * 180 + t * (40 + k * 30)) % (W + 300) - 150
                _el(d, x, y, 170, 70, fill=(80 + k * 8, 92 + k * 8, 108 + k * 8, 210))
        ax = W * 0.3 + W * 0.2 * u                                   # avião
        ay = H * 0.25
        d.polygon([(ax - 170, ay), (ax + 170, ay - 10), (ax + 200, ay + 6), (ax - 160, ay + 26)], fill=(220, 224, 232))
        d.polygon([(ax - 20, ay + 4), (ax + 60, ay + 4), (ax - 60, ay + 90)], fill=(190, 196, 206))
        d.polygon([(ax - 150, ay + 6), (ax - 120, ay + 6), (ax - 170, ay - 60)], fill=(190, 196, 206))
        sy = ay + 40 + _suave(u / 0.9) * H * 0.34                    # a sonda caindo de paraquedas
        sx = ax - 40 - u * 60
        d.chord((sx - 50, sy - 110, sx + 50, sy - 30), 180, 360, fill=(255, 150, 40))
        d.line((sx - 48, sy - 70, sx, sy), fill=(240, 240, 240), width=3)
        d.line((sx + 48, sy - 70, sx, sy), fill=(240, 240, 240), width=3)
        d.rounded_rectangle((sx - 10, sy, sx + 10, sy + 50), radius=6, fill=(240, 240, 248))
        _chuva_lado(d, t, 0.8, 40, 0.3, 0.7)
    elif modo == "recorde":
        _ceu_tempestade(img, d, chao, t, escuro=0.2)
        _ilha_chao(d, chao, t)
        _anemometro(d, W * 0.36, chao + 40, H * 0.5, t, 1.0)
        k_ = _suave(u / 0.5)
        mx, my = W * 0.72, H * 0.3
        d.polygon([(mx - 70, my - 200), (mx - 10, my - 200), (mx + 20, my - 60), (mx - 40, my - 60)], fill=(40, 110, 220))
        d.polygon([(mx + 70, my - 200), (mx + 10, my - 200), (mx - 20, my - 60), (mx + 40, my - 60)], fill=(220, 50, 60))
        r = 110 * k_
        _el(d, mx, my + 40, r + 12, r + 12, fill=(200, 140, 20))
        _el(d, mx, my + 40, r, r, fill=(255, 200, 50))
        if k_ > 0.6:
            _centro_texto(d, mx, my + 40, "Nº1", _f(80), (120, 70, 10))
    else:                                                            # você na ilha, no meio do ciclone
        _ceu_tempestade(img, d, chao, t)
        _mar_bravo(d, chao - H * 0.05, t)
        _ilha_chao(d, chao, t)
        _palmeira_vento(d, W * 0.04, chao + 30, 720, t)
        _palmeira_vento(d, W * 0.68, chao + 10, 520, t + 1.3)
        _chuva_lado(d, t, 1.0, 90)
        bal = math.sin(t * 10) * 8
        _pessoa(d, W * 0.4 + bal, H * 0.73, 400, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.4, H * 0.36, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"vento": _vento})


# ---------------------------------------------------------------- baleia (a baleia-azul, o maior animal que já existiu)
def _mar_aberto(img, d, t, sup=0.0):
    """Mar aberto visto por dentro: azul claro perto da superfície e escuro no fundo, raios de sol, partículas
    boiando e a superfície brilhando em cima ("sup" = altura da superfície em fração da tela)."""
    y0 = int(H * sup)
    img.paste(_gradiente([(60, 150, 200), (20, 90, 150), (8, 40, 86), (4, 16, 44)], 0, H - y0), (0, y0))
    for k in range(7):                                               # raios de sol entrando na água
        x = W * (k * 0.16 - 0.05) + math.sin(t * 0.4 + k) * 40
        d.polygon([(x, y0), (x + 70, y0), (x + 300, H * 0.8), (x + 170, H * 0.8)], fill=(180, 230, 255, 20))
    for k in range(60):                                              # partículas
        rnd = random.Random(k + 8100)
        x = (rnd.random() * W + t * 12) % W
        y = (rnd.random() * H - t * 10 * rnd.random()) % H
        r = 2 + 3 * rnd.random()
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 240, 255, 70))
    if sup > 0:
        img.paste(_gradiente([(120, 170, 210), (190, 220, 240)], 0, y0), (0, 0))
        for k in range(14):
            x = (k * 90 + t * 40) % (W + 100) - 50
            d.arc((x - 50, y0 - 14, x + 50, y0 + 14), 0, 180, fill=(240, 250, 255, 200), width=5)


def _baleia_bicho(d, x, y, comp, t=0.0, olha=1, boca=0.0, cor=(76, 108, 140)):
    """Baleia-azul de lado: corpo longo e afilado, cabeça larga em U, pregas na garganta, nadadeira dorsal pequena
    lá atrás, nadadeira peitoral e a cauda batendo. "olha" 1 = cabeça para a direita. "boca" abre a garganta."""
    n = 40
    sup, inf = [], []
    for k in range(n + 1):
        s = k / n                                                    # 0 = cauda, 1 = cabeça
        px = x + olha * (s - 0.5) * comp
        onda = math.sin(t * 2.2 - s * 3.2) * comp * 0.018 * (1 - s) ** 2
        if s < 0.62:                                                  # afina até o pedúnculo da cauda
            esp = comp * 0.072 * (s / 0.62) ** 0.85
        else:                                                         # cabeça larga e arredondada na ponta
            esp = comp * 0.072 * (1 - 0.25 * ((s - 0.62) / 0.38) ** 2) * math.sqrt(max(0.0, 1 - ((s - 0.62) / 0.385) ** 8))
        esp = max(comp * 0.008, esp)
        gar = boca * comp * 0.06 * max(0.0, (s - 0.55) / 0.45) if s > 0.55 else 0.0
        sup.append((px, y + onda - esp * 0.9))
        inf.append((px, y + onda + esp * 0.8 + gar))
    clara = tuple(min(255, int(v * 1.35)) for v in cor)
    escura = tuple(int(v * 0.62) for v in cor)
    _el(d, x, y + comp * 0.16, comp * 0.42, comp * 0.03, fill=(0, 10, 30, 50))   # sombra difusa
    cx0, cy0 = sup[0][0], (sup[0][1] + inf[0][1]) / 2               # cauda (duas pás)
    bat = math.sin(t * 2.2) * comp * 0.05
    for s_ in (-1, 1):
        d.polygon([(cx0, cy0), (cx0 - olha * comp * 0.05, cy0 + s_ * comp * 0.09 + bat), (cx0 - olha * comp * 0.1, cy0 + s_ * comp * 0.08 + bat),
                   (cx0 - olha * comp * 0.02, cy0 + s_ * comp * 0.01)], fill=cor)
    d.polygon(sup + inf[::-1], fill=cor)
    i0 = int(n * 0.45)                                                # barriga clara, sumindo nas pontas
    meio = [(p_[0], p_[1] - (p_[1] - s_[1]) * 0.33 * math.sin(math.pi * (j / max(1, n - i0)))) for j, (p_, s_) in enumerate(zip(inf[i0:], sup[i0:]))]
    d.polygon(inf[i0:][::-1] + meio, fill=clara)
    for k in range(6):                                               # pregas da garganta
        f = 0.15 + k * 0.12
        pts = [(p_[0], p_[1] - (p_[1] - s_[1]) * f * 0.3) for p_, s_ in zip(inf[int(n * 0.6):n - 1], sup[int(n * 0.6):n - 1])]
        d.line(pts, fill=tuple(int(v * 0.8) for v in clara), width=3)
    d.line(sup, fill=tuple(min(255, int(v * 1.2)) for v in cor), width=4)   # brilho do dorso
    for k in range(26):                                              # manchas (o "mosqueado" da baleia-azul)
        rnd = random.Random(k + 8200)
        s = 0.15 + 0.75 * rnd.random()
        i = int(s * n)
        mx = sup[i][0]
        my = sup[i][1] + (inf[i][1] - sup[i][1]) * (0.15 + 0.35 * rnd.random())
        _el(d, mx, my, comp * 0.012, comp * 0.006, fill=(150, 180, 205, 90))
    i = int(n * 0.24)                                                # dorsal pequena
    d.polygon([sup[i], (sup[i][0] - olha * comp * 0.03, sup[i][1] - comp * 0.025), (sup[i][0] - olha * comp * 0.045, sup[i][1])], fill=escura)
    i = int(n * 0.7)                                                 # peitoral
    fx, fy = inf[i][0], (sup[i][1] + inf[i][1]) / 2 + comp * 0.02
    bal = math.sin(t * 1.6) * comp * 0.02
    d.polygon([(fx, fy), (fx - olha * comp * 0.12, fy + comp * 0.06 + bal), (fx - olha * comp * 0.1, fy + comp * 0.075 + bal), (fx - olha * comp * 0.03, fy + comp * 0.02)], fill=escura)
    i = int(n * 0.88)                                                # olho
    ox, oy = sup[i][0], sup[i][1] + (inf[i][1] - sup[i][1]) * 0.55
    _el(d, ox, oy, comp * 0.008, comp * 0.006, fill=(16, 22, 34))
    _el(d, ox + olha * comp * 0.003, oy - comp * 0.002, comp * 0.003, comp * 0.002, fill=(255, 255, 255))
    i = int(n * 0.97)                                                # boca (linha)
    d.line((sup[int(n * 0.98)][0], (sup[-1][1] + inf[-1][1]) / 2, sup[int(n * 0.8)][0], (sup[int(n * 0.8)][1] + inf[int(n * 0.8)][1]) / 2 + comp * 0.01), fill=escura, width=4)
    return sup, inf


def _elefante(d, x, chao, s, cor=(150, 150, 160)):
    """Elefante de lado, simples (s = altura)."""
    esc = tuple(int(v * 0.75) for v in cor)
    for k, dx in enumerate((-0.42, -0.2, 0.2, 0.4)):
        d.rounded_rectangle((x + dx * s - s * 0.09, chao - s * 0.5, x + dx * s + s * 0.09, chao), radius=int(s * 0.04), fill=esc if k % 2 else cor)
    _el(d, x, chao - s * 0.62, s * 0.58, s * 0.32, fill=cor)
    _el(d, x + s * 0.55, chao - s * 0.75, s * 0.22, s * 0.22, fill=cor)
    d.line((x + s * 0.7, chao - s * 0.72, x + s * 0.8, chao - s * 0.45, x + s * 0.78, chao - s * 0.2), fill=cor, width=int(s * 0.1), joint="curve")
    _el(d, x + s * 0.45, chao - s * 0.72, s * 0.14, s * 0.2, fill=esc)
    _el(d, x + s * 0.62, chao - s * 0.82, s * 0.025, s * 0.025, fill=(20, 20, 26))


def _trex(d, x, chao, s, cor=(110, 140, 90)):
    """Tiranossauro de lado, olhando para a direita (s = altura do quadril até o chão x 2)."""
    esc = tuple(int(v * 0.78) for v in cor)
    hy = chao - s * 0.62                                             # altura do quadril
    d.polygon([(x - s * 1.15, hy - s * 0.02), (x - s * 0.3, hy - s * 0.16), (x - s * 0.3, hy + s * 0.1)], fill=cor)   # cauda
    _el(d, x, hy - s * 0.06, s * 0.38, s * 0.2, fill=cor)            # corpo
    d.polygon([(x + s * 0.2, hy - s * 0.22), (x + s * 0.42, hy - s * 0.45), (x + s * 0.5, hy - s * 0.32), (x + s * 0.32, hy + s * 0.02)], fill=cor)   # pescoço
    d.rounded_rectangle((x + s * 0.34, hy - s * 0.58, x + s * 0.8, hy - s * 0.36), radius=int(s * 0.07), fill=cor)   # cabeça
    d.polygon([(x + s * 0.4, hy - s * 0.38), (x + s * 0.76, hy - s * 0.36), (x + s * 0.7, hy - s * 0.27), (x + s * 0.42, hy - s * 0.3)], fill=esc)   # mandíbula
    for k in range(5):
        tx = x + s * (0.48 + k * 0.06)
        d.polygon([(tx, hy - s * 0.37), (tx + s * 0.025, hy - s * 0.37), (tx + s * 0.012, hy - s * 0.33)], fill=(250, 250, 240))
    _el(d, x + s * 0.6, hy - s * 0.5, s * 0.025, s * 0.025, fill=(20, 20, 20))
    d.line((x + s * 0.28, hy - s * 0.05, x + s * 0.38, hy + s * 0.02, x + s * 0.4, hy - s * 0.02), fill=esc, width=max(4, int(s * 0.03)))   # bracinho
    for dx, c in ((-0.12, esc), (0.04, cor)):                        # pernas fortes
        d.polygon([(x + dx * s - s * 0.1, hy), (x + dx * s + s * 0.12, hy), (x + dx * s + s * 0.06, chao - s * 0.04), (x + dx * s - s * 0.03, chao - s * 0.04)], fill=c)
        d.rounded_rectangle((x + dx * s - s * 0.05, chao - s * 0.06, x + dx * s + s * 0.14, chao), radius=int(s * 0.02), fill=c)


def _coracao_forma(d, cx, cy, r, cor):
    """Coração (o símbolo) de raio aproximado r."""
    _el(d, cx - r * 0.5, cy - r * 0.25, r * 0.55, r * 0.55, fill=cor)
    _el(d, cx + r * 0.5, cy - r * 0.25, r * 0.55, r * 0.55, fill=cor)
    d.polygon([(cx - r * 1.03, cy - r * 0.1), (cx + r * 1.03, cy - r * 0.1), (cx, cy + r * 1.0)], fill=cor)


def _krill(d, x, y, s, t, k=0):
    """Krill: camarãozinho alaranjado e meio transparente."""
    a = math.sin(t * 6 + k) * 0.3
    d.ellipse((x - s, y - s * 0.3, x + s, y + s * 0.3), fill=(255, 140, 90, 200))
    d.line((x + s, y, x + s * 1.8, y - s * 0.6 + a * s), fill=(255, 170, 120, 180), width=2)
    _el(d, x + s * 0.7, y - s * 0.1, s * 0.12, s * 0.12, fill=(20, 20, 20))


def _baleia(img, cena, t, dur, n, p):
    """A baleia-azul. Sem modo: você mergulhando e a baleia gigante passando ("pergunta"). Modos: "dino" (a baleia e
    um tiranossauro em escala), "tamanho" (a baleia com a régua e um avião de passageiros em cima; "medida"),
    "elefantes" (elefantes aparecendo um a um até "ate"), "lingua" (balança: a língua x um elefante), "coracao" (o
    coração batendo devagar e um carro pequeno do lado), "batida" (o eletro com batidas espaçadas; "medida"), "krill"
    (a baleia engolindo a nuvem de krill; "medida"), "filhote" (a mãe e o filhote; "medida"), "cresce" (o filhote
    crescendo; "medida"), "canto" (as ondas do canto atravessando o mar até outra baleia; "medida"), "caca" (o mar
    esvaziando: as baleias somem uma a uma; "medida"), "hoje" (algumas baleias nadando; "medida"). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "dino":
        img.paste(_gradiente([(120, 180, 220), (230, 210, 170)], 0, int(H * 0.5)), (0, 0))
        img.paste(_gradiente([(40, 110, 160), (8, 40, 86)], 0, int(H * 0.5)), (0, int(H * 0.5)))
        d.polygon([(0, H * 0.5), (W * 0.34, H * 0.5), (W * 0.3, H * 0.56), (0, H * 0.58)], fill=(200, 170, 110))
        _trex(d, W * 0.16, H * 0.5, 260)
        _baleia_bicho(d, W * 0.52, H * 0.62, W * 1.0, t)
        k_ = _suave(u / 0.5)
        d.rounded_rectangle((W * 0.06, H * 0.27, W * 0.34, H * 0.31), radius=16, fill=(8, 18, 46, 180))
        _centro_texto(d, W * 0.2, H * 0.29, "T. REX", _f(48), p["fig"])
        if k_ > 0.3:
            _centro_texto(d, W * 0.6, H * 0.54, "BALEIA-AZUL", _f(56), p["acento"])
    elif modo == "tamanho":
        _mar_aberto(img, d, t, sup=0.2)
        ab = _suave(u / 0.6)
        comp = W * 0.92
        ax, ay = W / 2, H * 0.1                                      # avião de passageiros (silhueta) no céu
        d.rounded_rectangle((ax - comp / 2, ay - 22, ax + comp / 2, ay + 22), radius=22, fill=(235, 238, 244))
        d.polygon([(ax - 40, ay), (ax + 80, ay), (ax - 60, ay + 120)], fill=(200, 206, 216))
        d.polygon([(ax - comp / 2 + 10, ay), (ax - comp / 2 + 70, ay), (ax - comp / 2 + 20, ay - 90)], fill=(200, 206, 216))
        _baleia_bicho(d, W / 2, H * 0.44, comp, t)
        y = H * 0.56
        meia = comp / 2 * ab
        d.line((W / 2 - meia, y, W / 2 + meia, y), fill=p["acento"], width=12)
        for s_ in (-1, 1):
            d.line((W / 2 + s_ * meia, y - 30, W / 2 + s_ * meia, y + 30), fill=p["acento"], width=12)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.63, str(cena["medida"]).upper(), p)
    elif modo == "elefantes":
        img.paste(_gradiente([(120, 180, 220), (240, 214, 170)], 0, int(H * 0.72)), (0, 0))
        img.paste(_gradiente([(200, 170, 110), (150, 120, 80)], 0, int(H * 0.28)), (0, int(H * 0.72)))
        _brilho_sol(d, W * 0.8, H * 0.1, 50)
        ate = int(cena.get("ate", 33))
        vis = int(round(_suave(u / 0.55) * ate))
        for k in range(vis):
            col, lin = k % 6, k // 6
            ex_ = W * 0.08 + col * W * 0.16
            ey_ = H * 0.22 + lin * H * 0.085
            _elefante(d, ex_, ey_, 96, cor=(140 + (k % 3) * 8, 140 + (k % 3) * 8, 152))
        d.rounded_rectangle((W * 0.3, H * 0.65, W * 0.7, H * 0.735), radius=24, fill=(8, 18, 46, 200))
        _centro_texto(d, W / 2, H * 0.69, f"{vis}", _f(90, True), p["acento"])
    elif modo == "lingua":
        _mar_aberto(img, d, t)
        incl = 0.0 + 0.0 * u + math.sin(t * 3) * 0.06 * (1 - _suave(u / 0.6))
        (lx, ly), (rx, ry) = _balanca(d, W / 2, H * 0.36, W * 0.66, incl)
        _el(d, lx, ly - 40, 120, 60, fill=(230, 120, 140))           # a língua
        _el(d, lx - 20, ly - 60, 70, 26, fill=(250, 160, 175))
        _elefante(d, rx - 60, ly + 4, 150)
        _centro_texto(d, lx, ly + 110, "LÍNGUA", _f(48), p["fig"])
        _centro_texto(d, rx, ly + 110, "ELEFANTE", _f(48), p["fig"])
    elif modo == "coracao":
        _mar_aberto(img, d, t)
        bat = 1 + 0.1 * max(0.0, math.sin(t * 1.6)) ** 8
        for k in range(5, 0, -1):
            _el(d, W * 0.36, H * 0.36, 240 * bat + k * 20, 240 * bat + k * 20, fill=(255, 80, 100, 10))
        _coracao_forma(d, W * 0.36, H * 0.36, 230 * bat, (220, 50, 70))
        _coracao_forma(d, W * 0.33, H * 0.33, 120 * bat, (240, 90, 110))
        _carro(d, W * 0.78, H * 0.48, 260, (240, 200, 60))
        _centro_texto(d, W * 0.36, H * 0.58, "CORAÇÃO", _f(52), p["fig"])
        _centro_texto(d, W * 0.78, H * 0.58, "CARRO", _f(52), p["fig"])
    elif modo == "batida":
        _mar_aberto(img, d, t)
        d.rounded_rectangle((W * 0.06, H * 0.26, W * 0.94, H * 0.56), radius=30, fill=(6, 20, 30, 210))
        pts = []
        for k in range(200):                                         # eletro: uma batida a cada ~3 s
            x = W * 0.08 + k * W * 0.84 / 200
            fase = (k / 200 * 2.4 + t * 0.35) % 1
            y = H * 0.41
            if 0.48 < fase < 0.5:
                y -= 160
            elif 0.5 <= fase < 0.52:
                y += 80
            pts.append((x, y))
        d.line(pts, fill=(80, 255, 140), width=6)
        bat = 1 + 0.15 * max(0.0, math.sin(t * 2.1)) ** 10
        _coracao_forma(d, W * 0.5, H * 0.18, 70 * bat, (220, 50, 70))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    elif modo == "krill":
        _mar_aberto(img, d, t, sup=0.12)
        come = _suave(u / 0.85)
        comp = W * 1.3
        cabeca = W * (0.95 - 0.6 * come)                             # a boca avançando sobre a nuvem
        for k in range(170):                                         # a nuvem de krill
            rnd = random.Random(k + 8300)
            kx = W * (0.04 + 0.9 * rnd.random())
            ky = H * (0.3 + 0.28 * rnd.random())
            if kx > cabeca - 30:
                continue
            _krill(d, kx + math.sin(t * 2 + k) * 8, ky, 16, t, k)
        _baleia_bicho(d, cabeca + comp / 2, H * 0.44, comp, t, olha=-1, boca=0.3 + 0.7 * come)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.66, str(cena["medida"]).upper(), p)
    elif modo in ("filhote", "cresce"):
        _mar_aberto(img, d, t, sup=0.12)
        _baleia_bicho(d, W * 0.55, H * 0.33, W * 1.3, t)
        tam = W * 0.36 if modo == "filhote" else W * (0.3 + 0.18 * _suave(u / 0.8))
        _baleia_bicho(d, W * 0.5, H * 0.55, tam, t + 0.7, cor=(96, 130, 160))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo == "canto":
        _mar_aberto(img, d, t)
        _baleia_bicho(d, W * 0.22, H * 0.4, W * 0.5, t)
        _baleia_bicho(d, W * 0.88, H * 0.42, W * 0.12, t + 1, olha=-1)
        for k in range(6):                                           # ondas do canto
            f = (t * 0.35 + k / 6) % 1
            r = 60 + f * W * 0.75
            d.arc((W * 0.4 - r, H * 0.4 - r * 0.8, W * 0.4 + r, H * 0.4 + r * 0.8), -40, 40, fill=(255, 230, 120, int(220 * (1 - f))), width=8)
        ab = _suave(u / 0.6)
        y = H * 0.55
        d.line((W * 0.4, y, W * 0.4 + (W * 0.44) * ab, y), fill=p["acento"], width=10)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.63, str(cena["medida"]).upper(), p)
    elif modo in ("caca", "hoje"):
        _mar_aberto(img, d, t, sup=0.14)
        tot = 9
        vivas = tot - int(_suave(u / 0.8) * 7) if modo == "caca" else 3
        for k in range(tot):
            rnd = random.Random(k + 8400)
            bx = W * (0.15 + 0.7 * rnd.random())
            by = H * (0.22 + 0.42 * (k / tot))
            if k < vivas:
                _baleia_bicho(d, bx + math.sin(t * 0.3 + k) * 20, by, W * 0.34, t + k, olha=1 if k % 2 else -1)
            elif modo == "caca":
                _el(d, bx, by, W * 0.15, W * 0.025, outline=(255, 255, 255, 60), width=3)
        if modo == "caca":                                           # navio baleeiro antigo (silhueta) na superfície
            sx = W * 0.3 + W * 0.2 * u
            sy = H * 0.14
            d.polygon([(sx - 150, sy - 30), (sx + 170, sy - 30), (sx + 130, sy + 20), (sx - 120, sy + 20)], fill=(40, 34, 30))
            d.rectangle((sx - 20, sy - 170, sx, sy - 30), fill=(40, 34, 30))
            d.rectangle((sx + 50, sy - 110, sx + 80, sy - 30), fill=(40, 34, 30))
            for k in range(3):
                _el(d, sx + 65 + k * 20, sy - 140 - k * 40 - (t * 30) % 30, 26 + k * 8, 18 + k * 5, fill=(90, 90, 96, 140))
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    else:                                                            # você mergulhando ao lado da baleia
        _mar_aberto(img, d, t, sup=0.08)
        passa = _suave(u)
        _baleia_bicho(d, W * 0.9 - W * 0.6 * passa, H * 0.36, W * 1.9, t, olha=-1)
        bal = math.sin(t * 2) * 12
        _pessoa(d, W * 0.5, H * 0.73 + bal, 340, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        for k in range(5):                                           # bolhas da respiração
            f = (t * 0.5 + k / 5) % 1
            _el(d, W * 0.52 + math.sin(f * 9) * 10, H * 0.6 - f * H * 0.2, 8 + 4 * f, 8 + 4 * f, outline=(220, 240, 255, 200), width=3)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.56, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"baleia": _baleia})


# ---------------------------------------------------------------- chuva (a maior chuva em 24 h: Foc-Foc, ilha da Reunião, 1966)
def _fit_larg(d, txt, px, larg):
    """Fonte que cabe em "larg" pixels."""
    while px > 24 and d.textlength(txt, font=_f(px)) > larg:
        px -= 3
    return _f(px)


def _chuva_forte(d, t, forca=1.0, n=120, y0=0.0, y1=1.0, cor=(210, 228, 245)):
    """Chuva torrencial quase vertical, em camadas (gotas longas na frente, finas atrás)."""
    for k in range(int(n * forca)):
        rnd = random.Random(k + 9100)
        perto = rnd.random()
        vel = 2200 + 1600 * perto
        x = (rnd.random() * (W + 200) + t * 160) % (W + 200) - 100
        y = (rnd.random() * H + t * vel) % (H * (y1 - y0) + 200) + H * y0 - 100
        comp = 50 + 90 * perto
        d.line((x, y, x + comp * 0.12, y + comp), fill=cor + (int(70 + 90 * perto),), width=2 + int(2 * perto))


def _respingos(d, chao, t, n=26):
    """Respingos das gotas batendo no chão ou na água."""
    for k in range(n):
        rnd = random.Random(k + 9200)
        f = (t * 3 + rnd.random()) % 1
        x = rnd.random() * W
        y = chao + rnd.random() * 30
        r = 6 + 26 * f
        _el(d, x, y, r, r * 0.3, outline=(220, 236, 250, int(200 * (1 - f))), width=3)


def _morros_reuniao(img, d, chao, t, nevoa=1.0):
    """Ilha da Reunião vista de dentro: céu de chuva, paredões verdes íngremes com cachoeiras e nuvens presas no alto."""
    img.paste(_gradiente([(54, 66, 84), (96, 112, 126), (140, 152, 160)], 0, int(chao)), (0, 0))
    camadas = [((70, 98, 92), 0.18, 7), ((48, 84, 64), 0.30, 3), ((30, 66, 44), 0.44, 11)]
    for cor, alt, sd in camadas:
        rnd = random.Random(sd)
        pts = [(-20, chao)]
        for k in range(13):
            x = -20 + k * (W + 40) / 12
            pico = chao - H * alt * (0.55 + 0.45 * rnd.random())
            pts.append((x, pico))
        pts.append((W + 20, chao))
        d.polygon(pts, fill=cor)
        for k in range(1, len(pts) - 2, 3):                          # cachoeiras descendo os paredões
            x, y = pts[k]
            for j in range(3):
                yy = y + 30 + ((t * 420 + j * 60) % (chao - y - 30 if chao - y > 60 else 60))
                d.line((x + 6, y + 30, x + 6, chao), fill=(220, 236, 244, 60), width=7)
                d.line((x + 6, yy, x + 6, yy + 40), fill=(240, 248, 255, 140), width=7)
    for k in range(9):                                               # nuvens presas no topo dos morros
        rnd = random.Random(k + 9300)
        x = (rnd.random() * (W + 400) + t * 30) % (W + 400) - 200
        y = chao - H * (0.32 + 0.16 * rnd.random())
        _el(d, x, y, 300, 70, fill=(120, 132, 146, int(120 * nevoa)))
        _el(d, x + 80, y - 30, 200, 50, fill=(170, 180, 190, int(70 * nevoa)))


def _chao_lama(d, chao, t, agua=0.0):
    """Trilha de lama com poças; "agua" (0 a 1) sobe uma lâmina de água barrenta."""
    img = d._image
    img.paste(_gradiente([(92, 70, 50), (64, 46, 34), (34, 24, 18)], 0, int(H - chao)), (0, int(chao)))
    for k in range(12):
        rnd = random.Random(k + 9400)
        _el(d, rnd.random() * W, chao + 40 + rnd.random() * (H - chao) * 0.4, 90 + 60 * rnd.random(), 16, fill=(120, 140, 150, 120))
    if agua > 0:
        y = chao - agua * H * 0.12
        d.rectangle((0, y, W, H), fill=(120, 96, 64, 170))
        for k in range(8):
            x = (k * 160 + t * 80) % (W + 160) - 80
            d.arc((x - 70, y - 10, x + 70, y + 10), 200, 340, fill=(220, 210, 190, 160), width=4)


def _madagascar(d, ox, oy, s, cor=(120, 160, 90)):
    """Contorno simples de Madagascar (comprida, inclinada), s = altura em pixels."""
    pts = [(0.62, 0.0), (0.72, 0.08), (0.8, 0.25), (0.84, 0.42), (0.76, 0.62), (0.64, 0.82), (0.5, 1.0), (0.3, 0.97),
           (0.22, 0.82), (0.2, 0.62), (0.26, 0.46), (0.36, 0.3), (0.48, 0.14)]
    poli = [(ox + x * s * 0.42, oy + y * s) for x, y in pts]
    d.polygon([(x + 8, y + 10) for x, y in poli], fill=(6, 24, 50, 140))
    d.polygon(poli, fill=cor)
    d.line(poli + [poli[0]], fill=(220, 236, 200), width=4)


def _tanque(d, x, chao, larg, alt, frac, p, marcas=None, cor_agua=(70, 150, 230)):
    """Tanque de vidro (pluviômetro gigante) com água subindo até "frac" (0 a 1 da altura). marcas: [(frac, txt)]."""
    topo = chao - alt
    nivel = chao - alt * max(0.0, min(1.0, frac))
    d.rectangle((x - larg / 2, nivel, x + larg / 2, chao), fill=cor_agua + (150,))
    d.rectangle((x - larg / 2, nivel, x + larg / 2, nivel + 10), fill=(200, 230, 255, 200))
    d.rectangle((x - larg / 2, topo, x + larg / 2, chao), outline=(230, 240, 250, 220), width=6)
    d.line((x - larg / 2 + 16, topo + 20, x - larg / 2 + 16, chao - 20), fill=(255, 255, 255, 90), width=8)
    for k in range(11):                                              # régua na lateral
        y = chao - alt * k / 10
        d.line((x + larg / 2, y, x + larg / 2 + (34 if k % 5 == 0 else 18), y), fill=(255, 255, 255), width=4)
    for f, txt in (marcas or []):
        y = chao - alt * f
        d.line((x - larg / 2 - 20, y, x + larg / 2 + 40, y), fill=p["acento"], width=5)
        d.text((x + larg / 2 + 48, y - 30), txt, font=_f(46, True), fill=p["acento"])
    return nivel


def _chuva(img, cena, t, dur, n, p):
    """A maior chuva já medida em 24 h (Foc-Foc, ilha da Reunião, ciclone Denise, 1966). Sem modo: você na trilha
    dos paredões verdes debaixo do temporal, a água subindo ("pergunta"). Modos: "mapa" (Oceano Índico com Madagascar
    e a ilha piscando), "ciclone" (a espiral girando sobre a ilha vista de cima; "medida"), "tanque" (você dentro de um
    tanque de vidro e a água subindo até passar da cabeça; "ate" em metros, "altura" do tanque em metros; "medida"),
    "relogio" (o relógio de 12 horas girando e o tanque enchendo; "medida"), "montanha" (corte: o vento do mar sobe o
    morro, a nuvem se forma e despeja no alto), "compara" (dois tanques: "itens": [[nome, mm], [nome, mm]]), "erro" (a
    ficha antiga carimbada "ERRO"; "medida"), "recorde" (a medalha na chuva). "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.74
    if modo == "mapa":
        img.paste(_gradiente([(8, 40, 86), (16, 72, 130), (8, 40, 86)]), (0, 0))
        for k in range(30):
            y = (k * 70 + t * 20) % H
            d.line((0, y, W, y + 20), fill=(255, 255, 255, 10), width=2)
        d.polygon([(0, 0), (W * 0.36, 0), (W * 0.3, H * 0.12), (W * 0.12, H * 0.2), (0, H * 0.22)], fill=(150, 120, 80))   # costa da África
        _madagascar(d, W * 0.06, H * 0.26, H * 0.42)
        ix, iy = W * 0.66, H * 0.46                                  # a ilha da Reunião, a leste
        _el(d, ix, iy, 22, 18, fill=(60, 130, 70))
        pul = 1 + 0.25 * math.sin(t * 6)
        _el(d, ix, iy, 60 * pul, 60 * pul, outline=p["acento"], width=10)
        d.line((ix + 20, iy - 60, ix + 60, iy - 170), fill=p["acento"], width=6)
        _centro_texto(d, min(W * 0.74, ix + 60), iy - 230, "ILHA DA REUNIÃO", _f(56), p["acento"])
        _centro_texto(d, W * 0.62, H * 0.64, "OCEANO ÍNDICO", _f(58), (120, 170, 220))
    elif modo == "ciclone":
        img.paste(_gradiente([(6, 30, 60), (12, 50, 90)]), (0, 0))
        ix, iy = W * 0.5, H * 0.4
        _el(d, ix, iy, 40, 32, fill=(70, 130, 70))
        chega = _suave(u / 0.7)
        _ciclone_cima(d, ix - W * 0.45 * (1 - chega), iy + H * 0.08 * (1 - chega), W * 0.44, t)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    elif modo in ("tanque", "relogio"):
        _morros_reuniao(img, d, chao, t, 0.8)
        _chao_lama(d, chao, t)
        _chuva_forte(d, t, 1.0, 110)
        ate, alt_m = float(cena.get("ate", 1.825)), float(cena.get("altura", 2.0))
        enche = _suave(u / 0.75)
        if modo == "tanque":
            alt_px = H * 0.56
            px_m = alt_px / alt_m
            x = W * 0.42
            pessoa_alt = 1.75 * px_m * 0.97
            _pessoa(d, x, chao - 6, pessoa_alt, p["fig"], t, "tremendo" if enche > 0.5 else "parado", fundo=p["fundo"])
            _tanque(d, x, chao, W * 0.5, alt_px, enche * ate / alt_m, p)
            for k in range(4):                                       # bolhas: você embaixo d'água
                if enche > 0.8:
                    f = (t * 0.8 + k / 4) % 1
                    _el(d, x + 20 + math.sin(f * 8) * 8, chao - pessoa_alt * 0.9 - f * 120, 9, 9, outline=(230, 245, 255, 220), width=3)
        else:
            cx_, cy_, r = W * 0.68, H * 0.36, 190
            _el(d, cx_, cy_, r + 16, r + 16, fill=(240, 240, 236))
            _el(d, cx_, cy_, r + 16, r + 16, outline=(40, 50, 70), width=12)
            d.pieslice((cx_ - r, cy_ - r, cx_ + r, cy_ + r), -90, -90 + 360 * enche, fill=p["acento"] + (110,))
            for k in range(12):
                a = math.radians(k * 30 - 90)
                d.line((cx_ + math.cos(a) * (r - 28), cy_ + math.sin(a) * (r - 28), cx_ + math.cos(a) * r, cy_ + math.sin(a) * r), fill=(40, 50, 70), width=8)
            a = math.radians(-90 + 360 * enche)
            d.line((cx_, cy_, cx_ + math.cos(a) * (r - 40), cy_ + math.sin(a) * (r - 40)), fill=(40, 50, 70), width=14)
            _el(d, cx_, cy_, 16, 16, fill=(40, 50, 70))
            _tanque(d, W * 0.24, chao, W * 0.24, H * 0.5, enche * ate / alt_m, p)
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.16, str(cena["medida"]).upper(), p)
    elif modo == "montanha":
        img.paste(_gradiente([(90, 130, 170), (150, 180, 200)], 0, int(chao)), (0, 0))
        d.rectangle((0, chao - 40, W * 0.4, H), fill=(30, 80, 130))           # o mar à esquerda
        _mar_bravo(d, chao - 40, t, cor=(30, 80, 130))
        d.polygon([(W * 0.3, chao + 20), (W * 0.62, H * 0.32), (W * 0.78, H * 0.28), (W + 20, chao - 80), (W + 20, H), (W * 0.3, H)], fill=(40, 96, 60))
        d.polygon([(W * 0.62, H * 0.32), (W * 0.78, H * 0.28), (W * 0.74, H * 0.36)], fill=(70, 120, 80))
        for k in range(5):                                           # o ar úmido sendo empurrado morro acima
            f = (t * 0.45 + k / 5) % 1
            x0 = W * 0.02 + f * W * 0.6
            y0 = chao - 60 - max(0, f - 0.35) * H * 0.62
            d.line((x0 - 90, y0 + 30 * (f > 0.35), x0, y0), fill=(255, 255, 255, 220), width=12)
            d.polygon([(x0 + 26, y0 - 8), (x0 - 10, y0 - 30), (x0 - 4, y0 + 20)], fill=(255, 255, 255, 220))
        forma = _suave(u / 0.5)
        for k in range(6):                                           # a nuvem se forma presa no topo
            _el(d, W * (0.56 + k * 0.07), H * 0.2 + math.sin(t + k) * 10, 140 * forma, 70 * forma, fill=(70, 80, 96, 235))
        if forma > 0.6:
            for k in range(40):
                rnd = random.Random(k + 9500)
                x = W * (0.5 + 0.48 * rnd.random())
                y = H * 0.24 + (rnd.random() * 200 + t * 1600) % (H * 0.16)
                d.line((x, y, x + 4, y + 40), fill=(200, 220, 245, 200), width=3)
        _pessoa(d, W * 0.84, H * 0.5, 200, p["fig"], t, "tremendo", fundo=p["fundo"])
    elif modo == "compara":
        _morros_reuniao(img, d, chao, t, 0.6)
        _chao_lama(d, chao, t)
        _chuva_forte(d, t, 0.6, 80)
        itens = cena.get("itens") or [["", 1]]
        maior = max(float(v) for _, v in itens)
        for k, (nome, v) in enumerate(itens):
            x = W * (0.28 + 0.44 * k)
            enche = _suave((u - 0.08 * k) / 0.55)
            _tanque(d, x, chao, W * 0.26, H * 0.45, enche * float(v) / maior, p,
                    cor_agua=(70, 150, 230) if k == len(itens) - 1 else (120, 170, 210))
            d.rounded_rectangle((x - W * 0.2, H * 0.13, x + W * 0.2, H * 0.2), radius=20, fill=(8, 18, 46, 200))
            _centro_texto(d, x, H * 0.165, str(nome).upper(), _fit_larg(d, str(nome).upper(), 46, W * 0.36), p["fig"])
            num = f"{float(v) * enche:,.0f}".replace(",", ".") + " MM"
            _centro_texto(d, x, chao - H * 0.45 * enche * float(v) / maior - 50, num, _f(56, True), p["acento"] if k == len(itens) - 1 else p["fig"])
    elif modo == "erro":
        _morros_reuniao(img, d, chao, t, 0.9)
        _chao_lama(d, chao, t)
        _chuva_forte(d, t, 0.7, 80)
        cx_, cy_ = W / 2, H * 0.42
        ang = math.sin(t * 1.5) * 2
        d.rounded_rectangle((cx_ - 330, cy_ - 230, cx_ + 330, cy_ + 230), radius=16, fill=(236, 226, 196))
        d.rounded_rectangle((cx_ - 330, cy_ - 230, cx_ + 330, cy_ + 230), radius=16, outline=(150, 130, 100), width=6)
        for k in range(5):
            d.line((cx_ - 280, cy_ - 60 + k * 50, cx_ + 280, cy_ - 60 + k * 50), fill=(190, 176, 150), width=3)
        if cena.get("medida"):
            _centro_texto(d, cx_, cy_ - 140, str(cena["medida"]).upper(), _fit_larg(d, str(cena["medida"]).upper(), 84, 600), (60, 50, 40))
        if u > 0.6 and not cena.get("sem_carimbo"):
            k_ = _suave((u - 0.6) / 0.12)
            s = 1.6 - 0.6 * k_
            d.rounded_rectangle((cx_ - 230 * s, cy_ + 40 - 90 * s, cx_ + 230 * s, cy_ + 40 + 90 * s), radius=20, outline=(220, 30, 40, int(255 * k_)), width=14)
            _centro_texto(d, cx_, cy_ + 40, "ERRO", _f(int(130 * s)), (220, 30, 40, int(255 * k_)))
        _pessoa(d, W * 0.16, chao + 60, 300, p["fig"], t, "apontando", fundo=p["fundo"])
    elif modo == "recorde":
        _morros_reuniao(img, d, chao, t, 0.8)
        _chao_lama(d, chao, t, 0.4)
        _chuva_forte(d, t, 1.2, 130)
        k_ = _suave(u / 0.5)
        mx, my = W * 0.5, H * 0.36
        d.polygon([(mx - 70, my - 200), (mx - 10, my - 200), (mx + 20, my - 60), (mx - 40, my - 60)], fill=(40, 110, 220))
        d.polygon([(mx + 70, my - 200), (mx + 10, my - 200), (mx - 20, my - 60), (mx + 40, my - 60)], fill=(220, 50, 60))
        r = 120 * k_
        _el(d, mx, my + 50, r + 12, r + 12, fill=(200, 140, 20))
        _el(d, mx, my + 50, r, r, fill=(255, 200, 50))
        if k_ > 0.6:
            _centro_texto(d, mx, my + 50, "Nº1", _f(86), (120, 70, 10))
        _pessoa(d, W * 0.2, chao + 40, 320, p["fig"], t, "apontando", fundo=p["fundo"])
        if cena.get("medida"):
            _rotulo_caixa(d, H * 0.6, str(cena["medida"]).upper(), p)
    else:                                                            # você na trilha, debaixo do temporal
        _morros_reuniao(img, d, chao, t)
        sobe = _suave(u) if not cena.get("pergunta") else 0.5
        _chao_lama(d, chao, t, sobe)
        _chuva_forte(d, t, 1.3, 140)
        _respingos(d, chao - sobe * H * 0.12, t)
        if (t * 0.8) % 2.6 < 0.07:                                  # relâmpago
            d.rectangle((0, 0, W, H), fill=(230, 236, 255, 70))
        bal = math.sin(t * 9) * 5
        _pessoa(d, W * 0.48 + bal, H * 0.72, 420, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.3, "?", _f(int(160 * s)), p["acento"])
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"chuva": _chuva})


# ---------------------------------------------------------------- andorinha (a andorinha-do-ártico, a maior migração já medida)
def _andorinha_ave(d, x, y, s, t=0.0, olha=1, bate=True, pousada=False, rastreador=False):
    """Andorinha-do-ártico de lado: corpo branco com contorno, boné preto, bico vermelho, asas cinza compridas e
    cauda em tesoura. (x, y) = centro do corpo; s = envergadura."""
    o = olha
    lw = max(2, int(s * 0.012))
    cont = (50, 56, 72)
    fase = math.sin(t * 12) if bate else 0.25
    cauda = [(x - o * s * 0.14, y - s * 0.01), (x - o * s * 0.46, y - s * 0.03), (x - o * s * 0.3, y + s * 0.03),
             (x - o * s * 0.46, y + s * 0.1), (x - o * s * 0.14, y + s * 0.05)]
    d.polygon(cauda, fill=(226, 230, 238), outline=cont, width=lw)
    def asa(lado, tom):
        ponta_y = y - s * 0.03 - fase * s * 0.4 * (1 if lado else 0.75)
        recuo = s * (0.2 if lado else 0.14)
        pts = [(x + o * s * 0.08, y - s * 0.03), (x - o * s * 0.02, ponta_y - s * 0.04), (x - o * (recuo + s * 0.16), ponta_y + s * 0.02),
               (x - o * s * 0.12, y + s * 0.01)]
        d.polygon(pts, fill=tom, outline=cont, width=lw)
        d.line((pts[1], pts[2]), fill=(40, 44, 56), width=lw * 2)          # ponta escura das penas
    if pousada:
        d.polygon([(x + o * s * 0.1, y - s * 0.03), (x - o * s * 0.42, y + s * 0.01), (x - o * s * 0.05, y + s * 0.07)],
                  fill=(150, 160, 178), outline=cont, width=lw)
        for k in (-1, 1):
            d.line((x + k * s * 0.03, y + s * 0.07, x + k * s * 0.03, y + s * 0.14), fill=(220, 40, 40), width=max(3, int(s * 0.014)))
    else:
        asa(False, (120, 130, 150))
    _el(d, x, y + s * 0.02, s * 0.21, s * 0.07, fill=(246, 248, 252), outline=cont, width=lw)
    _el(d, x - o * s * 0.03, y + s * 0.055, s * 0.13, s * 0.025, fill=(196, 204, 220))
    if not pousada:
        asa(True, (168, 178, 196))
    hx = x + o * s * 0.2
    _el(d, hx, y - s * 0.01, s * 0.075, s * 0.065, fill=(246, 248, 252), outline=cont, width=lw)
    d.chord((hx - s * 0.08, y - s * 0.08, hx + s * 0.08, y + s * 0.035), 180, 360, fill=(20, 20, 26))   # boné preto
    _el(d, hx + o * s * 0.035, y - s * 0.025, s * 0.014, s * 0.014, fill=(250, 250, 255))
    d.polygon([(hx + o * s * 0.065, y - s * 0.02), (hx + o * s * 0.2, y + s * 0.005), (hx + o * s * 0.065, y + s * 0.025)], fill=(226, 40, 40), outline=(140, 20, 20))
    if rastreador:                                                   # o geolocalizador na pata
        px_ = x - o * s * 0.02
        d.rounded_rectangle((px_ - s * 0.03, y + s * 0.085, px_ + s * 0.03, y + s * 0.13), radius=max(2, int(s * 0.01)), fill=(40, 44, 56))
        _el(d, px_, y + s * 0.108, s * 0.01, s * 0.01, fill=(80, 230, 120))


_ROTA_IDA = [(0.33, 0.13), (0.22, 0.24), (0.26, 0.4), (0.44, 0.61), (0.62, 0.69), (0.86, 0.7), (0.88, 0.83), (0.62, 0.87), (0.33, 0.86)]
_ROTA_VOLTA = [(0.33, 0.86), (0.5, 0.7), (0.4, 0.55), (0.27, 0.38), (0.2, 0.24), (0.33, 0.13)]


def _mapa_rota(img, d, t, de, ate, p, ave=True):
    """Mapa do Atlântico Sul/Índico em pé (Europa em cima, África no meio, Antártida embaixo) e a rota da ave
    desenhada de "de" a "ate" (0 a 1 do caminho todo, ida e volta)."""
    y0, alt = H * 0.08, H * 0.62
    P = lambda fx, fy: (W * fx, y0 + alt * fy)
    img.paste(_gradiente([(8, 40, 86), (16, 72, 130), (8, 40, 86)]), (0, 0))
    for k in range(30):
        yy = (k * 70 + t * 20) % H
        d.line((0, yy, W, yy + 20), fill=(255, 255, 255, 10), width=2)
    terra_c = (150, 132, 92)
    d.polygon([P(*q) for q in [(0.28, 0.0), (1.0, 0.0), (1.0, 0.16), (0.7, 0.17), (0.52, 0.14), (0.4, 0.17), (0.36, 0.1)]], fill=terra_c)   # Europa
    d.polygon([P(*q) for q in [(0.31, 0.1), (0.35, 0.09), (0.36, 0.15), (0.32, 0.16)]], fill=(120, 160, 90))                                # Grã-Bretanha
    africa = [(0.36, 0.21), (0.6, 0.19), (0.72, 0.26), (0.82, 0.33), (0.76, 0.42), (0.68, 0.52), (0.6, 0.63), (0.52, 0.65), (0.47, 0.55),
              (0.44, 0.42), (0.34, 0.36), (0.3, 0.28)]
    d.polygon([(x + 10, y + 12) for x, y in (P(*q) for q in africa)], fill=(6, 24, 50, 140))
    d.polygon([P(*q) for q in africa], fill=terra_c)
    ant = [(0.0, 0.9), (0.18, 0.92), (0.28, 0.95), (0.4, 0.92), (0.55, 0.9), (0.75, 0.88), (0.9, 0.89), (1.0, 0.88), (1.0, 1.04), (0.0, 1.04)]
    d.polygon([P(*q) for q in ant], fill=(236, 242, 250))
    _centro_texto(d, *P(0.62, 0.38), "ÁFRICA", _f(44), (96, 80, 52))
    _centro_texto(d, *P(0.68, 0.97), "ANTÁRTIDA", _f(44), (70, 96, 140))
    rota = _ROTA_IDA + _ROTA_VOLTA[1:]
    seg = [math.dist(P(*rota[k]), P(*rota[k + 1])) for k in range(len(rota) - 1)]
    tot = sum(seg)
    def ponto(f):
        alvo, acc = f * tot, 0.0
        for k, s_ in enumerate(seg):
            if acc + s_ >= alvo:
                a, b = P(*rota[k]), P(*rota[k + 1])
                g = (alvo - acc) / max(1e-6, s_)
                return (a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g), (b[0] - a[0])
            acc += s_
        return P(*rota[-1]), 1
    pts = [ponto(de + (ate - de) * k / 120)[0] for k in range(121)]
    for k in range(0, 120, 2):                                       # linha tracejada da rota
        d.line(pts[k] + pts[k + 1], fill=p["acento"], width=9)
    _el(d, *P(0.33, 0.13), 16, 16, fill=(230, 50, 50))
    if ave:
        (ax, ay), dx = ponto(ate)
        _andorinha_ave(d, ax, ay - 10, 150, t, olha=1 if dx >= 0 else -1)


def _andorinha(img, cena, t, dur, n, p):
    """A andorinha-do-ártico (a maior migração já medida, 96 mil km num ano). Sem modo: você no penhasco da ilha e as
    andorinhas voando em volta ("pergunta"). Modos: "apresenta" (a ave de perto pousada na pedra e a balança; "medida"),
    "rastreador" (as aves pousadas com o aparelhinho na pata e o contador; "ate"), "mapa" (a rota da ida e da volta de
    "de" a "ate", 0 a 1), "compara" (barras "itens": [[nome, km]]), "anos" (o contador de anos subindo até "ate"),
    "lua" (a Terra e a Lua e a ave fazendo idas e voltas; "ate" = nº de viagens), "recorde" (a medalha). "medida" e
    "rotulo" em todos."""
    from .planetas import planeta
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.72
    if modo == "mapa":
        de, ate = float(cena.get("de", 0)), float(cena.get("ate", 1))
        _mapa_rota(img, d, t, 0.0, de + (ate - de) * _suave(u / 0.85), p)
    elif modo == "lua":
        img.paste(_gradiente([(4, 8, 24), (12, 20, 50)]), (0, 0))
        _estrelas(d, t)
        tr = planeta("terra", 230, t)
        img.paste(tr, (int(W * 0.24 - tr.width / 2), int(H * 0.56 - tr.height / 2)), tr)
        lu = planeta("lua", 90, t)
        img.paste(lu, (int(W * 0.8 - lu.width / 2), int(H * 0.2 - lu.height / 2)), lu)
        ate = float(cena.get("ate", 4))
        f = ate * _suave(u / 0.85)
        a, b = (W * 0.24 + 200, H * 0.56 - 160), (W * 0.8 - 70, H * 0.2 + 60)
        for k in range(int(math.ceil(f))):                           # os arcos das idas e voltas já feitas
            frac = min(1.0, f - k)
            curva = 90 + k * 45
            pts = []
            for j in range(int(40 * frac) + 1):
                g = j / 40
                ida = g < 0.5
                gg = g * 2 if ida else (g - 0.5) * 2
                pa, pb = (a, b) if ida else (b, a)
                x = pa[0] + (pb[0] - pa[0]) * gg
                y = pa[1] + (pb[1] - pa[1]) * gg + math.sin(gg * math.pi) * curva * (1 if ida else -1)
                pts.append((x, y))
            if len(pts) > 1:
                d.line(pts, fill=p["acento"] + (200,), width=6)
            if k == int(math.ceil(f)) - 1 and pts:
                _andorinha_ave(d, pts[-1][0], pts[-1][1], 120, t)
    else:
        # cenário: penhasco da ilha no mar do norte, céu claro de verão, ondas e as aves
        img.paste(_gradiente([(40, 90, 160), (86, 140, 200), (150, 186, 220)], 0, int(chao)), (0, 0))
        _brilho_sol(d, W * 0.84, H * 0.1, 50)
        for k in range(5):                                           # nuvens de verão
            rnd = random.Random(k + 9650)
            nx = (rnd.random() * (W + 400) + t * 25) % (W + 400) - 200
            _el(d, nx, H * (0.1 + 0.3 * rnd.random()), 170, 46, fill=(240, 244, 250, 110))
        d.rectangle((0, chao - H * 0.06, W, H), fill=(40, 90, 130))
        _mar_bravo(d, chao - H * 0.06, t, cor=(40, 90, 130))
        d.polygon([(0, H), (0, chao - 60), (W * 0.18, chao - 120), (W * 0.62, chao - 90), (W * 0.8, chao), (W * 0.76, H)], fill=(90, 84, 76))
        d.polygon([(0, chao - 60), (W * 0.18, chao - 120), (W * 0.62, chao - 90), (W * 0.64, chao - 60), (0, chao - 30)], fill=(96, 140, 70))
        for k in range(10):
            rnd = random.Random(k + 9600)
            d.line((rnd.random() * W * 0.6, chao - 70 - rnd.random() * 40, rnd.random() * W * 0.6, chao - 30), fill=(120, 112, 100, 90), width=3)
        if modo == "apresenta":
            _el(d, W * 0.46, chao - 96, W * 0.3, 34, fill=(110, 104, 96))          # a pedra onde ela pousa
            _andorinha_ave(d, W * 0.46, chao - 96 - W * 0.95 * 0.15, W * 0.95, t, pousada=True)
        elif modo == "rastreador":
            ate = int(cena.get("ate", 29))
            vis = int(ate * _suave(u / 0.8))
            for k in range(min(vis, 12)):
                rnd = random.Random(k + 9700)
                _andorinha_ave(d, W * (0.08 + 0.08 * k) + rnd.random() * 20, chao - 110 - (k % 3) * 30, 150, t + k, olha=1 if k % 2 else -1,
                               pousada=True, rastreador=True)
            _andorinha_ave(d, W * 0.5, H * 0.36, W * 0.7, t, pousada=True, rastreador=True, bate=False)
            d.rounded_rectangle((W * 0.34, H * 0.1, W * 0.66, H * 0.22), radius=30, fill=(8, 18, 46, 200))
            _centro_texto(d, W * 0.5, H * 0.16, f"{vis}", _f(130, True), p["acento"])
        elif modo == "compara":
            itens = cena.get("itens") or []
            maior = max([float(v) for _, v in itens] or [1])
            y = H * 0.2
            for k, (nome, v) in enumerate(itens):
                cresce = _suave((t - k * 0.15) / max(0.2, min(0.8, dur * 0.45)))
                w_ = W * 0.76 * float(v) / maior * cresce
                cor = p["acento"] if k == len(itens) - 1 else (150, 170, 210)
                d.rounded_rectangle((W * 0.08, y - 10, W * 0.92, y + 230), radius=30, fill=(8, 18, 46, 190))
                d.text((W * 0.12, y), str(nome).upper(), font=_f(44), fill=p["fig"])
                d.rounded_rectangle((W * 0.12, y + 66, W * 0.12 + max(20, w_), y + 140), radius=20, fill=cor)
                d.text((W * 0.12, y + 152), f"{float(v) * cresce:,.0f}".replace(",", ".") + " KM", font=_f(52, True), fill=cor)
                y += 300
        elif modo == "anos":
            ate = int(cena.get("ate", 34))
            v = int(ate * _suave(u / 0.8))
            for k in range(5):
                _andorinha_ave(d, (W * (0.1 + 0.2 * k) + t * 120) % (W + 200) - 100, H * (0.42 + 0.05 * (k % 2)), 130, t + k)
            d.rounded_rectangle((W * 0.22, H * 0.12, W * 0.78, H * 0.34), radius=30, fill=(8, 18, 46, 200))
            _centro_texto(d, W * 0.5, H * 0.2, str(v), _f(170, True), p["acento"])
            _centro_texto(d, W * 0.5, H * 0.3, "ANOS", _f(56), p["fig"])
        elif modo == "recorde":
            k_ = _suave(u / 0.5)
            mx, my = W * 0.62, H * 0.3
            d.polygon([(mx - 70, my - 200), (mx - 10, my - 200), (mx + 20, my - 60), (mx - 40, my - 60)], fill=(40, 110, 220))
            d.polygon([(mx + 70, my - 200), (mx + 10, my - 200), (mx - 20, my - 60), (mx + 40, my - 60)], fill=(220, 50, 60))
            r = 120 * k_
            _el(d, mx, my + 50, r + 12, r + 12, fill=(200, 140, 20))
            _el(d, mx, my + 50, r, r, fill=(255, 200, 50))
            if k_ > 0.6:
                _centro_texto(d, mx, my + 50, "Nº1", _f(86), (120, 70, 10))
            _andorinha_ave(d, W * 0.26, H * 0.4, 300, t)
        else:                                                        # você no penhasco, as andorinhas passando
            for k in range(6):
                rnd = random.Random(k + 9800)
                x = (rnd.random() * W + t * (180 + 120 * rnd.random())) % (W + 300) - 150
                _andorinha_ave(d, x, H * (0.14 + 0.3 * rnd.random()), 140 + 120 * rnd.random(), t + k)
            _andorinha_ave(d, W * 0.25 + math.sin(t * 2) * 30, H * 0.3, 380, t)
            _pessoa(d, W * 0.56, chao - 90, 380, p["fig"], t, "apontando", fundo=p["fundo"])
            if cena.get("pergunta"):
                s = 1 + 0.08 * math.sin(t * 4)
                _centro_texto(d, W * 0.56, H * 0.12 + 60, "?", _f(int(150 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"andorinha": _andorinha})


# ---------------------------------------------------------------- terremoto (o mais forte já medido: Chile, 1960)
def _casa_tremendo(d, x, chao, s, t, k, forte=1.0, cor=(214, 196, 168), telhado=(170, 70, 50)):
    """Casinha de cidade do sul do Chile, balançando; com "forte" alto ela inclina e solta pedaços."""
    sx = math.sin(t * 31 + k * 1.7) * 9 * forte
    inc = math.sin(t * 19 + k) * 0.05 * forte
    pts = lambda q: [(x + sx + (px - x) + (chao - py) * inc, py) for px, py in q]
    d.polygon(pts([(x - s, chao), (x + s, chao), (x + s, chao - s * 1.25), (x - s, chao - s * 1.25)]), fill=cor)
    d.polygon(pts([(x - s * 1.18, chao - s * 1.22), (x + s * 1.18, chao - s * 1.22), (x, chao - s * 2.0)]), fill=telhado)
    d.polygon(pts([(x + s * 0.2, chao - s * 1.22), (x + s * 1.18, chao - s * 1.22), (x, chao - s * 2.0)]), fill=_escurece(telhado, 0.8))
    d.polygon(pts([(x - s * 0.22, chao), (x + s * 0.22, chao), (x + s * 0.22, chao - s * 0.7), (x - s * 0.22, chao - s * 0.7)]), fill=(90, 60, 42))
    for wx in (-0.62, 0.62):
        d.polygon(pts([(x + s * (wx - 0.2), chao - s * 0.75), (x + s * (wx + 0.2), chao - s * 0.75), (x + s * (wx + 0.2), chao - s * 1.05),
                       (x + s * (wx - 0.2), chao - s * 1.05)]), fill=(255, 220, 130))
    if forte > 0.6:                                                   # rachadura na parede e reboco caindo
        d.line(pts([(x - s * 0.5, chao - s * 1.2), (x - s * 0.3, chao - s * 0.9), (x - s * 0.55, chao - s * 0.6)]), fill=(80, 60, 50), width=4)
        for j in range(3):
            fy = (t * 600 + j * 170 + k * 90) % (s * 1.3)
            _el(d, x - s * 0.4 + j * s * 0.35 + sx, chao - s * 1.25 + fy, 7, 6, fill=(190, 172, 146))


def _rachadura_chao(d, x0, y, larg, abre, seed=3):
    rnd = random.Random(seed)
    pts = [(x0, y)]
    for k in range(14):
        pts.append((x0 + larg * (k + 1) / 14, y + rnd.uniform(-1, 1) * 18))
    w = max(2, int(22 * abre))
    d.line(pts, fill=(30, 20, 18), width=w, joint="curve")
    if abre > 0.3:
        d.line([(px, py + w * 0.4) for px, py in pts], fill=(70, 50, 40), width=max(2, w // 3))


def _america_sul(d, P, cor=(150, 132, 92)):
    """Contorno simples da América do Sul (P converte fração -> pixel) com o Chile em destaque na costa oeste."""
    am = [(0.42, 0.0), (0.62, -0.02), (0.82, 0.06), (1.0, 0.14), (1.06, 0.26), (0.98, 0.4), (0.86, 0.5), (0.76, 0.6),
          (0.66, 0.7), (0.58, 0.8), (0.5, 0.92), (0.46, 1.0), (0.4, 1.0), (0.38, 0.88), (0.36, 0.74), (0.35, 0.6),
          (0.33, 0.46), (0.3, 0.34), (0.26, 0.24), (0.3, 0.12)]
    d.polygon([P(x + 0.012, y + 0.01) for x, y in am], fill=(6, 24, 50, 140))
    d.polygon([P(*q) for q in am], fill=cor)
    chile = [(0.33, 0.46), (0.36, 0.46), (0.39, 0.6), (0.41, 0.74), (0.43, 0.88), (0.47, 1.0), (0.4, 1.0), (0.38, 0.88),
             (0.36, 0.74), (0.35, 0.6)]
    d.polygon([P(*q) for q in chile], fill=(200, 120, 80))


def _terremoto(img, cena, t, dur, n, p):
    """O terremoto mais forte já medido (Chile, 22/05/1960, magnitude 9,5). Sem modo: você na rua de uma cidadezinha
    do sul do Chile com as casas balançando e o chão rachando ("pergunta"). Modos: "mapa" (a América do Sul com o ponto
    pulsando perto de Valdivia; "rompe": a falha vermelha se abrindo pela costa), "sismografo" (o papel correndo e a
    agulha riscando; "ate" 0 a 1 = tamanho do tremor, acima de 0,8 a agulha sai do papel), "relogio" (o relógio
    correndo na parede rachada), "onda" (a onda do tsunami subindo na costa até "ate" metros, com a régua),
    "pacifico" (o oceano Pacífico com os anéis da onda saindo do Chile; "ate" 0 a 1; Havaí e Japão acendem quando a
    onda chega), "vulcao" (o vulcão dos Andes acordando com a coluna de cinza), "recorde" (a medalha). "medida" e
    "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.72
    if modo == "mapa":
        img.paste(_gradiente([(8, 40, 86), (16, 72, 130), (8, 40, 86)]), (0, 0))
        for k in range(30):
            yy = (k * 70 + t * 20) % H
            d.line((0, yy, W, yy + 20), fill=(255, 255, 255, 10), width=2)
        P = lambda fx, fy: (W * (0.05 + 0.95 * fx), H * (0.06 + 0.6 * fy))
        _america_sul(d, P)
        _centro_texto(d, *P(0.7, 0.3), "AMÉRICA", _f(44), (96, 80, 52))
        _centro_texto(d, *P(0.7, 0.36), "DO SUL", _f(44), (96, 80, 52))
        _centro_texto(d, *P(0.17, 0.62), "CHILE", _f(46), (255, 214, 120))
        ex, ey = P(0.39, 0.74)
        if cena.get("rompe"):
            g = _suave(u / 0.8)
            a, b = P(0.375, 0.64), P(0.425, 0.92)
            d.line((a[0] - 14, a[1], a[0] - 14 + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g), fill=(255, 50, 40), width=16)
        for k in range(3):                                            # o ponto pulsando (epicentro)
            r = ((t * 120 + k * 60) % 180)
            _el(d, ex, ey, r, r, outline=(255, 70, 60, int(255 * (1 - r / 180))), width=6)
        _el(d, ex, ey, 18, 18, fill=(255, 60, 50))
    elif modo == "sismografo":
        img.paste(_gradiente([(40, 46, 60), (24, 28, 40)]), (0, 0))
        d.rounded_rectangle((W * 0.06, H * 0.2, W * 0.94, H * 0.6), radius=30, fill=(244, 238, 222))
        for k in range(12):
            gx = W * 0.06 + ((k * 90 - t * 260) % (W * 0.88))
            d.line((gx, H * 0.2, gx, H * 0.6), fill=(200, 190, 170), width=2)
        ate = float(cena.get("ate", 1.0))
        meio = H * 0.4
        pts = []
        for k in range(160):
            x = W * 0.08 + W * 0.66 * k / 159
            idade = (159 - k) / 159                                   # mais à esquerda = mais antigo
            amp_t = ate * _suave((u - idade * 0.6) / 0.5)
            amp = H * 0.22 * amp_t
            pts.append((x, meio + math.sin(k * 1.9 + t * 30) * amp * (0.5 + 0.5 * math.sin(k * 0.7))))
        d.line(pts, fill=(200, 30, 40), width=5)
        nx, ny = pts[-1]
        d.line((nx, ny, W * 0.9, H * 0.12), fill=(70, 70, 80), width=10)   # o braço da agulha
        _el(d, nx, ny, 12, 12, fill=(40, 40, 50))
        if ate > 0.8 and u > 0.5:
            _centro_texto(d, W * 0.5, H * 0.15, "SAIU DO PAPEL!", _f(64), (255, 90, 70))
    elif modo == "pacifico":
        img.paste(_gradiente([(10, 48, 100), (18, 80, 140), (10, 48, 100)]), (0, 0))
        P = lambda fx, fy: (W * fx, H * fy)
        _america_sul(d, lambda fx, fy: (W * (0.78 + 0.4 * fx), H * (0.34 + 0.34 * fy)))
        d.polygon([P(*q) for q in [(0.0, 0.08), (0.06, 0.06), (0.14, 0.1), (0.1, 0.16), (0.04, 0.2), (0.0, 0.2)]], fill=(150, 132, 92))   # Japão
        d.polygon([P(*q) for q in [(0.0, 0.62), (0.2, 0.6), (0.28, 0.66), (0.24, 0.74), (0.08, 0.74), (0.0, 0.72)]], fill=(150, 132, 92))  # Austrália
        hx, hy = P(0.42, 0.24)
        for k in range(4):
            _el(d, hx + k * 16, hy + k * 10, 9 - k, 7 - k, fill=(150, 132, 92))
        ox, oy = W * 0.92, H * 0.6
        ate = float(cena.get("ate", 1.0))
        de = float(cena.get("de", max(0.0, ate - 0.35)))
        f = de + (ate - de) * _suave(u / 0.85)
        R = f * H * 0.78
        for k in range(4):                                            # os anéis da onda saindo do Chile
            rr = R - k * 40
            if rr > 10:
                _el(d, ox, oy, rr, rr * 0.92, outline=(255, 214, 40, max(40, 230 - k * 60)), width=10 - k * 2)
        for (px, py, nome) in ((hx, hy, "HAVAÍ"), (W * 0.08, H * 0.13, "JAPÃO")):
            chegou = math.hypot((px - ox), (py - oy) / 0.92) < R
            _el(d, px, py, 26, 26, outline=(255, 70, 60) if chegou else (200, 210, 230), width=6)
            _centro_texto(d, px + (60 if nome == "JAPÃO" else 0), py + 56, nome, _f(42), (255, 214, 40) if chegou else (200, 210, 230))
        _centro_texto(d, W * 0.86, H * 0.53, "CHILE", _f(40), (255, 214, 120))
        _centro_texto(d, W * 0.5, H * 0.45, "OCEANO PACÍFICO", _f(44), (120, 170, 220))
    elif modo == "onda":
        img.paste(_gradiente([(120, 140, 160), (170, 180, 190)], 0, int(chao)), (0, 0))
        ate = float(cena.get("ate", 25))
        esc = H * 0.5 / max(ate, 1) * 0.92                            # px por metro: a onda cheia ocupa ~46% da tela
        d.rectangle((0, chao, W, H), fill=(120, 106, 84))
        for k in range(4):
            _casa_tremendo(d, W * (0.58 + 0.12 * k), chao, 3.2 * esc * 0.6, 0.0, k, forte=0.0)
        alt = ate * esc * _suave(u / 0.8)
        frente = W * (0.5 - 0.06 * _suave(u / 0.8))
        crista = []
        for k in range(60):
            x = k / 59 * frente
            crista.append((x, chao - alt * (0.75 + 0.25 * math.sin(k / 59 * math.pi * 0.5)) + math.sin(t * 5 + k) * 6))
        d.polygon([(0, chao + 40)] + crista + [(frente + 60, chao - alt * 0.5), (frente + 120, chao + 40)], fill=(30, 90, 130))
        d.line(crista, fill=(230, 245, 255), width=10)
        for k in range(18):                                           # espuma na frente da onda
            rnd = random.Random(k + 31)
            _el(d, frente + 40 + rnd.uniform(-40, 60), chao - alt * rnd.random(), 16, 12, fill=(235, 248, 255, 200))
        rx = W * 0.92                                                 # régua em metros
        d.line((rx, chao, rx, chao - ate * esc), fill=(255, 255, 255), width=6)
        for m in range(0, int(ate) + 1, 5):
            d.line((rx - 22, chao - m * esc, rx, chao - m * esc), fill=(255, 255, 255), width=4)
            d.text((rx - 100, chao - m * esc - 22), f"{m}", font=_f(36), fill=(255, 255, 255))
        _pessoa(d, W * 0.8, chao, 1.7 * esc, p["fig"], t, "tremendo", fundo=p["fundo"])
    elif modo == "vulcao":
        img.paste(_gradiente([(70, 80, 100), (150, 140, 130)], 0, int(chao)), (0, 0))
        d.polygon([(0, chao), (W * 0.12, H * 0.5), (W * 0.3, chao)], fill=(90, 96, 110))
        d.polygon([(W * 0.62, chao), (W * 0.9, H * 0.48), (W * 1.1, chao)], fill=(96, 100, 116))
        d.polygon([(W * 0.18, chao), (W * 0.42, H * 0.38), (W * 0.58, H * 0.38), (W * 0.82, chao)], fill=(70, 62, 66))
        d.polygon([(W * 0.42, H * 0.38), (W * 0.58, H * 0.38), (W * 0.62, H * 0.46), (W * 0.38, H * 0.46)], fill=(54, 48, 52))
        sobe = _suave(u / 0.9)
        for j in range(14):                                           # coluna de cinza
            g = _suave(sobe * 1.4 - j * 0.06)
            if g <= 0:
                continue
            y = H * 0.38 - j * H * 0.03 * g
            rr = W * (0.05 + j * 0.012) * g
            _el(d, W * 0.5 + math.sin(t * 2 + j) * 12, y, rr, rr * 0.8, fill=(110, 100, 96, 235))
        _el(d, W * 0.5, H * 0.385, W * 0.07, 16, fill=(255, 120, 40, int(200 * sobe)))
        d.rectangle((0, chao, W, H), fill=(60, 90, 70))
        _el(d, W * 0.3, chao + 60, W * 0.22, 30, fill=(60, 110, 150))  # lago dos Andes
    elif modo == "recorde":
        img.paste(_gradiente([(20, 30, 60), (40, 60, 100)]), (0, 0))
        k_ = _suave(u / 0.5)
        mx, my = W * 0.5, H * 0.36
        d.polygon([(mx - 70, my - 220), (mx - 10, my - 220), (mx + 20, my - 80), (mx - 40, my - 80)], fill=(40, 110, 220))
        d.polygon([(mx + 70, my - 220), (mx + 10, my - 220), (mx - 20, my - 80), (mx + 40, my - 80)], fill=(220, 50, 60))
        r = 170 * k_
        _el(d, mx, my + 60, r + 14, r + 14, fill=(200, 140, 20))
        _el(d, mx, my + 60, r, r, fill=(255, 200, 50))
        if k_ > 0.6:
            _centro_texto(d, mx, my + 60, "9,5", _f(110), (120, 70, 10))
        for k in range(5):
            _casa_tremendo(d, W * (0.1 + 0.2 * k), chao, 60, t, k, forte=0.4)
        d.rectangle((0, chao, W, H), fill=(110, 96, 78))
    else:
        # cenário: rua de uma cidadezinha do sul do Chile no fim da tarde, morros e um vulcão nevado ao fundo
        img.paste(_gradiente([(70, 110, 170), (190, 160, 140), (230, 180, 120)], 0, int(chao)), (0, 0))
        _brilho_sol(d, W * 0.82, H * 0.22, 46)
        d.polygon([(W * 0.4, chao - H * 0.12), (W * 0.62, H * 0.3), (W * 0.84, chao - H * 0.12)], fill=(120, 120, 140))
        d.polygon([(W * 0.56, H * 0.34), (W * 0.62, H * 0.3), (W * 0.68, H * 0.34), (W * 0.64, H * 0.36), (W * 0.6, H * 0.35)], fill=(245, 248, 255))
        d.polygon([(0, chao - H * 0.06), (W * 0.3, chao - H * 0.16), (W * 0.6, chao - H * 0.08), (W, chao - H * 0.14), (W, chao), (0, chao)], fill=(70, 110, 80))
        forte = 0.4 + 0.6 * _suave(u / 0.4)
        tre = math.sin(t * 37) * 8 * forte
        for k in range(5):
            _casa_tremendo(d, W * (0.08 + 0.21 * k), chao - 30, 80, t, k, forte=forte,
                           cor=[(214, 196, 168), (180, 200, 214), (230, 210, 150), (200, 170, 160), (190, 214, 180)][k])
        d.rectangle((0, chao - 30, W, H), fill=(96, 90, 86))
        d.rectangle((0, chao - 34, W, chao - 26), fill=(150, 146, 140))
        _rachadura_chao(d, W * 0.02 + tre, chao + 40, W * 0.96, forte * _suave(u / 0.7), seed=n % 7)
        poste_x = W * 0.86
        inc = math.sin(t * 9) * 0.12 * forte
        d.line((poste_x, chao - 30, poste_x + math.sin(inc) * 420, chao - 30 - math.cos(inc) * 420), fill=(60, 56, 54), width=14)
        for k in range(10):                                           # poeira subindo
            rnd = random.Random(k + 77)
            yy = chao - 40 - ((t * 120 + rnd.random() * 200) % 200)
            _el(d, rnd.random() * W, yy, 40, 18, fill=(200, 186, 160, 70))
        _pessoa(d, W * 0.5 + tre, chao + 10, 380, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.14 + 60, "?", _f(int(150 * s)), p["acento"])
    if modo == "relogio":                                             # o relógio correndo por cima da rua tremendo
        tre = math.sin(t * 41) * 10
        d.rectangle((0, 0, W, H), fill=(6, 12, 32, 110))
        _relogio_parede(d, W * 0.5 + tre, H * 0.36, 230, t, vel=12.0, p=p)
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"terremoto": _terremoto})


# ---------------------------------------------------------------- lula-colossal (o maior olho do planeta)
def _olho_colossal(d, x, y, r, t, luz=True, olha=(0.0, 0.0)):
    """O olho da lula-colossal: globo escuro com íris dourada, pupila enorme, reflexo e o farol (fotóforo)."""
    _el(d, x, y, r * 1.08, r * 1.08, fill=(90, 30, 34))
    _el(d, x, y, r, r, fill=(30, 26, 36))
    _el(d, x + olha[0] * r * 0.1, y + olha[1] * r * 0.1, r * 0.82, r * 0.82, fill=(150, 120, 60))
    _el(d, x + olha[0] * r * 0.14, y + olha[1] * r * 0.14, r * 0.62, r * 0.62, fill=(8, 8, 14))
    _el(d, x - r * 0.3, y - r * 0.34, r * 0.16, r * 0.12, fill=(255, 255, 255, 220))
    _el(d, x + r * 0.22, y + r * 0.2, r * 0.06, r * 0.05, fill=(255, 255, 255, 150))
    if luz:
        b = 0.6 + 0.4 * math.sin(t * 3)
        fx, fy = x + r * 0.15, y + r * 1.0
        for k in range(5, 0, -1):
            _el(d, fx, fy, r * 0.1 * k, r * 0.06 * k, fill=(120, 230, 255, int(26 * b)))
        _el(d, fx, fy, r * 0.12, r * 0.07, fill=(190, 245, 255))


def _lula_colossal(d, x, y, s, t, olha=1, luz=True, filhote=False):
    """Lula-colossal de lado: manto comprido com nadadeiras na ponta, cabeça com o olho enorme, 8 braços e 2
    tentáculos com ganchos ondulando. s = comprimento do manto em px; olha = 1 (braços para a direita) ou -1."""
    o = olha
    pele = (200, 230, 240, 150) if filhote else (176, 52, 48)
    escuro = (150, 200, 220, 120) if filhote else (120, 30, 34)
    claro = (230, 250, 255, 170) if filhote else (214, 96, 80)
    bx = x - o * s * 0.5                                              # base do manto (ponta com nadadeiras)
    hx = x + o * s * 0.5                                              # onde começa a cabeça
    d.polygon([(bx - o * s * 0.1, y), (bx + o * s * 0.12, y - s * 0.26), (bx + o * s * 0.3, y - s * 0.08),
               (bx + o * s * 0.3, y + s * 0.08), (bx + o * s * 0.12, y + s * 0.26)], fill=escuro)     # nadadeiras
    d.polygon([(bx, y - s * 0.04), (bx + o * s * 0.3, y - s * 0.17), (hx, y - s * 0.2), (hx, y + s * 0.2),
               (bx + o * s * 0.3, y + s * 0.17), (bx, y + s * 0.04)], fill=pele)
    d.polygon([(bx + o * s * 0.1, y - s * 0.08), (hx - o * s * 0.05, y - s * 0.17), (hx - o * s * 0.05, y - s * 0.08)], fill=claro)
    if not filhote:
        for k in range(14):                                           # manchas da pele (cromatóforos)
            rnd = random.Random(k + 5400)
            _el(d, bx + o * s * (0.2 + 0.75 * rnd.random()), y + s * rnd.uniform(-0.13, 0.13), s * 0.02, s * 0.015, fill=(130, 34, 38))
    cx = hx + o * s * 0.12
    _el(d, cx, y, s * 0.16, s * 0.17, fill=pele)                      # cabeça
    for k in range(10):                                               # 8 braços e 2 tentáculos mais longos
        tent = k >= 8
        comp = s * (1.05 if tent else 0.62)
        ang0 = (k - 4.5) * 0.09
        pts = []
        for j in range(18):
            g = j / 17
            a = ang0 + math.sin(t * 2.2 + k * 0.9 - g * 3) * 0.35 * g
            px = cx + o * (s * 0.12 + comp * g) * math.cos(a)
            py = y + (s * 0.12 + comp * g) * math.sin(a) + (k - 4.5) * s * 0.012
            pts.append((px, py))
        w = max(3, int(s * (0.035 if tent else 0.045)))
        d.line(pts, fill=pele if not tent else escuro, width=w, joint="curve")
        if tent and not filhote:                                      # a ponta do tentáculo com ganchos
            ex, ey = pts[-1]
            _el(d, ex, ey, s * 0.06, s * 0.035, fill=escuro)
            for g in range(3):
                gx = ex - o * s * 0.03 * g
                d.arc((gx - 12, ey - 14, gx + 12, ey + 10), 180, 330, fill=(240, 230, 210), width=4)
    _olho_colossal(d, cx, y - s * 0.02, s * 0.075, t, luz=luz and not filhote, olha=(o * 0.4, 0.1))


def _lula_quadro(img, cena, t, dur, n, p):
    """A lula-colossal (o maior olho do reino animal). Sem modo: você no fundo escuro com a lanterna e o olho enorme
    acendendo na sua frente ("pergunta"). Modos: "apresenta" (ela inteira passando no escuro), "fundo" (a descida
    com o medidor de "de" a "ate" metros e a luz do Sol sumindo), "olho" (o olho gigante de perto com a régua;
    "bola": a bola de futebol do lado para comparar), "lente" (a lente do olho do lado de uma laranja), "farol" (os
    olhos com a luz própria acesa no escuro), "ganchos" (a ponta do tentáculo com os ganchos girando), "tamanho"
    (ela inteira com a régua e você pequeno), "cachalote" (a briga com o cachalote), "achado" (1925: o pedaço achado
    na barriga de um cachalote), "filhote" (o robô com as luzes filmando o filhote transparente). "medida" e "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    img.paste(_gradiente([(4, 14, 34), (2, 6, 18), (0, 2, 8)]), (0, 0))
    for k in range(40):                                               # neve marinha caindo
        rnd = random.Random(k + 5500)
        yy = (rnd.random() * H + t * (20 + 30 * rnd.random())) % H
        _el(d, rnd.random() * W, yy, 3, 3, fill=(200, 220, 240, 70))
    if modo == "fundo":
        de, ate = float(cena.get("de", 0)), float(cena.get("ate", 1000))
        prof = de + (ate - de) * _suave(u / 0.85)
        luz = max(0.0, 1 - prof / 600)
        img.paste(_gradiente([(int(20 + 60 * luz), int(60 + 120 * luz), int(110 + 110 * luz)), (2, 6, 18)]), (0, 0))
        for k in range(7):                                            # raios de sol sumindo
            x0 = W * (0.1 + 0.13 * k)
            d.polygon([(x0, 0), (x0 + 60, 0), (x0 + 220, H * 0.7), (x0 + 120, H * 0.7)], fill=(255, 255, 230, int(40 * luz)))
        _submarino(d, W * 0.45, H * 0.36, p, t, luz=True, esc=0.8)
        d.rounded_rectangle((W * 0.72, H * 0.14, W * 0.94, H * 0.62), radius=20, fill=(8, 18, 46, 200))
        for k in range(6):
            yy = H * (0.16 + 0.44 * k / 5)
            d.line((W * 0.74, yy, W * 0.79, yy), fill=(200, 210, 230), width=4)
        yv = H * (0.16 + 0.44 * min(1.0, prof / max(ate, 1)))
        d.polygon([(W * 0.8, yv), (W * 0.86, yv - 20), (W * 0.86, yv + 20)], fill=p["acento"])
        _centro_texto(d, W * 0.42, H * 0.64, f"{prof:,.0f} M".replace(",", "."), _f(90, True), p["acento"])
        if prof > 500:
            _centro_texto(d, W * 0.42, H * 0.2, "SEM LUZ DO SOL", _f(50), (150, 170, 200))
        if u > 0.6 and ate >= 900:
            _lula_colossal(d, W * 0.2, H * 0.5, 260, t, olha=1)
    elif modo == "olho":
        rr = W * (0.2 if cena.get("bola") else 0.3) * (0.8 + 0.2 * _suave(u / 0.6))
        ox = W * (0.3 if cena.get("bola") else 0.5)
        oy = H * 0.38
        _el(d, ox, oy, rr * 1.5, rr * 1.4, fill=(150, 44, 44))        # a pele em volta
        for k in range(20):
            rnd = random.Random(k + 5600)
            a = rnd.random() * 6.283
            _el(d, ox + math.cos(a) * rr * 1.3, oy + math.sin(a) * rr * 1.2, 16, 12, fill=(110, 28, 32))
        _olho_colossal(d, ox, oy, rr, t, luz=False, olha=(math.sin(t), 0.2))
        d.line((ox - rr, oy + rr * 1.25, ox + rr, oy + rr * 1.25), fill=(255, 255, 255), width=6)    # régua
        for k in range(5):
            xx = ox - rr + 2 * rr * k / 4
            d.line((xx, oy + rr * 1.25 - 14, xx, oy + rr * 1.25 + 14), fill=(255, 255, 255), width=4)
        if cena.get("bola"):
            bx, by, br = W * 0.76, oy, rr * 0.85 * _suave(u / 0.5)
            if br > 4:
                _el(d, bx, by, br, br, fill=(245, 245, 245))
                for k in range(5):
                    a = k / 5 * 6.283 + 0.3
                    _el(d, bx + math.cos(a) * br * 0.55, by + math.sin(a) * br * 0.55, br * 0.2, br * 0.2, fill=(30, 30, 36))
                _el(d, bx, by, br * 0.22, br * 0.22, fill=(30, 30, 36))
                _centro_texto(d, (ox + rr * 1.5 + bx - br) / 2, oy, "=", _f(110), p["acento"])
    elif modo == "lente":
        lx, ly, lr = W * 0.32, H * 0.38, W * 0.17
        _el(d, lx, ly, lr * 1.3, lr * 1.3, fill=(60, 120, 160, 60))
        _el(d, lx, ly, lr, lr, fill=(200, 225, 240, 200))
        _el(d, lx - lr * 0.3, ly - lr * 0.35, lr * 0.25, lr * 0.18, fill=(255, 255, 255, 230))
        _centro_texto(d, lx, ly + lr + 60, "LENTE", _f(48), p["fig"])
        g = _suave(u / 0.5)
        ox, oy, orr = W * 0.72, H * 0.38, lr * 1.02 * g
        if orr > 4:
            _el(d, ox, oy, orr, orr, fill=(245, 140, 30))
            for k in range(30):
                rnd = random.Random(k + 5700)
                a, rr_ = rnd.random() * 6.283, rnd.random() * orr * 0.85
                _el(d, ox + math.cos(a) * rr_, oy + math.sin(a) * rr_, 4, 4, fill=(220, 110, 20))
            _el(d, ox - orr * 0.3, oy - orr * 0.35, orr * 0.2, orr * 0.14, fill=(255, 200, 130))
            d.polygon([(ox, oy - orr), (ox + 30, oy - orr - 50), (ox + 60, oy - orr - 30)], fill=(70, 150, 60))
            _centro_texto(d, ox, oy + lr + 60, "LARANJA", _f(48), p["fig"])
    elif modo == "farol":
        _lula_colossal(d, W * 0.3, H * 0.42, 400, t, olha=1, luz=True)
        for k in range(8):                                            # peixinhos fugindo da luz
            rnd = random.Random(k + 5800)
            fx = (W * 0.7 + rnd.random() * W * 0.3 + t * 140) % W
            _el(d, fx, H * (0.2 + 0.4 * rnd.random()), 22, 8, fill=(180, 200, 220, 140))
    elif modo == "ganchos":
        cx, cy = W * 0.5, H * 0.4
        d.line([(0, cy + 120), (W * 0.3, cy + 60), (cx - 120, cy)], fill=(120, 30, 34), width=60, joint="curve")
        _el(d, cx, cy, 260, 150, fill=(120, 30, 34))
        for k in range(10):                                           # ventosas
            _el(d, cx - 200 + k * 44, cy + 90, 16, 12, fill=(214, 96, 80))
        for k in range(5):                                            # os ganchos girando
            gx = cx - 180 + k * 90
            gy = cy - 40 + (k % 2) * 40
            a = t * 3 + k
            pts = [(gx + math.cos(a + j * 0.25) * (30 + j * 6), gy + math.sin(a + j * 0.25) * (30 + j * 6)) for j in range(8)]
            _el(d, gx, gy, 18, 18, fill=(90, 26, 30))
            d.line(pts, fill=(245, 236, 214), width=12, joint="curve")
            _el(d, pts[-1][0], pts[-1][1], 6, 6, fill=(255, 255, 255))
        if u > 0.4:
            _centro_texto(d, W * 0.5, H * 0.18, "GIRAM!", _f(80), p["acento"])
    elif modo == "tamanho":
        g = _suave(u / 0.6)
        _lula_colossal(d, W * 0.36, H * 0.36, 360, t, olha=1, luz=True)
        x0, x1 = W * 0.16, W * 0.16 + W * 0.79 * g
        d.line((x0, H * 0.52, x1, H * 0.52), fill=(255, 255, 255), width=6)
        d.line((x0, H * 0.5, x0, H * 0.54), fill=(255, 255, 255), width=6)
        d.line((x1, H * 0.5, x1, H * 0.54), fill=(255, 255, 255), width=6)
        _pessoa(d, W * 0.86, H * 0.62, 150, p["fig"], t, "tremendo", fundo=p["fundo"])
    elif modo == "cachalote":
        cx = W * 0.5 + math.sin(t * 1.5) * 30
        _cachalote(d, cx - 40, H * 0.4, 330, (70, 74, 90))
        _lula_colossal(d, cx + 150, H * 0.48, 300, t, olha=-1, luz=False)
        for k in range(12):                                           # bolhas da briga
            rnd = random.Random(k + 5900)
            yy = H * 0.5 - ((t * 200 + rnd.random() * 400) % 400)
            _el(d, cx + rnd.uniform(-200, 200), yy, 10, 10, outline=(200, 230, 255, 150), width=3)
    elif modo == "achado":
        _cachalote(d, W * 0.48, H * 0.34, 380, (70, 74, 90))
        d.ellipse((W * 0.3, H * 0.32, W * 0.56, H * 0.44), outline=p["acento"], width=8)
        for k in range(6):                                            # o pedaço de braços achado lá dentro
            a = -0.6 + k * 0.24
            d.line((W * 0.43, H * 0.38, W * 0.43 + math.cos(a) * 90, H * 0.38 + math.sin(a) * 50), fill=(176, 52, 48), width=12)
        d.rounded_rectangle((W * 0.3, H * 0.5, W * 0.7, H * 0.62), radius=24, fill=(240, 236, 226))
        _centro_texto(d, W * 0.5, H * 0.56, "1925", _f(110, True), (180, 40, 40))
    elif modo == "filhote":
        rx, ry = W * 0.74, H * 0.24                                   # o robô com as luzes
        d.rounded_rectangle((rx - 120, ry - 70, rx + 120, ry + 70), radius=20, fill=(240, 200, 40))
        d.rectangle((rx - 120, ry + 40, rx + 120, ry + 70), fill=(60, 60, 70))
        for k in (-60, 60):
            _el(d, rx + k, ry + 90, 20, 14, fill=(255, 255, 230))
        d.polygon([(rx - 80, ry + 100), (rx + 80, ry + 100), (W * 0.62, H * 0.66), (W * 0.06, H * 0.66)], fill=(255, 255, 220, 40))
        _lula_colossal(d, W * 0.36, H * 0.48, 250 + 60 * _suave(u / 0.6), t, olha=1, filhote=True)
        _el(d, rx - 60, ry - 10, 26, 26, fill=(30, 30, 40))           # câmera
        if math.sin(t * 6) > 0:
            _el(d, rx + 80, ry - 40, 10, 10, fill=(255, 50, 50))
            d.text((rx + 96, ry - 58), "REC", font=_f(34), fill=(255, 80, 80))
    elif modo == "apresenta":
        _lula_colossal(d, W * 0.3 + math.sin(t * 0.8) * 30, H * 0.4, 380, t, olha=1)
    else:                                                             # você com a lanterna e o olho acendendo
        lx, ly = W * 0.3, H * 0.58
        d.polygon([(lx + 40, ly - 160), (W * 1.05, H * 0.16), (W * 1.05, H * 0.62)], fill=(255, 250, 210, 34))
        acende = _suave((u - 0.15) / 0.4)
        rr = W * 0.2
        ox, oy = W * 0.68, H * 0.36
        if acende > 0:
            _el(d, ox, oy, rr * 1.6, rr * 1.5, fill=(140, 40, 40, int(200 * acende)))
            for k in range(6):
                a = -0.5 + k * 0.2
                d.line([(ox + rr * 0.9, oy + rr * 0.6), (ox + rr * 1.6 + math.cos(a + t) * 80, oy + rr * 1.3 + k * 30)],
                       fill=(140, 40, 40, int(200 * acende)), width=40)
            _olho_colossal(d, ox, oy, rr * acende, t, luz=True, olha=(-0.7, 0.4))
        _pessoa(d, lx, H * 0.72, 380, p["fig"], t, "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.3, H * 0.14 + 60, "?", _f(int(150 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.68, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"lula": _lula_quadro})


# ---------------------------------------------------------------- tornado (o tornado mais largo já registrado: El Reno, Oklahoma, 2013)
def _planicie(img, d, chao, t, escuro=0.3):
    """Planície de Oklahoma: céu de supercélula (base escura e baixa), campo de trigo e cerca até o horizonte."""
    _ceu_tempestade(img, d, chao, t, escuro=escuro)
    for k in range(24):                                              # faixa clara no horizonte (luz embaixo da tempestade)
        f = k / 23
        d.rectangle((0, chao - H * 0.16 * (1 - f) - 8, W, chao), fill=(200, 196, 170, int(18 + 6 * f)))
    _el(d, W * 0.5, chao - H * 0.38, W * 0.95, H * 0.08, fill=(26, 32, 40, 170))          # base da supercélula
    img.paste(_gradiente([(150, 140, 86), (120, 112, 64), (70, 64, 40)], 0, int(H - chao)), (0, int(chao)))
    d.line((0, chao, W, chao), fill=(60, 70, 70), width=4)
    for k in range(70):                                              # trigo balançando
        rnd = random.Random(k + 9900)
        x, f = rnd.random() * W, rnd.random()
        y = chao + 10 + f * (H - chao) * 0.7
        bal = math.sin(t * 6 + k) * (6 + 10 * f)
        d.line((x, y, x + bal, y - 18 - 26 * f), fill=(200, 184, 110), width=3 + int(2 * f))
    for k in range(9):                                               # cerca até o horizonte
        f = k / 8
        x = W * (0.02 + 0.3 * f)
        y = H - (H - chao) * (0.15 + 0.85 * f ** 0.6)
        h_ = 120 * (1 - f * 0.8)
        d.line((x, y, x, y - h_), fill=(80, 60, 40), width=max(3, int(10 * (1 - f))))
        if k:
            d.line((xa, ya - ha * 0.7, x, y - h_ * 0.7), fill=(90, 80, 70), width=2)
        xa, ya, ha = x, y, h_


def _funil(img, cx, chao, base, topo, t, cor=(44, 48, 58), poeira=True):
    """Tornado de cunha: o funil girando do chão até a base da nuvem (mais largo em cima, como os de verdade).
    "base"/"topo" = larguras em pixels."""
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    ytop = chao - H * 0.4
    lados_e, lados_d = [], []
    for k in range(31):                                              # lados levemente côncavos e tremendo
        f = k / 30
        y = chao - (chao - ytop) * f
        w_ = base + (topo - base) * (f ** 1.6)
        ond = math.sin(t * 2.5 + f * 5) * 10
        lados_e.append((cx - w_ / 2 + ond + math.sin(t * 7 + k) * 4, y))
        lados_d.append((cx + w_ / 2 + ond - math.sin(t * 6 + k) * 4, y))
    d.polygon(lados_e + lados_d[::-1], fill=cor + (240,))
    for k in range(31):                                              # lado iluminado à esquerda (volume)
        xe, y = lados_e[k]
        xd, _ = lados_d[k]
        d.line((xe + 4, y, xe + (xd - xe) * 0.22, y), fill=tuple(min(255, c + 22) for c in cor) + (240,), width=int((chao - ytop) / 30) + 3)
    for k in range(34):                                              # estrias girando (curvas, passam pela frente)
        rnd = random.Random(k + 9950)
        f = rnd.random()
        y = chao - (chao - ytop) * f
        w_ = base + (topo - base) * (f ** 1.6)
        fase = (t * 0.8 + rnd.random()) % 1.0
        x0 = cx - w_ / 2 + w_ * fase
        comp = w_ * 0.25
        d.arc((x0 - comp, y - 22, x0 + comp, y + 22), 20, 160, fill=(92, 98, 108, 240), width=6)
    _el(d, cx, ytop, topo * 0.75, 70, fill=(52, 58, 68, 230))       # nuvem-parede em cima
    if poeira:                                                       # nuvem de poeira e destroços na base
        for k in range(18):
            rnd = random.Random(k + 9970)
            a = t * 2.5 + k * 0.35
            x = cx + math.cos(a) * base * (0.45 + 0.25 * rnd.random())
            y = chao - 30 - rnd.random() * 110
            _el(d, x, y, 110 + 60 * rnd.random(), 56, fill=(126, 106, 80, 150))
        for k in range(16):
            rnd = random.Random(k + 9990)
            a = t * 4 + k
            x = cx + math.cos(a) * base * (0.4 + 0.3 * rnd.random())
            y = chao - 60 - ((t * 220 + rnd.random() * 500) % 500)
            r = 6 + 6 * rnd.random()
            d.polygon([(x - r, y), (x, y - r * 0.6), (x + r, y + r * 0.3)], fill=(56, 40, 28))
    cam = cam.filter(ImageFilter.GaussianBlur(4))
    img.paste(cam, (0, 0), cam)


def _oklahoma(d, ox, oy, s, cor=(196, 168, 110)):
    """Contorno do estado de Oklahoma (com a "panela" no oeste). s = largura em pixels. Devolve lon/lat -> pixel."""
    pts = [(-103, 37), (-94.62, 37), (-94.43, 36.5), (-94.43, 35.4), (-94.48, 33.64), (-95.3, 33.88), (-96, 33.84),
           (-96.9, 33.95), (-97.6, 33.86), (-98.1, 34.12), (-98.6, 34.15), (-99.2, 34.4), (-99.7, 34.4),
           (-100, 34.56), (-100, 36.5), (-103, 36.5)]
    k = s / 8.6
    pos = lambda lon, lat: (ox + (lon + 103) * k, oy + (37 - lat) * k)
    poli = [pos(*q) for q in pts]
    d.polygon([(x + 10, y + 12) for x, y in poli], fill=(10, 30, 50, 140))
    d.polygon(poli, fill=cor)
    d.line(poli + [poli[0]], fill=(250, 230, 180), width=5)
    return pos


def _radar_caminhao(d, x, chao, s, t):
    """Caminhão de radar móvel com a antena (prato) girando em cima."""
    _carro(d, x, chao, s, (236, 238, 242))
    d.rectangle((x - s * 0.5, chao - s * 0.42, x - s * 0.05, chao - s * 0.2), fill=(220, 222, 228))
    a = math.sin(t * 2) * 0.35
    px, py = x - s * 0.25, chao - s * 0.42
    d.line((px, py, px, py - s * 0.22), fill=(80, 84, 92), width=max(4, int(s * 0.03)))
    cx_, cy_ = px + math.sin(a) * s * 0.05, py - s * 0.36
    _el(d, cx_, cy_, s * 0.3 * (0.6 + 0.4 * abs(math.cos(a))), s * 0.3, fill=(245, 246, 250), outline=(120, 124, 134), width=5)
    _el(d, cx_, cy_, s * 0.04, s * 0.04, fill=(120, 124, 134))
    return cx_, cy_


def _tornado(img, cena, t, dur, n, p):
    """O tornado mais largo já registrado (El Reno, Oklahoma, 31/05/2013). Sem modo: você na planície e o funil
    gigante vindo ("pergunta"). Modos: "mapa" (Oklahoma com El Reno piscando), "cresce" (o funil fino virando cunha),
    "largura" (a régua embaixo do funil; "campos": campos de futebol enfileirados contando até "ate"), "radar" (o
    caminhão de radar e o mostrador subindo; "medida"), "curva" (vista de cima: o caminho para leste e a virada
    para o norte), "estrada" (carros na estrada e o funil cruzando), "nota" (cartões EF0 a EF5: "de" acende e depois
    "para"), "campo" (o funil passando por campo vazio, sem casas), "recorde" (o funil com a medalha). "medida" e
    "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    chao = H * 0.64
    if modo == "mapa":
        img.paste(_gradiente([(16, 46, 80), (26, 70, 110), (16, 46, 80)]), (0, 0))
        pos = _oklahoma(d, W * 0.04, H * 0.34, W * 0.92)
        ex, ey = pos(-97.95, 35.53)                                  # El Reno
        pul = 1 + 0.25 * math.sin(t * 6)
        _el(d, ex, ey, 46 * pul, 46 * pul, outline=p["acento"], width=10)
        _el(d, ex, ey, 14, 14, fill=(230, 50, 50))
        d.line((ex, ey - 50, ex - 40, ey - 190), fill=p["acento"], width=6)
        _centro_texto(d, ex - 40, ey - 230, "EL RENO", _f(60), p["acento"])
        _centro_texto(d, W * 0.5, H * 0.6, "OKLAHOMA", _f(76), (240, 220, 170))
        _centro_texto(d, W * 0.5, H * 0.65, "ESTADOS UNIDOS", _f(48), (200, 220, 240))
    elif modo == "cresce":
        _planicie(img, d, chao, t, 0.4)
        g = _suave(u / 0.85)
        _funil(img, W * 0.55, chao + 10, 40 + g * W * 0.62, 180 + g * W * 0.72, t, poeira=g > 0.3)
        _pessoa(d, W * 0.16, H * 0.8, 230, p["fig"], t, "tremendo", fundo=p["fundo"])
    elif modo == "largura":
        _planicie(img, d, chao, t, 0.45)
        _funil(img, W * 0.5, chao + 10, W * 0.9, W * 1.05, t)
        ab = _suave(u / 0.5)
        y = H * 0.56                                                 # tudo acima da faixa da legenda (75 a 88%)
        x0, x1 = W * 0.04, W * 0.04 + W * 0.92 * ab
        d.rounded_rectangle((0, y - 60, W, y + 230), radius=0, fill=(8, 18, 46, 190))
        d.line((x0, y, x1, y), fill=p["acento"], width=12)
        d.line((x0, y - 34, x0, y + 34), fill=p["acento"], width=10)
        if ab > 0.95:
            d.line((x1, y - 34, x1, y + 34), fill=p["acento"], width=10)
        if cena.get("campos"):
            tot = int(cena.get("ate", 40))
            cont = int(round(tot * _suave((u - 0.15) / 0.45)))
            larg = W * 0.92 / tot
            for k in range(cont):
                xx = x0 + k * larg
                d.rectangle((xx + 1, y + 40, xx + larg - 1, y + 110), fill=(60, 160, 70), outline=(240, 250, 240), width=2)
            if cont:
                _centro_texto(d, W / 2, y + 160, f"{cont} CAMPOS DE FUTEBOL", _f(54), p["fig"])
    elif modo == "radar":
        _planicie(img, d, chao, t, 0.5)
        _funil(img, W * 0.72, chao, W * 0.42, W * 0.62, t)
        rx, ry = _radar_caminhao(d, W * 0.3, H * 0.8, 360, t)
        for k in range(4):                                           # o feixe do radar
            f = (t * 0.9 + k / 4) % 1
            r = 60 + f * W * 0.5
            d.arc((rx - r, ry - r, rx + r, ry + r), -40, 10, fill=(120, 230, 255, int(220 * (1 - f))), width=7)
        _mostrador(d, W * 0.5, H * 0.3, 200, _suave(u / 0.7), p, cena.get("medida"))
    elif modo == "curva":
        img.paste(_gradiente([(150, 140, 86), (128, 120, 74)]), (0, 0))
        for k in range(1, 6):                                        # estradas de terra em quadriculado
            d.line((W * k / 6, 0, W * k / 6, H), fill=(170, 150, 110), width=10)
            d.line((0, H * k / 6, W, H * k / 6), fill=(170, 150, 110), width=10)
        pts = [(W * 0.08, H * 0.32), (W * 0.3, H * 0.4), (W * 0.52, H * 0.48), (W * 0.62, H * 0.5), (W * 0.7, H * 0.44),
               (W * 0.72, H * 0.3), (W * 0.74, H * 0.18)]
        g = _suave(u / 0.85) * (len(pts) - 1)
        i = int(min(g, len(pts) - 2))
        f = g - i
        cam = pts[: i + 1] + [(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)]
        d.line(cam, fill=(90, 70, 50, 200), width=90, joint="curve")
        d.line(cam, fill=(230, 50, 50), width=14, joint="curve")
        x, y = cam[-1]
        for k in range(14):                                          # o tornado visto de cima (espiral)
            a = -t * 6 + k * 0.6
            r = 18 + k * 7
            _el(d, x + math.cos(a) * r * 0.4, y + math.sin(a) * r * 0.4, r * 0.5, r * 0.5, fill=(60, 64, 72, 90))
        _el(d, x, y, 30, 30, fill=(40, 42, 50))
        if i >= 4:
            d.polygon([(W * 0.74, H * 0.1), (W * 0.68, H * 0.17), (W * 0.8, H * 0.17)], fill=p["acento"])
            _centro_texto(d, W * 0.5, H * 0.64, "VIROU PRO NORTE!", _f(70), p["acento"])
    elif modo == "estrada":
        _planicie(img, d, chao, t, 0.55)
        _funil(img, W * 0.6 - W * 0.15 * u, chao - 10, W * 0.5, W * 0.72, t)
        d.polygon([(0, H * 0.67), (W, H * 0.645), (W, H * 0.7), (0, H * 0.735)], fill=(52, 56, 64))   # acima da legenda
        for k in range(4):
            x = (W * 0.1 + k * W * 0.3 - t * 160) % (W + 300) - 150
            yy = H * 0.72 - x / W * H * 0.03
            _carro(d, x, yy, 180, [(200, 60, 50), (230, 230, 236), (60, 90, 160), (220, 180, 60)][k], freio=True)
    elif modo == "nota":
        _planicie(img, d, chao, t, 0.7)
        _funil(img, W * 0.5, chao, W * 0.55, W * 0.8, t)
        d.rectangle((0, 0, W, H), fill=(6, 12, 30, 140))
        de, para = int(cena.get("de", 5)), cena.get("para")
        atual = de if (para is None or u < 0.45) else int(para)
        cores = [(110, 200, 110), (170, 210, 80), (240, 200, 50), (250, 150, 40), (240, 80, 40), (200, 30, 60)]
        for k in range(6):
            x = W * (0.12 + k * 0.152)
            y = H * 0.5
            on = k == atual
            s = 1.25 + 0.06 * math.sin(t * 6) if on else 1.0
            w_, h_ = 62 * s, 110 * s
            d.rounded_rectangle((x - w_, y - h_, x + w_, y + h_), radius=20, fill=cores[k] if on else (60, 66, 80),
                                outline=(255, 255, 255) if on else None, width=6)
            _centro_texto(d, x, y - h_ * 0.35, "EF", _f(int(40 * s)), (255, 255, 255))
            _centro_texto(d, x, y + h_ * 0.2, str(k), _f(int(90 * s)), (255, 255, 255))
        if para is not None and u >= 0.45:                           # seta descendo de EF5 para a nota nova
            x0, x1 = W * (0.12 + 5 * 0.152), W * (0.12 + int(para) * 0.152)
            yy = H * 0.5 + 190
            d.line((x0, yy, x1, yy), fill=(255, 80, 70), width=12)
            d.polygon([(x1 - 10, yy), (x1 + 30, yy - 26), (x1 + 30, yy + 26)], fill=(255, 80, 70))
    elif modo == "campo":
        _planicie(img, d, chao, t, 0.35)
        _funil(img, W * 0.3 + W * 0.4 * u, chao, W * 0.4, W * 0.6, t)
        _casa(d, W * 0.9, chao + 8, 70, cor=(190, 170, 140), telhado=(120, 60, 50), luz=False)
        k_ = _suave((u - 0.3) / 0.3)
        if k_ > 0:
            _rotulo_caixa(d, H * 0.3, "SEM CASAS = SEM ESTRAGO", p)
    elif modo == "recorde":
        _planicie(img, d, chao, t, 0.3)
        _funil(img, W * 0.42, chao, W * 0.55, W * 0.78, t)
        k_ = _suave(u / 0.5)
        mx, my = W * 0.78, H * 0.3
        d.polygon([(mx - 70, my - 200), (mx - 10, my - 200), (mx + 20, my - 60), (mx - 40, my - 60)], fill=(40, 110, 220))
        d.polygon([(mx + 70, my - 200), (mx + 10, my - 200), (mx - 20, my - 60), (mx + 40, my - 60)], fill=(220, 50, 60))
        r = 110 * k_
        _el(d, mx, my + 40, r + 12, r + 12, fill=(200, 140, 20))
        _el(d, mx, my + 40, r, r, fill=(255, 200, 50))
        if k_ > 0.6:
            _centro_texto(d, mx, my + 40, "Nº1", _f(80), (120, 70, 10))
    else:                                                            # você na planície e o funil gigante vindo
        _planicie(img, d, chao, t, 0.45)
        vem = _suave(u)
        _funil(img, W * 0.6, chao + 10, W * (0.36 + 0.2 * vem), W * (0.72 + 0.2 * vem), t)
        bal = math.sin(t * 10) * 6
        _pessoa(d, W * 0.3 + bal, H * 0.84, 420, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.3, H * 0.5, "?", _f(int(160 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * (0.64 if modo == "largura" else 0.68), str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"tornado": _tornado})


# ---------------------------------------------------------------- onda monstro (Draupner, Mar do Norte, 1/1/1995)
def _mar_noite_tempestade(img, d, horiz, t, escuro=0.0):
    """Céu de tempestade no mar (chumbo com luz fraca no horizonte) e o mar escuro com ondulação e espuma."""
    k_ = 1 - 0.35 * escuro
    img.paste(_gradiente([tuple(int(v * k_) for v in c) for c in ((26, 34, 48), (58, 70, 86), (110, 120, 128))], 0, int(horiz)), (0, 0))
    for k in range(10):                                              # nuvens baixas correndo
        rnd = random.Random(k + 11000)
        x = (rnd.random() * (W + 600) + t * 120 * (0.5 + rnd.random())) % (W + 600) - 300
        y = horiz * (0.08 + 0.6 * rnd.random())
        _el(d, x, y, 300 + 200 * rnd.random(), 50 + 30 * rnd.random(), fill=(20, 26, 38, 80))
    _el(d, W * 0.2, horiz - 10, W * 0.5, 40, fill=(200, 210, 210, 40))           # luz no horizonte
    img.paste(_gradiente([(40, 74, 86), (16, 40, 54), (6, 18, 28)], 0, H - int(horiz)), (0, int(horiz)))
    for k in range(70):                                              # ondulação: arcos claros que andam
        rnd = random.Random(k + 11100)
        f = rnd.random()
        y = horiz + (H - horiz) * f ** 1.6
        x = (rnd.random() * (W + 300) + t * (30 + 90 * f)) % (W + 300) - 150
        larg = 30 + 160 * f
        d.arc((x - larg, y - larg * 0.16, x + larg, y + larg * 0.16), 200, 340, fill=(200, 226, 230, int(60 + 120 * f)), width=max(2, int(2 + 5 * f)))


def _plataforma_mar(d, x, mar, deck, larg, t, laser=False):
    """Plataforma de aço no mar: 4 pernas com treliça saindo da água, convés com módulo, guindaste e heliponto.
    Devolve a altura do convés (y) e o x do laser (embaixo do convés)."""
    aco, esc = (196, 186, 150), (70, 66, 56)
    xs = [x - larg * 0.42, x - larg * 0.15, x + larg * 0.15, x + larg * 0.42]
    for px in xs:                                                    # pernas
        d.line((px, deck, px + (px - x) * 0.08, mar + 60), fill=esc, width=int(larg * 0.05) + 4)
        d.line((px, deck, px + (px - x) * 0.08, mar + 60), fill=aco, width=int(larg * 0.05))
    n = 4
    for k in range(n):                                               # treliça em X
        y0 = deck + (mar - deck) * k / n
        y1 = deck + (mar - deck) * (k + 1) / n
        for a, b in ((0, 1), (1, 2), (2, 3)):
            d.line((xs[a], y0, xs[b], y1), fill=aco, width=6)
            d.line((xs[b], y0, xs[a], y1), fill=aco, width=6)
        d.line((xs[0], y1, xs[3], y1), fill=aco, width=6)
    d.rectangle((x - larg * 0.55, deck - 26, x + larg * 0.55, deck + 10), fill=(60, 64, 72))          # convés
    d.rectangle((x - larg * 0.55, deck - 26, x + larg * 0.55, deck - 18), fill=(250, 200, 40))
    d.rectangle((x - larg * 0.45, deck - larg * 0.32, x + larg * 0.05, deck - 26), fill=(226, 230, 236))   # módulo
    for k in range(4):
        d.rectangle((x - larg * 0.41 + k * larg * 0.11, deck - larg * 0.26, x - larg * 0.35 + k * larg * 0.11, deck - larg * 0.2),
                    fill=(255, 220, 120) if (k + int(t * 2)) % 5 else (120, 140, 160))
    d.rectangle((x + larg * 0.12, deck - max(larg * 0.06, 44), x + larg * 0.55, deck - 26), fill=(90, 96, 104))   # heliponto
    d.line((x + larg * 0.33, deck - larg * 0.06, x + larg * 0.33, deck - larg * 0.06), fill=(255, 255, 255))
    d.line((x - larg * 0.1, deck - larg * 0.32, x - larg * 0.1, deck - larg * 0.62), fill=(250, 200, 40), width=10)  # guindaste
    d.line((x - larg * 0.1, deck - larg * 0.62, x + larg * 0.4, deck - larg * 0.44), fill=(250, 200, 40), width=8)
    if (t * 1.5) % 1 < 0.5:
        _el(d, x - larg * 0.1, deck - larg * 0.64, 8, 8, fill=(255, 60, 60))
    lx = x - larg * 0.28
    if laser:
        _el(d, lx, deck + 18, 16, 12, fill=(40, 40, 46))
    return lx


def _onda_monstro_desenho(img, x, base, alt, larg, t, cor=(28, 92, 110)):
    """A parede de água: corpo escuro esverdeado, a face mais clara, a crista dobrando para a frente com espuma
    e respingos. (x = centro, base = linha do mar, alt e larg em px)."""
    if alt < 4:
        return
    cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    pts = []
    for k in range(41):
        f = k / 40
        xx = x - larg / 2 + larg * f
        lado = 0.34 if f < 0.62 else 0.09                            # costas longas e frente quase vertical
        h = alt * math.exp(-((f - 0.62) / lado) ** 2) + math.sin(xx * 0.02 + t * 2) * 8
        pts.append((xx, base - h))
    corpo = [(x - larg / 2 - 60, base + 30)] + pts + [(x + larg / 2 + 60, base + 30)]
    d.polygon(corpo, fill=cor + (255,))
    for k in range(10):                                              # faixas de luz na face da onda
        g = k / 10
        face = [(px, py + (base - py) * g) for px, py in pts[10:26]]
        d.line(face, fill=(120, 200, 200, int(40 * (1 - g))), width=10)
    tx, ty = pts[25]                                                 # a crista dobrando para a frente (lábio caindo)
    r = alt * 0.16
    d.pieslice((tx - r * 0.4, ty - r * 0.25, tx + r * 1.6, ty + r * 1.5), 180, 330, fill=cor + (255,))
    d.arc((tx - r * 0.4, ty - r * 0.25, tx + r * 1.6, ty + r * 1.5), 180, 330, fill=(235, 248, 250, 255), width=max(6, int(alt * 0.03)))
    d.line(pts[14:26], fill=(235, 248, 250, 230), width=max(6, int(alt * 0.025)))
    for k in range(18):                                              # espuma escorrendo pela frente
        rnd = random.Random(k + 11200)
        fy = rnd.random()
        fx = tx + r * 1.2 + (1 - fy) * 0 + rnd.random() * 20
        _el(d, fx + fy * alt * 0.05, ty + r + fy * (base - ty - r), 5 + 6 * rnd.random(), 3 + 3 * rnd.random(), fill=(235, 248, 250, 150))
    for k in range(40):                                              # spray
        rnd = random.Random(k + int(t * 10) * 7)
        sx = tx + (rnd.random() - 0.3) * alt * 0.5
        sy = ty - rnd.random() * alt * 0.25
        r = 3 + rnd.random() * 7
        _el(d, sx, sy, r, r, fill=(240, 250, 255, 180))
    img.paste(cam, (0, 0), cam)


def _veleiro(d, x, y, s, ang_t, t):
    """Veleiro antigo de 3 mastros, de lado (casco de madeira, velas brancas sujas)."""
    inc = math.sin(t * 1.6) * 0.18 + ang_t
    def rot(px, py):
        return (x + px * math.cos(inc) - py * math.sin(inc), y + px * math.sin(inc) + py * math.cos(inc))
    casco = [rot(-s, -s * 0.12), rot(s * 1.05, -s * 0.2), rot(s * 0.8, s * 0.18), rot(-s * 0.85, s * 0.16)]
    d.polygon(casco, fill=(92, 58, 34), outline=(40, 24, 14))
    d.line([rot(-s * 0.95, -s * 0.02), rot(s * 0.95, -s * 0.08)], fill=(150, 110, 60), width=max(3, int(s * 0.03)))
    for k, mx in enumerate((-0.45, 0.05, 0.55)):
        alt = s * (0.95 if k == 1 else 0.8)
        d.line([rot(s * mx, -s * 0.12), rot(s * mx, -s * 0.12 - alt)], fill=(60, 40, 24), width=max(3, int(s * 0.03)))
        for j in range(2):
            y0 = -s * 0.2 - alt * (0.15 + j * 0.42)
            vela = [rot(s * mx - s * 0.2, y0 - alt * 0.32), rot(s * mx + s * 0.2, y0 - alt * 0.32), rot(s * mx + s * 0.24, y0), rot(s * mx - s * 0.16, y0)]
            d.polygon(vela, fill=(226, 218, 196), outline=(120, 110, 90))


def _onda(img, cena, t, dur, n, p):
    """A onda Draupner (Mar do Norte, 1/1/1995), a 1ª onda monstro medida. Sem modo: a plataforma no mar de tempestade
    com você no convés e a parede de água crescendo ("pergunta"; "depois": o mar baixo de novo, a plataforma de pé).
    Modos: "lenda" (veleiro antigo numa onda gigante; "carimbo": carimbo vermelho "LENDA?"), "mapa" (Mar do Norte com a
    Noruega e o ponto da plataforma), "laser" (embaixo do convés: o laser medindo a água), "grafico" (o registro da
    superfície do mar com as ondas de ~12 m; "pico": a de 25,6 m), "regua" (a plataforma com a linha de projeto de 20 m
    e a onda passando dela; "ate" em metros), "cruzado" (dois grupos de ondas se cruzando vistos de cima), "agora" (a
    Terra com pontos acendendo; "ate" = quantos), "recorde" (a medalha). "medida" e "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    horiz = H * 0.42
    y_medida = H * 0.66
    if modo == "lenda":
        _mar_noite_tempestade(img, d, horiz, t, 0.4)
        sobe = 0.75 + 0.25 * _suave(u / 0.6)
        _onda_monstro_desenho(img, W * 0.46, H * 0.74, H * 0.4 * sobe, W * 1.3, t, cor=(24, 70, 86))
        d = ImageDraw.Draw(img, "RGBA")
        _veleiro(d, W * 0.36, H * 0.74 - H * 0.4 * sobe * 0.62, 170, -0.45, t)
        if (t * 0.7) % 2.4 < 0.06:
            d.rectangle((0, 0, W, H), fill=(230, 236, 255, 60))
        if cena.get("carimbo") and u > 0.45:
            k_ = _suave((u - 0.45) / 0.12)
            s = 1.6 - 0.6 * k_
            cx_, cy_ = W * 0.5, H * 0.24
            d.rounded_rectangle((cx_ - 280 * s, cy_ - 95 * s, cx_ + 280 * s, cy_ + 95 * s), radius=20, outline=(230, 40, 50, int(255 * k_)), width=16)
            _centro_texto(d, cx_, cy_, "LENDA?", _f(int(140 * s)), (230, 40, 50, int(255 * k_)))
    elif modo == "mapa":
        img.paste(_gradiente([(10, 48, 92), (18, 76, 128), (10, 48, 92)]), (0, 0))
        for k in range(30):
            y = (k * 70 + t * 18) % H
            d.line((0, y, W, y + 18), fill=(255, 255, 255, 10), width=2)
        terra_c = (120, 140, 96)
        d.polygon([(W * 0.62, 0), (W, 0), (W, H * 0.5), (W * 0.9, H * 0.52), (W * 0.78, H * 0.5), (W * 0.7, H * 0.42),
                   (W * 0.66, H * 0.3), (W * 0.6, H * 0.18)], fill=terra_c)                       # Noruega
        d.polygon([(0, H * 0.1), (W * 0.2, H * 0.12), (W * 0.26, H * 0.3), (W * 0.22, H * 0.5), (W * 0.28, H * 0.62),
                   (W * 0.18, H * 0.7), (0, H * 0.72)], fill=terra_c)                              # Grã-Bretanha
        d.polygon([(W * 0.62, H * 0.6), (W * 0.74, H * 0.58), (W * 0.76, H * 0.72), (W * 0.6, H * 0.74)], fill=terra_c)   # Dinamarca
        px_, py_ = W * 0.5, H * 0.47
        sul = (W * 0.74, H * 0.5)
        f_ = _suave(u / 0.6)
        d.line((px_, py_, px_ + (sul[0] - px_) * f_, py_ + (sul[1] - py_) * f_), fill=p["acento"], width=8)
        pul = 1 + 0.25 * math.sin(t * 6)
        _el(d, px_, py_, 22, 22, fill=(232, 44, 56))
        _el(d, px_, py_, 60 * pul, 60 * pul, outline=(232, 44, 56), width=8)
        _centro_texto(d, W * 0.84, H * 0.22, "NORUEGA", _f(52), (235, 240, 220))
        _centro_texto(d, W * 0.42, H * 0.34, "MAR DO NORTE", _f(60), (150, 200, 240))
    elif modo == "laser":
        img.paste(_gradiente([(40, 50, 64), (70, 84, 98)], 0, int(H * 0.5)), (0, 0))
        mar = H * 0.6 - _suave((u - 0.5) / 0.4) * H * 0.18 * (1 if cena.get("sobe") else 0)
        img.paste(_gradiente([(34, 84, 100), (10, 30, 44)], 0, H - int(mar)), (0, int(mar)))
        crista = [(xx, mar + math.sin(xx * 0.01 + t * 2.5) * 30) for xx in range(0, W + 20, 20)]
        d.polygon(crista + [(W, mar + 40), (0, mar + 40)], fill=(34, 84, 100))
        d.line(crista, fill=(220, 240, 245), width=8)
        deck = H * 0.2
        for px in (W * 0.12, W * 0.88):                              # pernas grossas
            d.rectangle((px - 34, deck, px + 34, H), fill=(170, 160, 130))
            d.line((px - 34, deck, px - 34, H), fill=(110, 100, 80), width=8)
        d.rectangle((0, deck - 120, W, deck + 30), fill=(60, 64, 72))
        d.rectangle((0, deck + 10, W, deck + 30), fill=(250, 200, 40))
        lx, ly = W * 0.5, deck + 50
        d.rounded_rectangle((lx - 70, deck + 30, lx + 70, ly + 40), radius=12, fill=(36, 36, 42))
        alvo = mar + math.sin(lx * 0.01 + t * 2.5) * 30
        brilho = 0.7 + 0.3 * math.sin(t * 20)
        d.line((lx, ly + 40, lx, alvo), fill=(255, 40, 40, int(200 * brilho)), width=10)
        d.line((lx, ly + 40, lx, alvo), fill=(255, 200, 200, 255), width=3)
        _el(d, lx, alvo, 34, 12, fill=(255, 60, 60, 160))
        d.rounded_rectangle((W * 0.62, deck + 70, W * 0.88, deck + 150), radius=14, fill=(8, 18, 46, 210))
        _centro_texto(d, W * 0.75, deck + 110, "LASER", _f(48, True), (255, 90, 90))
        _pessoa(d, W * 0.3, deck - 120, 200, p["fig"], t, "apontando", fundo=p["fundo"])
    elif modo == "grafico":
        img.paste(_gradiente([(8, 22, 48), (14, 36, 70)]), (0, 0))
        x0, x1, yb, yt = W * 0.1, W * 0.94, H * 0.6, H * 0.2
        px_m = (yb - yt) / 28.0
        d.rounded_rectangle((x0 - 40, yt - 60, x1 + 30, yb + 40), radius=26, fill=(4, 12, 30, 200))
        for m in (0, 10, 20):
            y = yb - m * px_m
            d.line((x0, y, x1, y), fill=(80, 110, 150, 120), width=2)
            d.text((x0 - 34, y - 34), str(m), font=_f(34), fill=(150, 180, 220))
        y12 = yb - 12 * px_m
        for xx in range(int(x0), int(x1), 40):
            d.line((xx, y12, xx + 20, y12), fill=(255, 214, 40, 200), width=5)
        d.text((x1 - 170, y12 - 58), "~12 M", font=_f(46), fill=(255, 214, 40))
        pico = bool(cena.get("pico"))
        desenha = _suave(u / 0.7) if not pico else 1.0
        pts = []
        npts = 160
        for k in range(int(npts * desenha) + 1):
            f = k / npts
            rnd = random.Random(k // 8 + 400)
            amp = (9 + 3 * rnd.random()) * px_m
            y = yb - 6 * px_m - math.sin(f * 60) * amp * 0.55
            if pico:
                cresce = _suave((u - 0.15) / 0.45)
                g_ = math.exp(-((f - 0.62) / 0.016) ** 2) * cresce
                y = y * (1 - g_) + (yb - 25.6 * px_m) * g_
            pts.append((x0 + (x1 - x0) * f, y))
        if len(pts) > 1:
            d.line(pts, fill=(90, 220, 255), width=6)
        if pico and u > 0.5:
            k_ = _suave((u - 0.5) / 0.15)
            ppx, ppy = x0 + (x1 - x0) * 0.62, yb - 25.6 * px_m
            _el(d, ppx, ppy - 6, 20 * k_, 20 * k_, fill=(232, 44, 56))
            _centro_texto(d, ppx, yt - 10, "25,6 M", _f(int(80 * k_) + 1), (232, 44, 56))
    elif modo == "regua":
        _mar_noite_tempestade(img, d, horiz, t, 0.2)
        base = H * 0.72
        px_m = (base - H * 0.2) / 28.0
        ate = float(cena.get("ate", 25.6))
        sobe = _suave(u / 0.75)
        _plataforma_mar(d, W * 0.72, base, base - 29 * px_m, W * 0.36, t)
        y20 = base - 20 * px_m
        for xx in range(0, int(W), 50):
            d.line((xx, y20, xx + 28, y20), fill=(232, 44, 56, 230), width=7)
        d.rounded_rectangle((W * 0.5, y20 + 14, W * 0.96, y20 + 80), radius=14, fill=(8, 18, 46, 210))
        _centro_texto(d, W * 0.73, y20 + 47, "PROJETO: 20 M", _f(46), (255, 120, 120))
        _onda_monstro_desenho(img, W * 0.22, base, ate * px_m * sobe, W * 0.8, t)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((W * 0.02, base - 28 * px_m, W * 0.06, base), fill=(250, 250, 250, 200))      # régua
        for m in range(0, 29, 2):
            d.line((W * 0.02, base - m * px_m, W * 0.08 if m % 10 == 0 else W * 0.06, base - m * px_m), fill=(20, 20, 30), width=4)
        if sobe > 0.9:
            _centro_texto(d, W * 0.25, base - ate * px_m - 70, f"{ate:.1f} M".replace(".", ",").replace(",0 ", " "), _f(70), p["acento"])
    elif modo == "cruzado":
        img.paste(_gradiente([(14, 60, 96), (8, 40, 70)]), (0, 0))
        cx_, cy_ = W * 0.5, H * 0.42
        for k in range(14):                                          # grupo 1 (desce) e grupo 2 (anda para a direita)
            y = (k * 110 + t * 140) % (H * 0.72) - 40
            d.line((W * 0.05, y, W * 0.95, y), fill=(170, 230, 245, 110), width=10)
            x = (k * 110 + t * 140) % (W * 1.1) - 60
            d.line((x, H * 0.02, x, H * 0.68), fill=(255, 230, 160, 110), width=10)
        _seta_simples(d, cx_, H * 0.03, cx_, H * 0.14, (170, 230, 245), 14)        # grupo 1 descendo
        _seta_simples(d, W * 0.03, cy_ - 200, W * 0.14, cy_ - 200, (255, 230, 160), 14)   # grupo 2 indo para a direita
        g = _suave((u - 0.2) / 0.5)
        pul = 1 + 0.15 * math.sin(t * 8)
        for k in range(6, 0, -1):
            _el(d, cx_, cy_, (40 + k * 26) * g * pul, (40 + k * 26) * g * pul, fill=(255, 255, 255, 18))
        _el(d, cx_, cy_, 46 * g, 46 * g, fill=(255, 255, 255, 230))
        if g > 0.5:
            _centro_texto(d, cx_, cy_ + 150, "ONDA MONSTRO", _f(56), (255, 255, 255))
    elif modo == "agora":
        img.paste(_gradiente([(4, 8, 24), (10, 20, 50)]), (0, 0))
        for k in range(80):
            rnd = random.Random(k + 11500)
            _el(d, rnd.random() * W, rnd.random() * H * 0.7, 2, 2, fill=(255, 255, 255, 120 + int(100 * rnd.random())))
        from .planetas import planeta
        R = int(W * 0.34)
        tr = planeta("terra", R, t * 0.3)
        cx_, cy_ = W / 2, H * 0.38
        img.paste(tr, (int(cx_ - tr.width / 2), int(cy_ - tr.height / 2)), tr)
        d = ImageDraw.Draw(img, "RGBA")
        ate = int(cena.get("ate", 10))
        pontos = [(-0.55, 0.1), (0.35, -0.45), (-0.2, 0.55), (0.6, 0.25), (-0.65, -0.35), (0.1, 0.1), (0.25, 0.65), (-0.35, -0.6), (0.7, -0.2), (-0.05, -0.3)]
        mostra = int(ate * _suave(u / 0.8) + 0.999)
        for k, (fx, fy) in enumerate(pontos[:max(0, min(ate, mostra))]):
            px_, py_ = cx_ + fx * R * 0.85, cy_ + fy * R * 0.85
            pul = 1 + 0.3 * math.sin(t * 6 + k)
            _el(d, px_, py_, 14, 14, fill=(232, 44, 56))
            _el(d, px_, py_, 34 * pul, 34 * pul, outline=(232, 44, 56, 200), width=6)
    elif modo == "recorde":
        _mar_noite_tempestade(img, d, horiz, t, 0.0)
        _onda_monstro_desenho(img, W * 0.3, H * 0.72, H * 0.26, W * 0.9, t)
        d = ImageDraw.Draw(img, "RGBA")
        k_ = _suave(u / 0.5)
        mx, my = W * 0.74, H * 0.28
        d.polygon([(mx - 70, my - 200), (mx - 10, my - 200), (mx + 20, my - 60), (mx - 40, my - 60)], fill=(40, 110, 220))
        d.polygon([(mx + 70, my - 200), (mx + 10, my - 200), (mx - 20, my - 60), (mx + 40, my - 60)], fill=(220, 50, 60))
        r = 110 * k_
        _el(d, mx, my + 40, r + 12, r + 12, fill=(200, 140, 20))
        _el(d, mx, my + 40, r, r, fill=(255, 200, 50))
        if k_ > 0.6:
            _centro_texto(d, mx, my + 40, "Nº1", _f(80), (120, 70, 10))
    else:                                                            # você no convés e a parede de água vindo
        _mar_noite_tempestade(img, d, horiz, t, 0.3)
        base = H * 0.72
        depois = bool(cena.get("depois"))
        deck = H * 0.47
        lx = _plataforma_mar(d, W * 0.68, base, deck, W * 0.5, t)
        if not depois:
            cresce = (0.4 + 0.6 * _suave(u)) if cena.get("medo") else (0.55 if cena.get("pergunta") else _suave(u))
            _onda_monstro_desenho(img, W * 0.05, base, H * (0.18 + 0.24 * cresce), W * 1.0, t)
            d = ImageDraw.Draw(img, "RGBA")
            if (t * 0.8) % 2.6 < 0.06:
                d.rectangle((0, 0, W, H), fill=(230, 236, 255, 60))
        bal = math.sin(t * 9) * 4
        _pessoa(d, W * 0.86 + bal, deck - 40, 230, p["fig"], t,
                "apontando" if ((cena.get("pergunta") and not cena.get("medo")) or depois) else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.86, H * 0.2, "?", _f(int(150 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, y_medida, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"onda": _onda})


# ---------------------------------------------------------------- cachoeira submarina (Estreito da Dinamarca)
_CAT_PLAT, _CAT_FUNDO = 0.42, 0.93                                   # altura (fração de H) da plataforma e do fundo


def _cat_chao(x):
    """Altura do fundo do mar no corte: plataforma rasa à esquerda, a encosta despencando e o fundo fundo à direita."""
    x0, x1 = W * 0.36, W * 0.8
    if x <= x0:
        return H * _CAT_PLAT + math.sin(x * 0.02) * 8
    if x >= x1:
        return H * _CAT_FUNDO + math.sin(x * 0.03) * 6
    f = (x - x0) / (x1 - x0)
    return H * (_CAT_PLAT + (_CAT_FUNDO - _CAT_PLAT) * (0.5 - 0.5 * math.cos(f * math.pi))) + math.sin(x * 0.05) * 10


def _cat_caminho(f, esp=0.0):
    """Ponto da corrente fria ao longo do fundo (f de 0 a 1), "esp" acima do chão."""
    x = -40 + f * (W + 80)
    return x, _cat_chao(x) - 34 - esp


def _cat_corte(img, d, t, sup=None, fluxo=1.0, quente=False, ceu=True):
    """O mar em corte: céu cinza do Atlântico Norte, a superfície, a água escurecendo com a profundidade, o fundo
    com a plataforma e a encosta, e a cachoeira de água gelada descendo pela encosta (estrias e partículas)."""
    sup = H * 0.16 if sup is None else sup
    if ceu:
        img.paste(_gradiente([(120, 136, 156), (176, 188, 200)], 0, int(sup)), (0, 0))
        for k in range(5):
            rnd = random.Random(k + 12100)
            x = (rnd.random() * (W + 400) + t * 30) % (W + 400) - 200
            _el(d, x, sup * (0.2 + 0.5 * rnd.random()), 200, 40, fill=(210, 218, 228, 120))
    img.paste(_gradiente([(34, 96, 140), (14, 50, 96), (6, 20, 50), (2, 8, 24)], int(sup), H), (0, int(sup)))
    for k in range(7):                                               # luz entrando pela superfície
        x = W * (0.1 + 0.14 * k) + math.sin(t * 0.7 + k) * 20
        d.polygon([(x - 26, sup), (x + 26, sup), (x + 90, sup + H * 0.3), (x + 10, sup + H * 0.3)], fill=(150, 210, 240, 14))
    ond = [(x, sup + math.sin(x * 0.02 + t * 2) * 6) for x in range(0, W + 20, 20)]
    d.line(ond, fill=(200, 230, 250), width=5)
    if quente:                                                       # a água mais quente por cima (tom alaranjado)
        d.rectangle((0, sup + 10, W, H * 0.4), fill=(255, 140, 70, 34))
    pts = [(x, _cat_chao(x)) for x in range(-10, W + 20, 12)]        # fundo do mar com textura
    d.polygon(pts + [(W + 20, H), (-10, H)], fill=(58, 52, 50))
    d.line(pts, fill=(110, 100, 92), width=8)
    for k in range(60):
        rnd = random.Random(k + 12200)
        x = rnd.random() * W
        y = _cat_chao(x) + 20 + rnd.random() * 160
        _el(d, x, y, 10 + 18 * rnd.random(), 6 + 10 * rnd.random(), fill=(40, 36, 36))
    d.line([(x, y + 14) for x, y in pts], fill=(84, 76, 70), width=22)   # borda iluminada da rocha (volume)
    if fluxo > 0:                                                    # brilho da cortina de água na encosta (desfocado)
        glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dg = ImageDraw.Draw(glow)
        enc = [_cat_caminho(j / 40, 45) for j in range(41) if W * 0.3 < _cat_caminho(j / 40)[0] < W * 0.9]
        if len(enc) > 1:
            dg.line(enc, fill=(170, 230, 255, int(150 * fluxo)), width=150, joint="curve")
        for k in range(9):                                           # turbilhão no pé da encosta
            rnd = random.Random(k + 12600)
            x = W * (0.74 + 0.2 * rnd.random())
            y = H * _CAT_FUNDO - 60 - rnd.random() * 90 + math.sin(t * 2 + k) * 12
            r = 50 + 40 * rnd.random()
            _el(dg, x, y, r, r * 0.6, fill=(200, 240, 255, int(90 * fluxo)))
        glow = glow.filter(ImageFilter.GaussianBlur(22))
        img.paste(glow, (0, 0), glow)
    if fluxo > 0:                                                    # a corrente gelada: faixa clara colada no fundo
        faixa = [_cat_caminho(j / 60, 0) for j in range(61)]
        topo = [_cat_caminho(j / 60, 70) for j in range(61)]
        d.polygon(faixa + topo[::-1], fill=(150, 220, 255, int(70 * fluxo)))
        for k in range(46):                                          # estrias correndo encosta abaixo
            rnd = random.Random(k + 12300)
            vel = 0.08 + 0.05 * rnd.random()
            f = (t * vel + rnd.random()) % 1.0
            e = rnd.random() * 60
            a = _cat_caminho(f, e)
            b = _cat_caminho(max(0.0, f - 0.04), e)
            na_encosta = W * 0.36 < a[0] < W * 0.82
            d.line((b, a), fill=(210, 240, 255, int((230 if na_encosta else 140) * fluxo)), width=5 if na_encosta else 3)
    for k in range(30):                                              # neve marinha
        rnd = random.Random(k + 12400)
        x = (rnd.random() * W + math.sin(t + k) * 10) % W
        y = sup + ((rnd.random() * (H - sup)) + t * 14) % (H - sup)
        _el(d, x, y, 3, 3, fill=(220, 235, 245, 120))


def _groenlandia_islandia(d, t, p):
    """Mapa simples: Groenlândia (gelo) à esquerda, Islândia à direita, o estreito no meio e a seta da água fria."""
    img_mar = (18, 60, 110)
    d.rectangle((0, 0, W, H), fill=img_mar)
    gro = [(0, H * 0.12), (W * 0.3, H * 0.1), (W * 0.44, H * 0.2), (W * 0.42, H * 0.34), (W * 0.33, H * 0.46),
           (W * 0.26, H * 0.62), (W * 0.15, H * 0.7), (0, H * 0.72)]
    d.polygon([(x + 12, y + 14) for x, y in gro], fill=(8, 30, 60))
    d.polygon(gro, fill=(236, 242, 248), outline=(170, 196, 220))
    isl = [(W * 0.66, H * 0.4), (W * 0.76, H * 0.36), (W * 0.9, H * 0.38), (W * 0.95, H * 0.45), (W * 0.88, H * 0.52),
           (W * 0.74, H * 0.53), (W * 0.64, H * 0.48)]
    d.polygon([(x + 12, y + 14) for x, y in isl], fill=(8, 30, 60))
    d.polygon(isl, fill=(120, 150, 110), outline=(200, 220, 190))
    _centro_texto(d, W * 0.2, H * 0.34, "GROENLÂNDIA", _f(50), (60, 80, 110))
    _centro_texto(d, W * 0.8, H * 0.58, "ISLÂNDIA", _f(50), (240, 236, 210))
    for k in range(5):                                               # a água fria descendo pelo estreito
        f = (t * 0.35 + k / 5) % 1.0
        x, y = W * 0.56 - f * W * 0.08, H * (0.22 + 0.46 * f)
        _el(d, x, y, 16, 16, fill=(150, 220, 255, int(240 * (1 - abs(f - 0.5) * 1.6))))
    _seta_simples(d, W * 0.58, H * 0.24, W * 0.5, H * 0.66, (120, 210, 255), 16)


def _salto(d, x, base, alt, larg, t, cor=(70, 90, 70)):
    """Cachoeira de terra (o paredão com a água caindo) com altura "alt" em pixels."""
    d.polygon([(x - larg, base), (x - larg * 0.7, base - alt), (x + larg * 0.4, base - alt - 20), (x + larg * 0.5, base)], fill=cor)
    for k in range(9):
        xx = x - larg * 0.1 + k * 6
        d.line((xx, base - alt, xx + math.sin(t * 5 + k) * 4, base), fill=(220, 240, 255, 200), width=4)
    _el(d, x, base, larg * 0.6, 26, fill=(230, 245, 255, 180))


def _cachoeira(img, cena, t, dur, n, p):
    """A maior cachoeira do mundo, no fundo do mar (Estreito da Dinamarca, entre a Groenlândia e a Islândia). Sem modo:
    o mar em corte e você mergulhando na beira da encosta, com a água gelada despencando ("pergunta"). Modos:
    "superficie" (o mar calmo com um barco em cima e a cachoeira escondida embaixo), "mapa" (Groenlândia, Islândia e
    a água fria descendo pelo estreito), "queda" (a régua crescendo do alto da encosta até o fundo; "medida"),
    "compara" (o Salto Angel ao lado da cachoeira do mar, na mesma escala), "vazao" (cubos de água despencando),
    "niagara" (cachoeirinhas enchendo a tela até "ate"), "densidade" (o tanque: a água gelada azul afunda por baixo
    da quente), "afunda" (o corte com as setas: fria descendo, quente por cima), "devagar" (a corrente lenta com o
    contador), "sonda" (o navio baixando o sensor até a corrente; o termômetro gelado). "medida" e "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "mapa":
        _groenlandia_islandia(d, t, p)
    elif modo == "superficie":
        _cat_corte(img, d, t, sup=H * 0.3, fluxo=_suave(u / 0.6))
        _barco(d, W * 0.32 + math.sin(t * 0.5) * 20, H * 0.3 - 12, 120, t, gente=2)
        k_ = _suave((u - 0.2) / 0.3)
        if k_ > 0:
            _rotulo_caixa(d, H * 0.2, "NADA AQUI EM CIMA...", p)
    elif modo == "queda":
        _cat_corte(img, d, t)
        g = _suave(u / 0.75)
        x = W * 0.86
        y0, y1 = H * _CAT_PLAT - 40, H * _CAT_PLAT - 40 + (H * (_CAT_FUNDO - _CAT_PLAT)) * g
        d.line((x, y0, x, y1), fill=p["acento"], width=12)
        d.line((x - 36, y0, x + 36, y0), fill=p["acento"], width=10)
        d.line((x - 36, y1, x + 36, y1), fill=p["acento"], width=10)
        d.line((W * 0.36, y0, x, y0), fill=(255, 255, 255, 120), width=4)
    elif modo == "compara":
        img.paste(_gradiente([(40, 70, 120), (12, 30, 70), (4, 10, 30)]), (0, 0))
        base = H * 0.6                                               # nomes acima da faixa da legenda (75 a 88%)
        cresce = _suave(u / 0.6)
        h_mar = H * 0.44 * cresce
        h_ang = h_mar / 3.58                                         # 979 m x 3,5 km (mesma escala)
        _salto(d, W * 0.25, base, max(4, h_ang), 90, t)
        _centro_texto(d, W * 0.25, base + 60, "SALTO ANGEL", _f(46), p["fig"])
        _centro_texto(d, W * 0.25, base + 115, "979 M", _f(44, True), p["apagado"])
        x = W * 0.68
        d.polygon([(x - 140, base - h_mar), (x - 40, base - h_mar), (x + 160, base), (x - 140, base)], fill=(58, 52, 50))
        for k in range(12):
            f = (t * 0.5 + k / 12) % 1.0
            yy = base - h_mar + f * h_mar
            xx = x - 40 + f * 200
            d.line((xx - 30, yy - 30, xx, yy), fill=(170, 230, 255, 230), width=8)
        _centro_texto(d, W * 0.68, base + 60, "NO FUNDO DO MAR", _f(46), p["acento"])
        _centro_texto(d, W * 0.68, base + 115, "~3,5 KM", _f(44, True), p["acento"])
    elif modo == "vazao":
        _cat_corte(img, d, t, fluxo=1.0)
        for k in range(16):                                          # cubos de água despencando pela encosta
            rnd = random.Random(k + 12500)
            f = (t * 0.22 + k / 16) % 1.0
            x, y = _cat_caminho(0.3 + 0.55 * f, 60 + rnd.random() * 40)
            s = 34
            d.polygon([(x, y - s), (x + s, y - s * 0.5), (x, y), (x - s, y - s * 0.5)], fill=(200, 240, 255, 230))
            d.polygon([(x - s, y - s * 0.5), (x, y), (x, y + s), (x - s, y + s * 0.5)], fill=(90, 170, 230, 230))
            d.polygon([(x + s, y - s * 0.5), (x, y), (x, y + s), (x + s, y + s * 0.5)], fill=(60, 130, 200, 230))
    elif modo == "niagara":
        img.paste(_gradiente([(14, 40, 86), (6, 16, 44)]), (0, 0))
        tot = int(cena.get("ate", 2000))
        mostra = int(tot * _suave(u / 0.8))
        cols, lin = 40, 50                                           # 2.000 cachoeirinhas (40 x 50)
        x0, y0, cw, ch = W * 0.06, H * 0.2, W * 0.88 / cols, H * 0.5 / lin
        for k in range(min(mostra, cols * lin)):
            cx_, cy_ = x0 + (k % cols) * cw, y0 + (k // cols) * ch
            d.rectangle((cx_, cy_, cx_ + cw * 0.8, cy_ + ch * 0.8), fill=(120, 200, 255) if k % 7 else (200, 235, 255))
        _centro_texto(d, W * 0.5, H * 0.13, ("~" if mostra >= tot else "") + f"{mostra:,}".replace(",", ".") + " NIÁGARAS", _f(70), p["acento"])
    elif modo == "densidade":
        img.paste(_gradiente([(14, 40, 86), (6, 16, 44)]), (0, 0))
        x0, x1, y0, y1 = W * 0.1, W * 0.9, H * 0.25, H * 0.68
        g = _suave(u / 0.8)
        d.rectangle((x0, y0, x1, y1), outline=(220, 235, 250), width=8)
        meio = y0 + (y1 - y0) * 0.5
        frente = x0 + (x1 - x0) * g                                  # a fria entra por baixo, como uma cunha
        d.rectangle((x0 + 6, y0 + 6, x1 - 6, y1 - 6), fill=(230, 120, 60, 150))
        d.polygon([(x0 + 6, y0 + 6 + (meio - y0) * g * 0.3), (frente, y1 - 6 - (y1 - meio) * 0.9), (frente, y1 - 6), (x0 + 6, y1 - 6)],
                  fill=(110, 200, 255, 235))
        _centro_texto(d, W * 0.72, y0 + 90, "QUENTE", _f(56), (255, 220, 190))
        _centro_texto(d, W * 0.28, y1 - 80, "GELADA", _f(56), (20, 50, 100))
        _seta_simples(d, W * 0.2, y0 + 60, W * 0.2, y1 - 160, (255, 255, 255), 12)
    elif modo == "afunda":
        _cat_corte(img, d, t, quente=True)
        for k in range(3):                                           # setas: fria descendo a encosta, quente por cima
            f = (t * 0.4 + k / 3) % 1.0
            a = _cat_caminho(0.35 + 0.4 * f, 110)
            b = _cat_caminho(0.35 + 0.4 * min(1.0, f + 0.12), 110)
            _seta_simples(d, a[0], a[1], b[0], b[1], (120, 210, 255), 14)
        _seta_simples(d, W * 0.85, H * 0.3, W * 0.3, H * 0.3, (255, 150, 80), 14)
        _centro_texto(d, W * 0.58, H * 0.25, "MAIS QUENTE", _f(46), (255, 200, 160))
        _centro_texto(d, W * 0.2, H * 0.42, "GELADA", _f(46), (190, 235, 255))
    elif modo == "devagar":
        _cat_corte(img, d, t, fluxo=1.0)
        x, y = _cat_caminho(0.45 + 0.05 * u, 50)                     # a gotinha descendo devagar
        _el(d, x, y, 30, 30, fill=p["acento"])
        _el(d, x - 9, y - 9, 8, 8, fill=(255, 255, 255))
        _centro_texto(d, x + 230, y + 30, "MEIO METRO", _f(44), p["acento"])
        _mostrador(d, W * 0.5, H * 0.3, 170, 0.08 * _suave(u / 0.5), p, None)
    elif modo == "sonda":
        _cat_corte(img, d, t, sup=H * 0.2)
        bx = W * 0.6
        _barco(d, bx, H * 0.2 - 12, 140, t, gente=1, cor=(236, 236, 242))
        prof = H * 0.2 + (H * 0.68 - H * 0.2) * _suave(u / 0.7)
        d.line((bx, H * 0.2, bx, prof), fill=(230, 230, 230), width=4)
        d.rounded_rectangle((bx - 30, prof, bx + 30, prof + 90), radius=12, fill=(250, 200, 40), outline=(40, 30, 10), width=4)
        if u > 0.6:                                                  # o sensor achou a água gelada
            r = 60 + 30 * math.sin(t * 8)
            _el(d, bx, prof + 45, r, r, outline=(150, 230, 255, 200), width=6)
    else:                                                            # você mergulhando na beira da encosta
        _cat_corte(img, d, t, sup=H * 0.08)
        bal = math.sin(t * 2) * 12
        px = W * 0.3 + (0 if cena.get("pergunta") else W * 0.06 * _suave(u))     # a corrente puxando você pra beira
        _pessoa(d, px, H * _CAT_PLAT - 140 + bal, 300, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        for k in range(5):                                           # bolhas da respiração
            f = (t * 0.5 + k / 5) % 1
            _el(d, px + 20 + math.sin(f * 9) * 10, H * _CAT_PLAT - 440 - f * H * 0.15, 8 + 4 * f, 8 + 4 * f,
                outline=(220, 240, 255, 200), width=3)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.62, H * 0.3, "?", _f(int(160 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"cachoeira": _cachoeira})


# ---------------------------------------------------------------- relâmpago do Catatumbo (Lago de Maracaibo, Venezuela)
def _cat_raios(t, seed=0, freq=2.6):
    """Quais raios estão acesos agora: lista de (x, prog, seed). Cada um vive ~0,25 s; "freq" = raios por segundo."""
    out = []
    for k in range(int(t * freq) - 1, int(t * freq) + 1):
        if k < 0:
            continue
        ini = k / freq
        vida = t - ini
        if 0 <= vida < 0.42:
            rnd = random.Random(k * 31 + seed)
            out.append((W * (0.08 + 0.84 * rnd.random()), min(1.0, vida / 0.08), k * 31 + seed, rnd.random()))
    return out


def _maracaibo(img, d, t, horiz=None, raios=True, freq=2.6, palafitas=True):
    """Noite no Lago de Maracaibo: céu de tempestade, os Andes ao fundo, o lago escuro refletindo, casas de palafita
    e os raios caindo sem parar (a nuvem acende a cada clarão)."""
    horiz = H * 0.5 if horiz is None else horiz
    ativos = _cat_raios(t, freq=freq) if raios else []
    clarao = (0.5 + 0.5 * abs(math.sin(t * 40))) if ativos else 0.0
    dentro = max(0.0, math.sin(t * 7.3) * math.sin(t * 3.1)) if raios else 0.0     # clarões dentro da nuvem (céu rosado)
    c0 = tuple(int(v + 90 * clarao) for v in (10, 12, 30))
    c1 = tuple(int(v + 110 * clarao) for v in (40, 34, 70))
    img.paste(_gradiente([c0, c1], 0, int(horiz)), (0, 0))
    if dentro > 0.05:
        brilho = Image.new("RGBA", img.size, (0, 0, 0, 0))
        _el(ImageDraw.Draw(brilho), W * (0.3 + 0.4 * ((int(t * 1.7) * 37) % 10) / 10), horiz * 0.25, W * 0.45, horiz * 0.22,
            fill=(220, 140, 255, int(150 * dentro)))
        brilho = brilho.filter(ImageFilter.GaussianBlur(60))
        img.paste(brilho, (0, 0), brilho)
    _nuvens_tempestade(d, -40, horiz * 0.45, t, clarao * 0.7 + dentro * 0.35)
    for k in range(3):                                               # os Andes ao fundo (três camadas)
        rnd = random.Random(k + 13000)
        pts = [(x, horiz - 40 - 120 * (1 - k * 0.3) * (0.5 + 0.5 * math.sin(x * 0.006 + k * 2 + rnd.random())))
               for x in range(-20, W + 40, 40)]
        cor = tuple(int(v + 50 * clarao * (1 - k * 0.3)) for v in ((26, 22, 44), (20, 18, 34), (14, 14, 26))[k])
        d.polygon(pts + [(W + 40, horiz), (-20, horiz)], fill=cor)
    img.paste(_gradiente([tuple(int(v + 60 * clarao) for v in (24, 26, 52)), (6, 8, 20)], int(horiz), H), (0, int(horiz)))
    for k in range(20):                                              # reflexos no lago
        rnd = random.Random(k + 13100)
        y = horiz + 20 + rnd.random() * (H - horiz) * 0.7
        x = rnd.random() * W + math.sin(t * 1.5 + k) * 20
        d.line((x - 60, y, x + 60, y), fill=(120, 130, 200, int(30 + 120 * clarao)), width=3)
    for x, pr, sd, _ in ativos:                                      # os raios e o reflexo deles na água
        pts = _raio_pts(x + 80, horiz * 0.28, x, horiz - 30, sd, n=22, amp=40)
        _raio_desenha(d, pts, pr, t, sd, larg=7)
        if pr >= 1:
            d.line((x - 8, horiz + 10, x + 8, horiz + (H - horiz) * 0.35), fill=(200, 210, 255, 120), width=10)
    if palafitas:                                                    # casas de palafita (sobre estacas no lago)
        for k, (px, s) in enumerate([(W * 0.12, 90), (W * 0.82, 110), (W * 0.62, 70)]):
            base = horiz + 70 + k * 30
            for j in range(4):
                d.line((px - s * 0.4 + j * s * 0.27, base, px - s * 0.4 + j * s * 0.27, base + s * 0.6), fill=(30, 24, 22), width=6)
            d.rectangle((px - s * 0.5, base - s * 0.5, px + s * 0.5, base), fill=(70 + int(60 * clarao), 52 + int(40 * clarao), 44))
            d.polygon([(px - s * 0.6, base - s * 0.5), (px, base - s * 0.9), (px + s * 0.6, base - s * 0.5)], fill=(40, 30, 28))
            d.rectangle((px - s * 0.12, base - s * 0.32, px + s * 0.12, base - s * 0.1), fill=(255, 210, 120))
    return clarao


def _lago_mapa(d, t, p):
    """Mapa simples: o Mar do Caribe em cima, o golfo e o Lago de Maracaibo (bolsa de água), a foz do Catatumbo
    no sudoeste com o raio piscando."""
    d.rectangle((0, 0, W, H), fill=(120, 140, 90))
    d.polygon([(0, 0), (W, 0), (W, H * 0.22), (W * 0.62, H * 0.24), (W * 0.56, H * 0.3), (W * 0.44, H * 0.3), (W * 0.36, H * 0.24), (0, H * 0.26)],
              fill=(30, 90, 150))
    lago = [(W * 0.47, H * 0.3), (W * 0.53, H * 0.3), (W * 0.55, H * 0.36), (W * 0.7, H * 0.42), (W * 0.74, H * 0.55),
            (W * 0.66, H * 0.68), (W * 0.5, H * 0.72), (W * 0.34, H * 0.66), (W * 0.28, H * 0.52), (W * 0.36, H * 0.4), (W * 0.45, H * 0.36)]
    d.polygon([(x + 10, y + 12) for x, y in lago], fill=(70, 90, 60))
    d.polygon(lago, fill=(40, 110, 170), outline=(200, 230, 250))
    serra = [(x, H * (0.82 - 0.035 * abs(math.sin(x * 0.012)) - 0.02 * abs(math.sin(x * 0.031)))) for x in range(-20, W + 40, 20)]
    d.polygon(serra + [(W + 40, H * 0.88), (-20, H * 0.88)], fill=(104, 92, 70))      # os Andes ao sul
    d.line(serra, fill=(150, 136, 110), width=6)
    fx, fy = W * 0.36, H * 0.66                                      # foz do Catatumbo
    d.line((fx, fy, W * 0.12, H * 0.75), fill=(40, 110, 170), width=12)
    pul = 1 + 0.25 * math.sin(t * 6)
    _el(d, fx, fy, 50 * pul, 50 * pul, outline=p["acento"], width=10)
    if int(t * 5) % 2 == 0:
        d.polygon([(fx + 10, fy - 70), (fx - 20, fy), (fx + 4, fy), (fx - 10, fy + 60), (fx + 30, fy - 10), (fx + 6, fy - 10)], fill=(255, 240, 120))
    _centro_texto(d, W * 0.5, H * 0.12, "MAR DO CARIBE", _f(54), (220, 240, 255))
    _centro_texto(d, W * 0.53, H * 0.52, "LAGO DE", _f(48), (255, 255, 255))
    _centro_texto(d, W * 0.53, H * 0.555, "MARACAIBO", _f(48), (255, 255, 255))
    _centro_texto(d, W * 0.5, H * 0.92, "VENEZUELA", _f(62), (250, 230, 160))


def _catatumbo(img, cena, t, dur, n, p):
    """O relâmpago do Catatumbo, o lugar com mais raios do mundo (Lago de Maracaibo, Venezuela). Sem modo: você na
    casa de palafita de noite e os raios caindo no lago ("pergunta"). Modos: "mapa" (o lago e a foz do Catatumbo),
    "noites" (o calendário de 365 dias acendendo até "ate"), "horas" (o relógio girando até 9 horas), "minuto" (o
    cronômetro de 1 minuto e os raios contando até "ate"), "km2" (o quadrado de 1 km² levando raio até "ate"),
    "compara" (Catatumbo x o antigo recordista no Congo), "montanhas" (o lago cercado de montanhas; "ventos": o
    vento quente do mar e o ar frio dos Andes se encontrando), "nuvem" (a nuvem de tempestade crescendo), "farol" (o
    barco de pesca guiado pelos clarões), "apagou" (o céu sem raio e, depois, eles voltando). "medida" e "rotulo"."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "mapa":
        _lago_mapa(d, t, p)
    elif modo == "noites":
        _maracaibo(img, d, t, horiz=H * 0.82, palafitas=False, freq=1.5)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((0, H * 0.14, W, H * 0.7), fill=(6, 10, 30, 200))
        tot = int(cena.get("ate", 300))
        acesas = int(tot * _suave(u / 0.8))
        cols = 19
        cw = W * 0.86 / cols
        for k in range(365):
            x, y = W * 0.07 + (k % cols) * cw, H * 0.24 + (k // cols) * cw
            on = k < acesas
            d.rounded_rectangle((x + 3, y + 3, x + cw - 3, y + cw - 3), radius=6, fill=(255, 214, 60) if on else (50, 60, 90))
        _centro_texto(d, W * 0.5, H * 0.19, f"{acesas} NOITES COM RAIOS", _f(58), p["acento"])
    elif modo == "horas":
        _maracaibo(img, d, t, horiz=H * 0.7, palafitas=False)
        d = ImageDraw.Draw(img, "RGBA")
        cx, cy, r = W * 0.5, H * 0.36, 230
        _el(d, cx, cy, r + 14, r + 14, fill=(6, 10, 30, 220))
        _el(d, cx, cy, r, r, fill=(240, 240, 250))
        g = _suave(u / 0.8) * 9                                      # 9 horas: das 9 da noite... (só o arco)
        d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + g * 30, fill=(255, 214, 60))
        for k in range(12):
            a = math.radians(k * 30 - 90)
            d.line((cx + math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85, cx + math.cos(a) * r * 0.97, cy + math.sin(a) * r * 0.97), fill=(30, 30, 40), width=8)
        a = math.radians(-90 + g * 30)
        d.line((cx, cy, cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8), fill=(30, 30, 40), width=14)
        _el(d, cx, cy, 18, 18, fill=(30, 30, 40))
    elif modo == "minuto":
        _maracaibo(img, d, t, freq=4.0, palafitas=False)
        d = ImageDraw.Draw(img, "RGBA")
        tot = int(cena.get("ate", 28))
        cont = int(round(tot * _suave(u / 0.85)))
        d.rounded_rectangle((W * 0.18, H * 0.56, W * 0.82, H * 0.7), radius=30, fill=(6, 10, 30, 220))
        _centro_texto(d, W * 0.5, H * 0.63, f"{cont} RAIOS EM 1 MIN", _f(64), p["acento"])
    elif modo == "km2":
        img.paste(_gradiente([(10, 12, 34), (24, 22, 56)]), (0, 0))
        _nuvens_tempestade(d, -40, H * 0.16, t, 0.3)
        x0, y0, s = W * 0.14, H * 0.24, W * 0.72
        d.polygon([(x0, y0 + s * 0.5), (x0 + s * 0.5, y0 + s * 0.2), (x0 + s, y0 + s * 0.5), (x0 + s * 0.5, y0 + s * 0.8)],
                  fill=(30, 50, 90), outline=(255, 214, 60))
        tot = int(cena.get("ate", 250))
        cont = int(tot * _suave(u / 0.85))
        for k in range(cont):                                        # cada raio deixa um pontinho aceso
            rnd = random.Random(k + 13200)
            a_, b_ = rnd.random(), rnd.random()
            x = x0 + s * 0.5 * (a_ + b_)
            y = y0 + s * 0.5 + s * 0.3 * (b_ - a_)
            _el(d, x, y, 6, 4, fill=(255, 240, 140, 220))
        for x, pr, sd, _ in _cat_raios(t, freq=5):
            rnd = random.Random(sd)
            a_, b_ = rnd.random(), rnd.random()
            tx, ty = x0 + s * 0.5 * (a_ + b_), y0 + s * 0.5 + s * 0.3 * (b_ - a_)
            _raio_desenha(d, _raio_pts(tx + 40, H * 0.12, tx, ty, sd, n=16, amp=26), pr, t, sd, larg=6, galhos=False)
        _centro_texto(d, W * 0.5, y0 + s * 0.9, "1 KM²", _f(60), p["fig"])
        _centro_texto(d, W * 0.5, y0 + s * 0.9 + 80, f"{cont} RAIOS POR ANO", _f(58), p["acento"])
    elif modo == "compara":
        _maracaibo(img, d, t, horiz=H * 0.84, palafitas=False, freq=1.5)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((0, H * 0.14, W, H * 0.7), fill=(6, 10, 30, 210))
        itens = [("CONGO (ANTIGO RECORDE)", 158), ("CATATUMBO", 250)]
        y = H * 0.27
        for k, (nome, v) in enumerate(itens):
            cresce = _suave((t - k * 0.3) / max(0.2, dur * 0.5))
            w_ = W * 0.76 * v / 250 * cresce
            cor = p["acento"] if k else p["apagado"]
            d.text((W * 0.12, y), nome, font=_f(46), fill=p["fig"])
            d.rounded_rectangle((W * 0.12, y + 70, W * 0.12 + max(20, w_), y + 160), radius=20, fill=cor)
            d.text((W * 0.12 + 10, y + 175), f"{int(v * cresce)} POR KM²", font=_f(44, True), fill=cor)
            y += 330
    elif modo == "montanhas":
        img.paste(_gradiente([(20, 30, 70), (60, 60, 110)], 0, int(H * 0.6)), (0, 0))
        img.paste(_gradiente([(30, 70, 120), (10, 30, 60)], int(H * 0.6), H), (0, int(H * 0.6)))
        for lado in (-1, 1):                                         # serras dos dois lados (o "anfiteatro")
            x = W * 0.5 + lado * W * 0.5
            d.polygon([(x, H * 0.25), (x - lado * W * 0.38, H * 0.62), (x, H * 0.62)], fill=(70, 66, 80))
            d.polygon([(x, H * 0.25), (x - lado * W * 0.12, H * 0.33), (x - lado * W * 0.06, H * 0.33)], fill=(230, 230, 240))
        d.rectangle((0, H * 0.6, W, H * 0.66), fill=(40, 110, 170))
        _centro_texto(d, W * 0.5, H * 0.7, "LAGO", _f(54), (200, 230, 255))
        if cena.get("ventos"):
            g = _suave(u / 0.7)
            for k in range(3):                                       # vento quente do Caribe entrando pelo lago
                f = (t * 0.6 + k / 3) % 1
                x = W * (0.3 + 0.2 * f)
                y = H * (0.56 - 0.02 * k)
                _seta_simples(d, x - 120, y, x, y, (255, 150, 70), 14)
            for lado in (-1, 1):                                     # ar frio descendo dos Andes
                x0 = W * 0.5 + lado * W * 0.42
                x1 = W * 0.5 + lado * W * (0.42 - 0.3 * g)
                _seta_simples(d, x0, H * 0.32, x1, H * 0.5, (120, 200, 255), 14)
            if g > 0.6:
                k_ = _suave((g - 0.6) / 0.4)
                for j in range(6):
                    _el(d, W * 0.5 + (j - 2.5) * 70, H * 0.42 - j % 2 * 40, 120 * k_, 70 * k_, fill=(200, 200, 220, 200))
            _centro_texto(d, W * 0.3, H * 0.49, "QUENTE", _f(42), (255, 190, 140))
            _centro_texto(d, W * 0.5, H * 0.22, "FRIO DOS ANDES", _f(42), (190, 230, 255))
    elif modo == "nuvem":
        _maracaibo(img, d, t, horiz=H * 0.62, raios=u > 0.55, freq=3.5)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.6)                                          # a nuvem de tempestade crescendo (bigorna)
        cx, base = W * 0.5, H * 0.46
        for j in range(14):
            rnd = random.Random(j + 13300)
            y = base - g * H * 0.3 * (j / 13)
            _el(d, cx + (rnd.random() - 0.5) * 240, y, 160 + 60 * rnd.random(), 90, fill=(170, 170, 196, 230))
        if g > 0.7:
            d.polygon([(cx - 380, base - H * 0.3), (cx + 380, base - H * 0.3), (cx + 200, base - H * 0.26), (cx - 200, base - H * 0.26)],
                      fill=(180, 180, 206, 230))
    elif modo == "farol":
        clar = _maracaibo(img, d, t, horiz=H * 0.48, palafitas=False, freq=2.0)
        d = ImageDraw.Draw(img, "RGBA")
        _barco(d, W * 0.4 + math.sin(t * 0.6) * 20, H * 0.64, 160, t, gente=2, cor=(60, 130, 180))
        if clar > 0.1:
            d.polygon([(W * 0.4, H * 0.62), (W * 0.9, H * 0.44), (W * 0.95, H * 0.5)], fill=(255, 240, 180, int(60 * clar)))
    elif modo == "apagou":
        volta = u > 0.62
        _maracaibo(img, d, t, raios=volta, freq=3.0)
        d = ImageDraw.Draw(img, "RGBA")
        if not volta:
            _rotulo_caixa(d, H * 0.3, "JAN A ABR DE 2010: NADA", p)
        else:
            _rotulo_caixa(d, H * 0.3, "E ELES VOLTARAM!", p)
    else:                                                            # você na palafita e os raios caindo no lago
        _maracaibo(img, d, t, freq=3.2)
        d = ImageDraw.Draw(img, "RGBA")
        fase = (t % 0.8) / 0.8                                       # o raio grande caindo perto de você, sem parar
        if fase < 0.55:
            sd = int(t / 0.8) * 7 + 3
            bx = W * (0.78 if int(t / 0.8) % 2 else 0.2)
            pts = _raio_pts(bx + 60, H * 0.08, bx, H * 0.52, sd, n=30, amp=55)
            _raio_desenha(d, pts, min(1.0, fase / 0.12), t, sd, larg=13)
            if fase < 0.2:
                d.rectangle((0, 0, W, H), fill=(230, 210, 255, int(90 * (1 - fase / 0.2))))
        d.rectangle((W * 0.22, H * 0.66, W * 0.78, H * 0.69), fill=(70, 52, 44))   # a varanda da palafita
        for j in range(5):
            d.line((W * (0.25 + j * 0.12), H * 0.69, W * (0.25 + j * 0.12), H * 0.75), fill=(30, 24, 22), width=10)
        _pessoa(d, W * 0.5, H * 0.66, 380, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.74, H * 0.4, "?", _f(int(160 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"catatumbo": _catatumbo})


# ---------------------------------------------------------------- tubarão-da-Groenlândia (o vertebrado que vive mais)
def _mar_artico(img, d, t, gelo=True, fundo=False):
    """O mar gelado do Ártico por dentro: azul-acinzentado escuro, a placa de gelo rachada em cima com a luz
    passando pelas frestas, neve marinha caindo devagar e (opcional) o fundo de lama lá embaixo."""
    img.paste(_gradiente([(70, 120, 150), (26, 64, 96), (10, 30, 56), (4, 12, 28)]), (0, 0))
    if gelo:
        for k in range(5):                                           # luz entrando pelas rachaduras
            x = W * (0.1 + k * 0.21) + math.sin(t * 0.3 + k) * 20
            d.polygon([(x, H * 0.09), (x + 40, H * 0.09), (x + 220, H * 0.75), (x + 120, H * 0.75)], fill=(190, 230, 255, 16))
        pts = [(x, H * (0.075 + 0.012 * math.sin(x * 0.02) + 0.008 * math.sin(x * 0.051))) for x in range(-20, W + 40, 20)]
        d.polygon([(-20, 0), (W + 40, 0)] + pts[::-1], fill=(214, 232, 242))
        d.line(pts, fill=(160, 200, 225), width=6)
        for k in range(6):                                           # blocos de gelo boiando por baixo
            rnd = random.Random(k + 14000)
            x = rnd.random() * W
            y = H * (0.09 + 0.02 * rnd.random())
            _el(d, x, y, 60 + 60 * rnd.random(), 16, fill=(190, 220, 236, 200))
        for k in range(4):                                           # rachaduras escuras na placa
            x = W * (0.15 + k * 0.22)
            d.line((x, 0, x + 20, H * 0.04, x - 10, H * 0.07), fill=(120, 160, 190), width=4)
    for k in range(70):                                              # neve marinha
        rnd = random.Random(k + 14100)
        x = (rnd.random() * W + math.sin(t * 0.5 + k) * 10) % W
        y = (rnd.random() * H + t * 18 * (0.5 + rnd.random())) % H
        r = 2 + 2.5 * rnd.random()
        _el(d, x, y, r, r, fill=(225, 238, 250, 90))
    if fundo:
        pts = [(x, H * (0.9 + 0.015 * math.sin(x * 0.01))) for x in range(-20, W + 40, 40)]
        d.polygon(pts + [(W + 40, H), (-20, H)], fill=(30, 34, 36))


def _tubarao_bicho(d, x, y, comp, t=0.0, olha=1, cor=(82, 84, 88), olho_turvo=False):
    """Tubarão-da-Groenlândia de lado: corpo grosso e roliço, focinho curto e arredondado, duas dorsais pequenas
    lá atrás, nenhuma "barbatana de filme", cauda com o lobo de cima maior, olhinho pequeno e 5 fendas das
    brânquias. Nada rápido: a cauda balança devagar. "olha" 1 = cabeça para a direita."""
    n = 44
    sup, inf = [], []
    for k in range(n + 1):
        s = k / n                                                    # 0 = cauda, 1 = focinho
        px = x + olha * (s - 0.5) * comp
        onda = math.sin(t * 1.1 - s * 3.0) * comp * 0.02 * (1 - s) ** 2
        if s < 0.55:
            esp = comp * 0.1 * (0.18 + 0.82 * (s / 0.55) ** 0.9)
        else:                                                        # focinho curto e redondo
            q = (s - 0.55) / 0.45
            esp = comp * 0.1 * math.sqrt(max(0.0, 1 - q ** 6)) * (1 - 0.15 * q)
        esp = max(comp * 0.012, esp)
        sup.append((px, y + onda - esp * 0.85))
        inf.append((px, y + onda + esp * 0.85))
    clara = tuple(min(255, int(v * 1.28)) for v in cor)
    escura = tuple(int(v * 0.6) for v in cor)
    cx0, cy0 = sup[0][0], (sup[0][1] + inf[0][1]) / 2                # cauda: lobo de cima maior
    bat = math.sin(t * 1.1) * comp * 0.04
    d.polygon([(cx0 + olha * comp * 0.02, cy0 - comp * 0.01), (cx0 - olha * comp * 0.1, cy0 - comp * 0.13 + bat),
               (cx0 - olha * comp * 0.08, cy0 - comp * 0.09 + bat), (cx0, cy0 + comp * 0.01)], fill=escura)
    d.polygon([(cx0 + olha * comp * 0.02, cy0), (cx0 - olha * comp * 0.06, cy0 + comp * 0.08 + bat * 0.6),
               (cx0 - olha * comp * 0.03, cy0 + comp * 0.05 + bat * 0.6)], fill=escura)
    for i, (dh, dw) in ((int(n * 0.42), (0.06, 0.05)), (int(n * 0.24), (0.045, 0.04))):   # duas dorsais pequenas
        d.polygon([(sup[i][0] + olha * comp * 0.02, sup[i][1] + 4), (sup[i][0] - olha * comp * dw * 0.4, sup[i][1] - comp * dh),
                   (sup[i][0] - olha * comp * dw, sup[i][1] + 4)], fill=escura)
    d.polygon(sup + inf[::-1], fill=cor)
    meio = [(p_[0], p_[1] - (p_[1] - s_[1]) * 0.3) for p_, s_ in zip(inf, sup)]          # barriga um pouco mais clara
    d.polygon(inf[::-1] + meio, fill=tuple(int(v * 1.1) for v in cor))
    d.line(sup[4:-2], fill=clara, width=max(3, int(comp * 0.006)))                       # brilho do dorso
    for k in range(40):                                              # pintinhas e manchas (pele áspera)
        rnd = random.Random(k + 14200)
        i = int((0.1 + 0.85 * rnd.random()) * n)
        mx = sup[i][0]
        my = sup[i][1] + (inf[i][1] - sup[i][1]) * (0.12 + 0.6 * rnd.random())
        _el(d, mx, my, comp * 0.006, comp * 0.004, fill=(50, 50, 54, 120) if k % 2 else (130, 130, 136, 90))
    i = int(n * 0.6)                                                 # peitoral
    fx, fy = inf[i][0], inf[i][1] - comp * 0.01
    bal = math.sin(t * 0.9) * comp * 0.015
    d.polygon([(fx, fy), (fx - olha * comp * 0.09, fy + comp * 0.06 + bal), (fx - olha * comp * 0.05, fy + comp * 0.065 + bal),
               (fx + olha * comp * 0.03, fy)], fill=escura)
    for k in range(5):                                               # fendas das brânquias
        i = int(n * (0.7 + k * 0.025))
        gx = sup[i][0]
        d.line((gx, sup[i][1] + (inf[i][1] - sup[i][1]) * 0.35, gx - olha * comp * 0.005, sup[i][1] + (inf[i][1] - sup[i][1]) * 0.7),
               fill=escura, width=max(2, int(comp * 0.004)))
    i = int(n * 0.9)                                                 # olho pequeno
    ox, oy = sup[i][0], sup[i][1] + (inf[i][1] - sup[i][1]) * 0.38
    ro = comp * 0.011
    _el(d, ox, oy, ro, ro, fill=(160, 190, 190) if olho_turvo else (20, 26, 30))
    if not olho_turvo:
        _el(d, ox + olha * ro * 0.3, oy - ro * 0.3, ro * 0.35, ro * 0.35, fill=(220, 240, 240))
    j = int(n * 0.97)                                                # boca embaixo do focinho
    d.arc((sup[j][0] - olha * comp * 0.07 - comp * 0.035, inf[j][1] - comp * 0.035, sup[j][0] - olha * comp * 0.07 + comp * 0.035, inf[j][1] + comp * 0.005),
          10, 170, fill=escura, width=max(3, int(comp * 0.005)))
    return ox, oy


def _groenlandia_mapa(d, t, p):
    """Mapa do Atlântico Norte e do Ártico: a Groenlândia branca no meio, a Islândia, a Noruega à direita e o
    ponto pulsando na água fria onde o tubarão vive."""
    d.rectangle((0, 0, W, H), fill=(26, 74, 120))
    for k in range(10):                                              # gelo do Ártico no topo
        d.rectangle((0, k * H * 0.012, W, (k + 1) * H * 0.012), fill=(230 - k * 6, 240 - k * 4, 248))
    gr = [(W * 0.18, H * 0.12), (W * 0.5, H * 0.1), (W * 0.6, H * 0.18), (W * 0.56, H * 0.3), (W * 0.5, H * 0.42),
          (W * 0.42, H * 0.52), (W * 0.36, H * 0.48), (W * 0.3, H * 0.36), (W * 0.2, H * 0.26)]
    d.polygon([(x + 10, y + 12) for x, y in gr], fill=(16, 50, 84))
    d.polygon(gr, fill=(240, 246, 250), outline=(180, 210, 230))
    _el(d, W * 0.7, H * 0.5, 70, 40, fill=(140, 160, 120))           # Islândia
    d.polygon([(W * 0.86, H * 0.2), (W, H * 0.16), (W, H * 0.6), (W * 0.9, H * 0.58), (W * 0.84, H * 0.4)], fill=(130, 150, 110))
    pul = 1 + 0.25 * math.sin(t * 5)
    for (px, py) in ((W * 0.66, H * 0.32), (W * 0.3, H * 0.6)):
        _el(d, px, py, 46 * pul, 46 * pul, outline=p["acento"], width=10)
        _el(d, px, py, 14, 14, fill=p["acento"])
    _centro_texto(d, W * 0.4, H * 0.28, "GROENLÂNDIA", _f(50), (30, 60, 90))
    _centro_texto(d, W * 0.72, H * 0.56, "ISLÂNDIA", _f(38), (230, 240, 230))
    _centro_texto(d, W * 0.5, H * 0.68, "ATLÂNTICO NORTE", _f(54), (200, 230, 255))
    _centro_texto(d, W * 0.5, H * 0.04 + 30, "ÁRTICO", _f(54), (40, 70, 110))


def _tubarao(img, cena, t, dur, n, p):
    """O tubarão-da-Groenlândia, o vertebrado que vive mais. Sem modo: você mergulhando sob o gelo e o tubarão
    enorme passando devagar ("pergunta"). Modos: "mapa", "redes" (o barco com a rede e as fêmeas contando até
    "ate"), "olho" (close no olho com o miolo brilhando e o carbono), "idade" (o contador subindo até "ate" e a
    faixa "de"/"a"; "medida"), "regua" (a régua: menos de 1 cm por ano), "adulto" (as velas acendendo até "ate"),
    "compara" (a baleia de 211 anos x o tubarão de 272 a 512), "cego" (o olho turvo no escuro), "linha" (a linha do
    tempo desde 1750 com ele nadando), "recorde" (o troféu). "medida" e "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "mapa":
        _groenlandia_mapa(d, t, p)
    elif modo == "redes":
        img.paste(_gradiente([(150, 180, 205), (200, 214, 226)], 0, int(H * 0.2)), (0, 0))
        img.paste(_gradiente([(40, 90, 120), (8, 26, 50)], int(H * 0.2), H), (0, int(H * 0.2)))
        d = ImageDraw.Draw(img, "RGBA")
        _barco(d, W * 0.32 + math.sin(t * 0.6) * 10, H * 0.2, 210, t, gente=2, cor=(170, 60, 50))
        d.line((W * 0.42, H * 0.2, W * 0.62, H * 0.42), fill=(220, 220, 200), width=4)
        for i in range(9):                                           # a rede
            d.line((W * 0.5 + i * 30, H * 0.4, W * 0.48 + i * 34, H * 0.56), fill=(200, 200, 180, 160), width=3)
        for j in range(5):
            d.line((W * 0.5, H * 0.4 + j * 32, W * 0.78, H * 0.4 + j * 32 + 4), fill=(200, 200, 180, 160), width=3)
        tot = int(cena.get("ate", 28))
        cont = int(round(tot * _suave(u / 0.8)))
        for k in range(cont):                                        # cada fêmea vira um tubarãozinho na grade
            col, lin = k % 4, k // 4
            _tubarao_bicho(d, W * (0.16 + col * 0.22), H * (0.6 + lin * 0.017) - 0 * lin, 170, t + k, olha=1)
        d.rounded_rectangle((W * 0.25, H * 0.43, W * 0.75, H * 0.51), radius=24, fill=(8, 18, 46, 210))
        _centro_texto(d, W * 0.5, H * 0.47, f"{cont} FÊMEAS", _f(76), p["acento"])
    elif modo in ("olho", "cego"):
        _mar_artico(img, d, t, gelo=False)
        d = ImageDraw.Draw(img, "RGBA")
        comp = W * 2.6 * (1 + 0.2 * _suave(u))                       # close na cabeça: o olho fica em ~60% da largura
        ox, oy = _tubarao_bicho(d, W * 0.6 - 0.4 * comp, H * 0.4, comp, t, olha=1, olho_turvo=(modo == "cego"))
        dx = W * 0.6 - ox
        if abs(dx) > 4:                                              # acerta a posição pelo olho de verdade
            _mar_artico(img, d, t, gelo=False)
            d = ImageDraw.Draw(img, "RGBA")
            ox, oy = _tubarao_bicho(d, W * 0.6 - 0.4 * comp + dx, H * 0.4, comp, t, olha=1, olho_turvo=(modo == "cego"))
        if modo == "olho":
            g = _suave(u / 0.6)
            for k in range(5, 0, -1):
                _el(d, ox, oy, 40 + k * 22 * g, 40 + k * 22 * g, fill=(255, 214, 60, 22))
            _el(d, ox, oy, 26, 26, fill=(255, 226, 120, int(255 * g)))
            for k in range(6):                                       # átomos de carbono girando
                a = t * 1.5 + k * math.pi / 3
                ax_, ay_ = ox + math.cos(a) * 190, oy + math.sin(a) * 120
                _el(d, ax_, ay_, 26, 26, fill=(60, 60, 70, int(230 * g)), outline=(255, 214, 60, int(230 * g)), width=4)
                _centro_texto(d, ax_, ay_, "C", _f(28, True), (255, 255, 255))
            _centro_texto(d, W * 0.5, H * 0.62, "CARBONO-14", _f(64), p["acento"])
        else:
            d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(120 * _suave(u / 0.5))))
            _el(d, ox, oy, 120, 120, outline=(255, 255, 255, 160), width=6)
            _centro_texto(d, W * 0.5, H * 0.62, "QUASE CEGO", _f(70), p["acento"])
    elif modo == "idade":
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        comp = W * 0.95
        _tubarao_bicho(d, W * 0.5, H * 0.3, comp, t, olha=1)
        ab = _suave(u / 0.5)
        yr = H * 0.4
        meia = comp / 2 * ab
        d.line((W / 2 - meia, yr, W / 2 + meia, yr), fill=p["acento"], width=10)
        for s_ in (-1, 1):
            d.line((W / 2 + s_ * meia, yr - 26, W / 2 + s_ * meia, yr + 26), fill=p["acento"], width=10)
        de, ate = int(cena.get("de", 272)), int(cena.get("ate", 512))
        cont = int(de * _suave(u / 0.55))
        d.rounded_rectangle((W * 0.12, H * 0.47, W * 0.88, H * 0.66), radius=30, fill=(8, 18, 46, 215))
        _centro_texto(d, W * 0.5, H * 0.53, f"{cont} ANOS", _f(110), p["acento"])
        if u > 0.6:
            _centro_texto(d, W * 0.5, H * 0.61, f"A {ate} ANOS", _f(64), p["fig"])
    elif modo == "regua":
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        x0, x1, y = W * 0.1, W * 0.9, H * 0.52
        d.rounded_rectangle((x0, y - 50, x1, y + 50), radius=12, fill=(240, 214, 120))
        for k in range(41):
            xx = x0 + (x1 - x0) * k / 40
            d.line((xx, y - 50, xx, y - (10 if k % 10 else 30)), fill=(60, 50, 30), width=4 if k % 10 else 6)
        g = _suave(u / 0.85)
        _tubarao_bicho(d, x0 + W * 0.22 + 0.4 * g * (x1 - x0) / 40, H * 0.36, W * 0.62, t, olha=1)
        _seta_simples(d, x1 - 140, y + 100, x1 - 140 + 60 * g + 1, y + 100, p["acento"], 12)
        _centro_texto(d, W * 0.5, H * 0.64, "MENOS DE 1 CM POR ANO", _f(62), p["acento"])
    elif modo == "adulto":
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        tot = int(cena.get("ate", 150))
        acesas = int(tot * _suave(u / 0.8))
        cols = 15
        cw = W * 0.84 / cols
        for k in range(tot):                                         # 150 velinhas acendendo, uma por ano
            x, y = W * 0.08 + (k % cols) * cw + cw / 2, H * 0.19 + (k // cols) * H * 0.037
            d.rectangle((x - 6, y, x + 6, y + cw * 0.55), fill=(240, 240, 250) if k < acesas else (90, 100, 120))
            if k < acesas:
                fl = 1 + 0.2 * math.sin(t * 9 + k)
                _el(d, x, y - 10, 8 * fl, 14 * fl, fill=(255, 190, 60))
        d.rounded_rectangle((W * 0.2, H * 0.6, W * 0.8, H * 0.69), radius=24, fill=(8, 18, 46, 215))
        _centro_texto(d, W * 0.5, H * 0.645, f"{acesas} ANOS", _f(84), p["acento"])
    elif modo == "compara":
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle((0, H * 0.14, W, H * 0.7), fill=(6, 10, 30, 200))
        y = H * 0.22
        esc = W * 0.74 / 512
        for k, (nome, v, v2) in enumerate((("BALEIA (RECORDE ANTIGO)", 211, None), ("TUBARÃO-DA-GROENLÂNDIA", 272, 512))):
            cresce = _suave((t - k * 0.4) / max(0.2, dur * 0.5))
            cor = p["acento"] if k else p["apagado"]
            d.text((W * 0.12, y), nome, font=_f(44), fill=p["fig"])
            d.rounded_rectangle((W * 0.12, y + 70, W * 0.12 + max(20, v * esc * cresce), y + 160), radius=20, fill=cor)
            txt = f"{int(v * cresce)} ANOS"
            if v2 and cresce > 0.95:
                for j in range(int((v2 - v) * esc / 30)):                # o resto da faixa, tracejado: até 512
                    xx = W * 0.12 + v * esc + j * 30
                    d.rectangle((xx + 6, y + 100, xx + 22, y + 130), fill=cor)
                txt = f"{v} A {v2} ANOS"
            d.text((W * 0.12 + 10, y + 175), txt, font=_f(56), fill=cor)
            y += 360
    elif modo == "linha":
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        x0, x1, y = W * 0.1, W * 0.86, H * 0.56
        g = _suave(u / 0.85)
        d.line((x0, y, x1, y), fill=(200, 220, 240), width=8)
        for k, (ano, f) in enumerate((("1750", 0.0), ("1850", 0.37), ("1950", 0.74), ("HOJE", 1.0))):
            xx = x0 + (x1 - x0) * f
            d.line((xx, y - 22, xx, y + 22), fill=(200, 220, 240), width=8)
            _centro_texto(d, xx, y + 60, ano, _f(44), p["fig"] if ano != "1750" else p["acento"])
        _tubarao_bicho(d, min(W * 0.74, x0 + W * 0.2 + (x1 - x0) * g), y - 130, W * 0.46, t, olha=1)
        d.line((x0, y, x0 + (x1 - x0) * g, y), fill=p["acento"], width=12)
        _centro_texto(d, W * 0.5, H * 0.67, "NASCEU ANTES DE 1750", _f(62), p["acento"])
    elif modo == "recorde":
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        _tubarao_bicho(d, W * 0.5, H * 0.28, W * 0.9, t, olha=-1)
        s = 1 + 0.05 * math.sin(t * 3)
        cx, cy = W * 0.5, H * 0.5
        _el(d, cx, cy, 120 * s, 120 * s, fill=(255, 196, 36), outline=(200, 140, 20), width=10)
        _el(d, cx, cy, 80 * s, 80 * s, fill=(255, 222, 110))
        _centro_texto(d, cx, cy, "1º", _f(90, True), (120, 80, 10))
        d.polygon([(cx - 90, cy + 90), (cx - 40, cy + 110), (cx - 70, cy + 230), (cx - 120, cy + 200)], fill=(40, 120, 200))
        d.polygon([(cx + 90, cy + 90), (cx + 40, cy + 110), (cx + 70, cy + 230), (cx + 120, cy + 200)], fill=(40, 120, 200))
        _centro_texto(d, W * 0.5, H * 0.68, "O VERTEBRADO QUE VIVE MAIS", _f(56), p["acento"])
    else:                                                            # você mergulhando sob o gelo e ele passando
        _mar_artico(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        passa = _suave(u)
        _tubarao_bicho(d, W * 1.0 - W * 0.55 * passa, H * 0.36, W * 1.7, t, olha=-1)
        bal = math.sin(t * 2) * 12
        _pessoa(d, W * 0.5, H * 0.72 + bal, 330, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        for k in range(5):                                           # bolhas da respiração
            f = (t * 0.5 + k / 5) % 1
            _el(d, W * 0.52 + math.sin(f * 9) * 10, H * 0.6 - f * H * 0.2, 8 + 4 * f, 8 + 4 * f, outline=(220, 240, 255, 200), width=3)
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.74, H * 0.56, "?", _f(int(160 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"tubarao": _tubarao})


# ---------------------------------------------------------------- Son Doong (Vietnã), a maior caverna do mundo
def _arvore_selva(d, x, chao, alt, t=0.0, seed=0, luz=1.0):
    """Árvore de selva: tronco alto e fino com raízes e a copa em bolos de folha (claros do lado da luz)."""
    rnd = random.Random(seed + 15000)
    d.polygon([(x - alt * 0.05, chao), (x - alt * 0.02, chao - alt * 0.7), (x + alt * 0.02, chao - alt * 0.7), (x + alt * 0.05, chao)], fill=(70, 56, 40))
    for k in range(7):                                               # copa
        a = rnd.uniform(0, math.tau)
        cx, cy = x + math.cos(a) * alt * 0.18, chao - alt * (0.78 + 0.12 * math.sin(a)) + math.sin(t * 0.8 + k) * 3
        r = alt * (0.12 + 0.08 * rnd.random())
        g = int(70 + 60 * luz * rnd.random())
        _el(d, cx, cy, r, r * 0.8, fill=(20, g + 30, 40))
        _el(d, cx - r * 0.25, cy - r * 0.3, r * 0.45, r * 0.35, fill=(60, min(255, g + 90), 70, int(160 * luz)))


def _caverna_salao(img, d, t, luz=True, selva=True, nuvem=0.0, rio=True, abertura=(0.6, 0.12)):
    """O salão gigante por dentro: a parede do fundo com textura de rocha, paredes laterais escuras emoldurando, a
    abertura no teto (dolina) com o céu e as plantas penduradas, o feixe de luz do sol desfocado descendo, a selva
    densa embaixo dele, estalagmites, o rio no chão e névoa ("nuvem" de 0 a 1). A parte fixa fica em cache."""
    k_ = ("son_doong", luz, selva, abertura)
    if k_ not in _cache:
        base = _gradiente([(58, 54, 48), (40, 38, 34), (26, 25, 23)]).copy().convert("RGB")
        db = ImageDraw.Draw(base, "RGBA")
        rnd = random.Random(15300)
        for k in range(260):                                         # textura da rocha do fundo
            x, y = rnd.random() * W, rnd.random() * H * 0.75
            r = 20 + 90 * rnd.random()
            c = rnd.choice([(80, 74, 64, 40), (20, 20, 18, 50), (100, 94, 80, 25)])
            _el(db, x, y, r, r * 0.6, fill=c)
        ax, ay = W * abertura[0], H * abertura[1]
        buraco = [(ax + math.cos(a) * 250 * (1 + 0.12 * math.sin(a * 5)), ay + math.sin(a) * 105 * (1 + 0.15 * math.cos(a * 3)))
                  for a in [j * math.tau / 40 for j in range(40)]]
        if luz:
            db.polygon(buraco, fill=(170, 215, 245))
            for k in range(26):                                      # plantas penduradas na borda do buraco
                a = k * math.tau / 26
                x0, y0 = ax + math.cos(a) * 240, ay + math.sin(a) * 100
                db.line((x0, y0, x0 + 6, y0 + 40 + 60 * rnd.random()), fill=(40, 120, 50), width=8)
                _el(db, x0, y0, 34, 18, fill=(50, 140, 60))
            feixe = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            df = ImageDraw.Draw(feixe)
            for k in range(6):
                w0, w1 = 230 - k * 25, 380 - k * 40
                df.polygon([(ax - w0, ay), (ax + w0, ay), (ax + w1 - 80, H * 0.74), (ax - w1 - 80, H * 0.74)], fill=(255, 244, 205, 22))
            feixe = feixe.filter(ImageFilter.GaussianBlur(30))
            base.paste(feixe, (0, 0), feixe)
            db = ImageDraw.Draw(base, "RGBA")
        else:
            db.polygon(buraco, fill=(30, 30, 30))
        for lado in (-1, 1):                                         # paredes laterais irregulares
            x0 = 0 if lado < 0 else W
            pts = [(x0, -10)]
            for j in range(18):
                y = H * j / 17
                pts.append((x0 - lado * (W * 0.1 + 60 * math.sin(j * 1.7 + lado) + 30 * math.sin(j * 3.1)), y))
            pts.append((x0, H + 10))
            db.polygon(pts, fill=(22, 21, 19))
            db.line(pts[1:-1], fill=(80, 74, 64), width=8)
        for x in range(0, W + 30, 36):                               # estalactites no teto
            if abs(x - ax) < 280:
                continue
            hh = 40 + 70 * abs(math.sin(x * 0.07))
            db.polygon([(x - 16, 0), (x + 16, 0), (x, hh)], fill=(30, 29, 26))
        if selva:                                                    # a selva densa embaixo da luz
            for k in range(16):
                x = ax - 80 + (k - 7.5) * 52 + math.sin(k * 2.1) * 20
                _arvore_selva(db, x, H * 0.735 + (k % 3) * 6, 300 + 90 * abs(math.sin(k * 1.3)), 0.0, k, 1.0 if luz else 0.3)
            for k in range(20):
                _el(db, ax - 80 + (k - 10) * 45, H * 0.725, 60, 30, fill=(30, 100 + (k % 3) * 20, 40))
        for k in range(7):                                           # estalagmites
            x = W * (0.06 + 0.15 * k) + rnd.uniform(-20, 20)
            if selva and abs(x - (ax - 80)) < 400:
                continue
            hh = 90 + rnd.random() * 160
            db.polygon([(x - 30, H * 0.74), (x - 7, H * 0.74 - hh), (x + 7, H * 0.74 - hh), (x + 30, H * 0.74)], fill=(140, 128, 104))
            db.line((x - 7, H * 0.74 - hh, x - 20, H * 0.74), fill=(170, 158, 130), width=5)
        db.rectangle((0, H * 0.73, W, H), fill=(48, 44, 38))
        _cache[k_] = base
    img.paste(_cache[k_], (0, 0))
    if rio:
        pts = [(x, H * (0.8 + 0.008 * math.sin(x * 0.02 + t))) for x in range(-20, W + 40, 30)]
        d.polygon(pts + [(W + 40, H * 0.88), (-20, H * 0.88)], fill=(40, 104, 112))
        for k in range(10):
            x = (k * 130 + t * 40) % (W + 100) - 50
            d.line((x, H * 0.83, x + 60, H * 0.83), fill=(150, 210, 210, 120), width=3)
    if nuvem > 0:                                                    # nuvem dentro da caverna
        for k in range(12):
            rnd = random.Random(k + 15200)
            x = (rnd.random() * W + t * 20) % (W + 400) - 200
            y = H * (0.24 + 0.22 * rnd.random())
            _el(d, x, y, 220 + 100 * rnd.random(), 60 + 30 * rnd.random(), fill=(230, 236, 240, int(70 * nuvem)))


def _vietna_mapa(d, t, p):
    """Mapa simples do Vietnã (o "S" comprido) com o Mar do Sul da China à direita e o ponto pulsando no centro-norte,
    no Parque Nacional Phong Nha-Ke Bang, perto da fronteira com o Laos."""
    d.rectangle((0, 0, W, H), fill=(30, 90, 150))
    d.polygon([(0, 0), (W * 0.5, 0), (W * 0.42, H * 0.2), (W * 0.36, H * 0.4), (W * 0.5, H * 0.6), (W * 0.4, H * 0.85), (0, H)],
              fill=(150, 160, 120))                                  # Laos e Camboja (o resto do continente)
    vn = [(W * 0.36, H * 0.06), (W * 0.62, H * 0.08), (W * 0.6, H * 0.2), (W * 0.48, H * 0.32), (W * 0.56, H * 0.44),
          (W * 0.66, H * 0.58), (W * 0.62, H * 0.72), (W * 0.48, H * 0.86), (W * 0.4, H * 0.84), (W * 0.48, H * 0.7),
          (W * 0.52, H * 0.58), (W * 0.42, H * 0.44), (W * 0.36, H * 0.32), (W * 0.42, H * 0.2), (W * 0.32, H * 0.12)]
    d.polygon([(x + 10, y + 12) for x, y in vn], fill=(20, 60, 100))
    d.polygon(vn, fill=(110, 170, 90), outline=(230, 240, 210))
    px, py = W * 0.45, H * 0.3
    pul = 1 + 0.25 * math.sin(t * 5)
    _el(d, px, py, 46 * pul, 46 * pul, outline=p["acento"], width=10)
    _el(d, px, py, 14, 14, fill=p["acento"])
    _centro_texto(d, W * 0.56, H * 0.5, "VIETNÃ", _f(64), (255, 255, 255))
    _centro_texto(d, W * 0.2, H * 0.36, "LAOS", _f(46), (60, 70, 50))
    _centro_texto(d, W * 0.82, H * 0.5, "MAR", _f(46), (200, 230, 255))


def _son_doong(img, cena, t, dur, n, p):
    """Son Doong, a maior caverna do mundo. Sem modo: você entrando no salão com a selva e a nuvem lá dentro
    ("pergunta"). Modos: "mapa", "entrada" (a boca na encosta da mata soltando névoa), "equipe" (3 lanternas no
    escuro), "altura" (a régua de 200 m com você minúsculo), "predio" (o prédio subindo até "ate" andares),
    "aviao" (o avião de passageiros atravessando o salão), "selva" (as árvores na luz; "medida"), "nuvem" (a nuvem
    se formando; "explica": o calor descendo, batendo no rio e subindo), "muralha" (o paredão de calcita de 90 m)."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "mapa":
        _vietna_mapa(d, t, p)
    elif modo == "entrada":
        img.paste(_gradiente([(150, 190, 210), (220, 230, 220)], 0, int(H * 0.4)), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        d.polygon([(0, H * 0.3), (W * 0.3, H * 0.18), (W * 0.7, H * 0.22), (W, H * 0.3), (W, H), (0, H)], fill=(40, 90, 50))
        for k in range(14):
            _arvore_selva(d, W * (k / 13), H * (0.3 + 0.05 * (k % 3)), 220, t, k + 30)
        _el(d, W * 0.5, H * 0.58, W * 0.3, H * 0.12, fill=(10, 10, 12))   # a boca escura da caverna
        for k in range(6):                                           # névoa saindo
            f = (t * 0.3 + k / 6) % 1
            _el(d, W * 0.5 + math.sin(k * 2 + t) * 60, H * 0.56 - f * H * 0.2, 160 + 100 * f, 50 + 20 * f, fill=(230, 236, 240, int(110 * (1 - f))))
        d.rectangle((0, H * 0.7, W, H), fill=(50, 80, 46))
        _pessoa(d, W * 0.16, H * 0.74, 220, p["fig"], t, "apontando", fundo=p["fundo"])
    elif modo == "equipe":
        img.paste(_gradiente([(6, 6, 8), (16, 16, 18)]), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        for k, x in enumerate((W * 0.25, W * 0.5, W * 0.75)):         # 3 lanternas varrendo o escuro
            a = math.sin(t * 0.9 + k * 1.7) * 0.5 - 1.57
            hx, hy = x, H * 0.5
            L = H * 0.5
            d.polygon([(hx, hy), (hx + math.cos(a - 0.18) * L, hy + math.sin(a - 0.18) * L), (hx + math.cos(a + 0.18) * L, hy + math.sin(a + 0.18) * L)],
                      fill=(255, 240, 190, 40))
            _el(d, hx + math.cos(a) * L, hy + math.sin(a) * L, 90, 60, fill=(140, 130, 110, 120))   # a rocha iluminada lá em cima
        d.rectangle((0, H * 0.7, W, H), fill=(30, 28, 26))
        for k, x in enumerate((W * 0.25, W * 0.5, W * 0.75)):
            _pessoa(d, x, H * 0.7, 230, p["fig"], t + k, "andando", fundo=p["fundo"])
    elif modo == "altura":
        _caverna_salao(img, d, t, nuvem=0.3)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.7)
        y0, y1 = H * 0.72, H * 0.72 - (H * 0.64) * g
        d.line((W * 0.2, y0, W * 0.2, y1), fill=p["acento"], width=12)
        for y in (y0, y1):
            d.line((W * 0.2 - 30, y, W * 0.2 + 30, y), fill=p["acento"], width=12)
        _pessoa(d, W * 0.3, H * 0.72, 40, p["fig"], t, "parado", fundo=p["fundo"])
        _centro_texto(d, W * 0.42, (y0 + y1) / 2, f"{int(200 * g)} M", _f(90), p["acento"])
    elif modo == "predio":
        _caverna_salao(img, d, t, selva=False)
        d = ImageDraw.Draw(img, "RGBA")
        tot = int(cena.get("ate", 40))
        andares = int(round(tot * _suave(u / 0.75)))
        ah = H * 0.6 / tot
        x0, x1 = W * 0.36, W * 0.64
        for k in range(andares):                                     # o prédio crescendo andar por andar
            y = H * 0.73 - (k + 1) * ah
            d.rectangle((x0, y, x1, y + ah - 2), fill=(150, 170, 190))
            for j in range(5):
                d.rectangle((x0 + 18 + j * 54, y + ah * 0.25, x0 + 46 + j * 54, y + ah * 0.75), fill=(255, 226, 130) if (j + k) % 3 else (60, 80, 100))
        d.rounded_rectangle((W * 0.66, H * 0.46, W * 0.96, H * 0.54), radius=20, fill=(8, 18, 46, 215))
        _centro_texto(d, W * 0.81, H * 0.5, f"{andares} ANDARES", _f(50), p["acento"])
    elif modo == "aviao":
        _caverna_salao(img, d, t, nuvem=0.2)
        d = ImageDraw.Draw(img, "RGBA")
        ax_ = -W * 0.5 + W * 1.6 * _suave(u)
        ay_ = H * 0.4
        comp = W * 0.9
        d.rounded_rectangle((ax_ - comp / 2, ay_ - 36, ax_ + comp / 2, ay_ + 36), radius=36, fill=(235, 238, 244))
        d.polygon([(ax_ + comp / 2 - 10, ay_ - 30), (ax_ + comp / 2 + 60, ay_), (ax_ + comp / 2 - 10, ay_ + 30)], fill=(235, 238, 244))
        d.polygon([(ax_ - 40, ay_), (ax_ + 110, ay_), (ax_ - 90, ay_ + 170)], fill=(200, 206, 216))
        d.polygon([(ax_ - comp / 2 + 10, ay_), (ax_ - comp / 2 + 90, ay_), (ax_ - comp / 2 + 20, ay_ - 120)], fill=(200, 206, 216))
        for k in range(12):
            d.ellipse((ax_ - comp * 0.35 + k * 50, ay_ - 14, ax_ - comp * 0.35 + k * 50 + 20, ay_ + 6), fill=(60, 90, 130))
    elif modo == "selva":
        _caverna_salao(img, d, t, nuvem=0.25, abertura=(0.5, 0.08))
        d = ImageDraw.Draw(img, "RGBA")
        _pessoa(d, W * 0.2, H * 0.74, 120, p["fig"], t, "apontando", fundo=p["fundo"])
    elif modo == "nuvem":
        _caverna_salao(img, d, t, nuvem=_suave(u / 0.7))
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("explica"):
            g = _suave(u / 0.8)
            for k in range(3):                                       # o calor de fora descendo pelo buraco
                f = (t * 0.5 + k / 3) % 1
                y = H * (0.1 + 0.55 * f)
                _seta_simples(d, W * 0.62 + (k - 1) * 70, y - 80, W * 0.62 + (k - 1) * 70, y, (255, 150, 70), 14)
            for k in range(4):                                       # o vapor subindo do rio
                f = (t * 0.6 + k / 4) % 1
                x = W * (0.25 + 0.17 * k)
                _el(d, x, H * 0.8 - f * H * 0.3, 30 + 40 * f, 20 + 20 * f, fill=(230, 240, 250, int(180 * (1 - f))))
            _centro_texto(d, W * 0.32, H * 0.2, "CALOR DE FORA", _f(48), (255, 190, 140))
            _centro_texto(d, W * 0.5, H * 0.68, "RIO", _f(48), (190, 230, 230))
    elif modo == "muralha":
        img.paste(_gradiente([(10, 10, 12), (26, 26, 26)]), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.7)
        topo = H * 0.72 - H * 0.55 * g
        pts = [(x, topo + 30 * math.sin(x * 0.02)) for x in range(-20, W + 40, 30)]
        d.polygon(pts + [(W + 40, H * 0.72), (-20, H * 0.72)], fill=(150, 138, 110))
        for k in range(18):                                          # escorridos de calcita
            x = W * k / 17
            d.line((x, topo + 40, x + 10, H * 0.72), fill=(120, 108, 84), width=12)
            d.line((x + 18, topo + 40, x + 22, H * 0.72), fill=(190, 176, 140), width=5)
        d.rectangle((0, H * 0.72, W, H), fill=(40, 38, 34))
        d.line((W * 0.5, topo, W * 0.5, H * 0.72), fill=(255, 120, 60), width=5)   # a corda
        _pessoa(d, W * 0.5, H * 0.72 - (H * 0.72 - topo) * 0.5 * g, 70, p["fig"], t, "parado", fundo=p["fundo"])
        yt = max(H * 0.2, topo - 80)
        d.rounded_rectangle((W * 0.3, yt - 70, W * 0.7, yt + 70), radius=24, fill=(8, 18, 46, 220))
        _centro_texto(d, W * 0.5, yt, f"{int(90 * g)} M", _f(90), p["acento"])
    else:                                                            # você entrando no salão gigante
        _caverna_salao(img, d, t, nuvem=0.6)
        d = ImageDraw.Draw(img, "RGBA")
        _pessoa(d, W * 0.32, H * 0.75, 260, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.52, H * 0.58, "?", _f(int(160 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.64, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"son_doong": _son_doong})


# ---------------------------------------------------------------- as pedras que andam (Racetrack Playa, Vale da Morte)
def _playa(img, d, t, chao=0.46, noite=False, agua=0.0, gelo=0.0, sol=True):
    """O lago seco: céu em degradê (noite com estrelas), montanhas escuras em 2 camadas com névoa, o chão de argila
    rachada em perspectiva (polígonos que encolhem até o horizonte) e, por cima, a lâmina d'água ("agua") e o gelo
    fino ("gelo"), os dois de 0 a 1. A parte fixa fica em cache."""
    hz = H * chao
    k_ = ("playa", round(chao, 3), noite)
    if k_ not in _cache:
        ceu = [(10, 14, 40), (30, 40, 90), (70, 70, 120)] if noite else [(90, 150, 220), (170, 205, 235), (250, 225, 190)]
        base = _gradiente(ceu, 0, int(hz) + 4).copy().convert("RGB")
        full = Image.new("RGB", (W, H), (0, 0, 0))
        full.paste(base, (0, 0))
        db = ImageDraw.Draw(full, "RGBA")
        if noite:
            for k in range(160):
                rnd = random.Random(k + 16100)
                x, y, r = rnd.random() * W, rnd.random() * hz * 0.9, 1.2 + rnd.random() * 2
                db.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, int(120 + 130 * rnd.random())))
        elif sol:
            _brilho_sol(db, W * 0.78, hz * 0.38, 60)
        for camada, (cor, alt, sem) in enumerate((((120, 110, 130) if not noite else (40, 40, 70), 0.20, 3), ((90, 72, 70) if not noite else (22, 22, 40), 0.12, 7))):
            pts = [(0, hz)]
            for j in range(26):
                x = W * j / 25
                pts.append((x, hz - H * alt * (0.55 + 0.45 * abs(math.sin(j * 0.9 + sem)) * (0.6 + 0.4 * math.sin(j * 0.37 + sem)))))
            pts.append((W, hz))
            db.polygon(pts, fill=cor)
            db.rectangle((0, hz - H * 0.03, W, hz), fill=cor[:3] + (0,))
        nev = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(nev).rectangle((0, hz - H * 0.04, W, hz + H * 0.01), fill=(255, 240, 225, 0 if noite else 90))
        nev = nev.filter(ImageFilter.GaussianBlur(25))
        full.paste(nev, (0, 0), nev)
        db = ImageDraw.Draw(full, "RGBA")
        chao_c = (196, 176, 146) if not noite else (70, 70, 92)
        for y in range(int(hz), H, 6):                                  # chão: mais escuro perto da câmera
            f = (y - hz) / (H - hz)
            c = tuple(int(v * (1.02 - 0.22 * f)) for v in chao_c)
            db.rectangle((0, y, W, y + 6), fill=c)
        rnd = random.Random(16200)
        for lin in range(26):                                           # rachaduras em perspectiva
            f0 = (lin / 26) ** 1.8
            y = hz + (H - hz) * f0
            esp = 30 + 260 * f0
            x = -rnd.random() * esp
            while x < W + esp:
                h_ = esp * 0.5
                pts = [(x, y), (x + esp * 0.5, y - h_ * 0.2), (x + esp, y + h_ * 0.05), (x + esp * 0.55, y + h_ * 0.5), (x, y + h_ * 0.45)]
                db.line(pts + [pts[0]], fill=(120, 100, 80, 120) if not noite else (30, 30, 50, 140), width=max(1, int(1 + 4 * f0)))
                x += esp * (0.9 + 0.2 * rnd.random())
        _cache[k_] = full
    img.paste(_cache[k_], (0, 0))
    if agua > 0:                                                        # lâmina d'água refletindo o céu
        cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dc = ImageDraw.Draw(cam)
        dc.rectangle((0, hz, W, H), fill=(120, 170, 220, int(130 * agua)) if not noite else (60, 80, 140, int(140 * agua)))
        for k in range(18):
            y = hz + (H - hz) * ((k + (t * 0.2) % 1) / 18) ** 1.6
            dc.line((0, y, W, y), fill=(255, 255, 255, int(40 * agua)), width=2)
        img.paste(cam, (0, 0), cam)
    if gelo > 0:                                                        # placa de gelo fino com brilho
        cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dc = ImageDraw.Draw(cam)
        dc.rectangle((0, hz, W, H), fill=(225, 240, 255, int(110 * gelo)))
        for k in range(10):
            x = (k * 170 + 40) % W
            dc.line((x, hz + 20, x + 260, H), fill=(255, 255, 255, int(90 * gelo)), width=6)
        img.paste(cam, (0, 0), cam)


def _pedra_playa(d, x, y, s, cor=(92, 84, 78), sombra=True):
    """Pedra arredondada e irregular (contorno com ruído) com volume: base escura, lado da luz mais claro,
    brilho pequeno no alto à esquerda e sombra baixa no chão para a direita."""
    if sombra:
        _el(d, x + s * 0.18, y - s * 0.01, s * 0.58, s * 0.09, fill=(50, 38, 28, 120))
    def contorno(esc, dx=0.0, dy=0.0):
        pts = []
        for k in range(33):
            a = math.pi + math.pi * k / 32
            r = esc * (1 + 0.07 * math.sin(a * 2 + 1) + 0.04 * math.sin(a * 3 + 0.5))
            pts.append((x + dx + math.cos(a) * s * 0.58 * r, y + dy + math.sin(a) * s * 0.52 * r))
        return pts
    escuro = tuple(max(0, c - 30) for c in cor)
    d.polygon(contorno(1.0), fill=escuro)
    d.polygon(contorno(0.82, -s * 0.06, -s * 0.03), fill=cor)
    d.polygon(contorno(0.5, -s * 0.16, -s * 0.12), fill=tuple(min(255, c + 30) for c in cor))
    rnd = random.Random(int(s) + 16900)
    for k in range(9):                                               # manchas e grãos da rocha
        a = math.pi + rnd.uniform(0.25, 2.9)
        rr = rnd.uniform(0.15, 0.75)
        px_, py_ = x + math.cos(a) * s * 0.5 * rr, y + math.sin(a) * s * 0.45 * rr
        _el(d, px_, py_, s * rnd.uniform(0.03, 0.07), s * rnd.uniform(0.02, 0.04), fill=tuple(max(0, c - 40) for c in cor) + (170,))
    d.line([(x + s * 0.1, y - s * 0.47), (x + s * 0.16, y - s * 0.3), (x + s * 0.12, y - s * 0.18), (x + s * 0.22, y - s * 0.05)],
           fill=tuple(max(0, c - 50) for c in cor), width=max(2, int(s * 0.015)))
    _el(d, x - s * 0.24, y - s * 0.36, s * 0.09, s * 0.05, fill=tuple(min(255, c + 80) for c in cor) + (200,))
    d.line((x - s * 0.58, y, x + s * 0.58, y), fill=(60, 48, 40), width=max(2, int(s * 0.02)))


def _rastro(d, x0, y0, x1, y1, w, cor=(150, 128, 100), curva=0.0, ate=1.0):
    """Sulco na argila: duas bordas claras e o fundo mais escuro, de (x0,y0) até a pedra (só "ate" de 0 a 1)."""
    pts = []
    for j in range(31):
        f = j / 30 * ate
        x = x0 + (x1 - x0) * f + math.sin(f * math.pi) * curva
        y = y0 + (y1 - y0) * f
        pts.append((x, y))
    if len(pts) > 1:
        d.line(pts, fill=(225, 205, 175), width=int(w * 1.5))
        d.line(pts, fill=cor, width=int(w))
    return pts[-1]


def _pedras(img, cena, t, dur, n, p):
    """As pedras que andam sozinhas (Racetrack Playa, Vale da Morte). Sem modo: você no lago seco e a pedra
    deslizando com o rastro atrás ("pergunta"). Modos: "mapa" (EUA com o ponto no Vale da Morte), "cima" (o lago visto
    de cima com vários rastros sendo desenhados), "rastro" (um rastro enorme sumindo no horizonte; "medida"),
    "ninguem" (a pedra parada e o olho/binóculo esperando), "teorias" (3 cartões riscados: furacão, redemoinho,
    limo), "gps" (pedra com o GPS piscando; "ate" = quantas), "espera" (o calendário passando e a pedra parada; "ate"
    anos), "data" (o calendário cai em 21 DEZ 2013), "lagoa" (corte de lado com a lâmina de 7 cm; "medida"), "gelo"
    (noite: a água vira placa fina; "medida"), "placas" (de dia o gelo racha e o vento empurra), "empurra" (a placa
    empurra a pedra e abre o sulco na lama; "medida")."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "mapa":
        d.rectangle((0, 0, W, H), fill=(30, 90, 150))
        eua = [(W * 0.05, H * 0.25), (W * 0.55, H * 0.22), (W * 0.98, H * 0.26), (W * 0.95, H * 0.42), (W * 0.86, H * 0.5),
               (W * 0.8, H * 0.62), (W * 0.62, H * 0.6), (W * 0.48, H * 0.66), (W * 0.36, H * 0.6), (W * 0.18, H * 0.56),
               (W * 0.08, H * 0.48), (W * 0.03, H * 0.36)]
        d.polygon([(x + 10, y + 12) for x, y in eua], fill=(20, 60, 100))
        d.polygon(eua, fill=(200, 180, 130), outline=(240, 235, 210))
        cal = [(W * 0.05, H * 0.27), (W * 0.2, H * 0.27), (W * 0.2, H * 0.37), (W * 0.32, H * 0.5), (W * 0.3, H * 0.55),
               (W * 0.18, H * 0.53), (W * 0.08, H * 0.46), (W * 0.035, H * 0.36)]
        d.polygon(cal, fill=(230, 205, 140), outline=(255, 250, 230))
        px, py = W * 0.22, H * 0.44
        pul = 1 + 0.25 * math.sin(t * 5)
        _el(d, px, py, 46 * pul, 46 * pul, outline=p["acento"], width=10)
        _el(d, px, py, 14, 14, fill=p["acento"])
        d.rounded_rectangle((W * 0.3, H * 0.4, W * 0.88, H * 0.48), radius=22, fill=(8, 18, 46, 220))
        _centro_texto(d, W * 0.59, H * 0.44, "VALE DA MORTE", _f(58), p["acento"])
        _centro_texto(d, W * 0.6, H * 0.32, "EUA", _f(80), (90, 70, 40))
    elif modo == "cima":
        d.rectangle((0, 0, W, H), fill=(204, 184, 152))
        rnd = random.Random(16300)
        for k in range(140):                                         # rachaduras vistas de cima
            x, y, s = rnd.random() * W, rnd.random() * H, 60 + 60 * rnd.random()
            d.polygon([(x, y), (x + s, y + s * 0.2), (x + s * 0.8, y + s), (x - s * 0.1, y + s * 0.8)], outline=(160, 138, 110), width=3)
        for k in range(6):
            rnd = random.Random(k + 16400)
            x0, y0 = W * rnd.uniform(0.1, 0.9), H * rnd.uniform(0.2, 0.7)
            ang = rnd.uniform(-0.6, 0.6) - math.pi / 2
            L = H * rnd.uniform(0.15, 0.3)
            g = _suave(u / 0.8 - k * 0.06)
            x1, y1 = x0 + math.cos(ang) * L, y0 + math.sin(ang) * L
            px, py = _rastro(d, x0, y0, x1, y1, 22, curva=rnd.uniform(-90, 90), ate=max(0.02, g))
            _el(d, px, py, 34, 28, fill=(80, 72, 66))
            _el(d, px - 8, py - 8, 16, 12, fill=(130, 120, 112))
    elif modo == "rastro":
        _playa(img, d, t, chao=0.4)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.75)
        hz = H * 0.4
        pts = []
        for j in range(40):                                          # o sulco vindo do horizonte até perto da câmera
            f = j / 39
            y = hz + 10 + (H * 0.72 - hz) * f ** 1.5
            x = W * 0.45 + math.sin(f * 2.6) * W * 0.12 * f
            pts.append((x, y, 3 + 30 * f ** 1.5))
        vis = pts[: max(2, int(len(pts) * g))]
        for (x0, y0, w0), (x1, y1, w1) in zip(vis, vis[1:]):
            d.line((x0, y0, x1, y1), fill=(230, 210, 180), width=int(w1 * 1.5))
            d.line((x0, y0, x1, y1), fill=(146, 124, 96), width=int(w1))
        x, y, w = vis[-1]
        _pedra_playa(d, x, y + w * 0.3, w * 4.2)
        _pessoa(d, W * 0.8, H * 0.76, 280, p["fig"], t, "apontando", fundo=p["fundo"])
    elif modo == "ninguem":
        _playa(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        _rastro(d, W * 0.1, H * 0.52, W * 0.5, H * 0.66, 30, curva=60)
        _pedra_playa(d, W * 0.5, H * 0.68, 230)
        _pessoa(d, W * 0.82, H * 0.74, 300, p["fig"], t, "segurando", fundo=p["fundo"])
        mx, my = _ESTILO.get("mao") or (W * 0.75, H * 0.62)
        d.rounded_rectangle((mx - 46, my - 30, mx + 46, my + 10), radius=12, fill=(30, 30, 36))   # binóculo na mão
        _el(d, mx - 24, my - 10, 18, 18, fill=(80, 140, 200))
        _el(d, mx + 24, my - 10, 18, 18, fill=(80, 140, 200))
        s = 1 + 0.08 * math.sin(t * 4)
        _centro_texto(d, W * 0.5, H * 0.3, "?", _f(int(190 * s)), p["acento"])
    elif modo == "teorias":
        _playa(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        itens = cena.get("itens") or ["FURACÃO", "REDEMOINHO", "LIMO"]
        for k, txt in enumerate(itens):
            ini = k * 0.22
            g = _suave((u - ini) / 0.15)
            if g <= 0:
                continue
            y = H * (0.2 + 0.14 * k)
            d.rounded_rectangle((W * 0.12, y - 70 * g, W * 0.88, y + 70 * g), radius=26, fill=(8, 18, 46, 225))
            _centro_texto(d, W * 0.5, y, txt, _f(int(80 * g) + 1), (255, 255, 255))
            if u > ini + 0.14:                                        # risco vermelho: nada batia
                f = _suave((u - ini - 0.14) / 0.1)
                d.line((W * 0.16, y + 40, W * 0.16 + W * 0.68 * f, y - 40), fill=(235, 50, 50), width=16)
        _pedra_playa(d, W * 0.5, H * 0.7, 200)
    elif modo == "gps":
        _playa(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        tot = int(cena.get("ate", 15))
        mostra = int(round(tot * _suave(u / 0.7)))
        for k in range(tot):
            rnd = random.Random(k + 16500)
            f = (k + 1) / (tot + 1)
            y = H * (0.5 + 0.2 * (rnd.random() ** 1.2))
            x = W * (0.06 + 0.88 * rnd.random())
            s = 40 + 120 * (y - H * 0.5) / (H * 0.2)
            _pedra_playa(d, x, y, s)
            if k < mostra:
                pisca = 0.5 + 0.5 * math.sin(t * 8 + k)
                _el(d, x, y - s * 0.75, 7 + s * 0.06, 7 + s * 0.06, fill=(60, 255, 120, int(120 + 135 * pisca)))
                _el(d, x, y - s * 0.75, 18 + s * 0.12, 18 + s * 0.12, outline=(60, 255, 120, int(160 * pisca)), width=3)
        d.rounded_rectangle((W * 0.22, H * 0.25, W * 0.78, H * 0.37), radius=26, fill=(8, 18, 46, 225))
        _centro_texto(d, W * 0.5, H * 0.31, f"{mostra} PEDRAS COM GPS", _f(60), p["acento"])
    elif modo == "espera":
        _playa(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        anos = int(cena.get("ate", 10))
        a = int(round(anos * _suave(u / 0.8)))
        _pedra_playa(d, W * 0.36, H * 0.7, 260)
        _pessoa(d, W * 0.8, H * 0.74, 260, p["fig"], t, "parado", fundo=p["fundo"])
        _calendario(d, W * 0.5, H * 0.3, 280, f"+{a}", t)
        _centro_texto(d, W * 0.5, H * 0.43, "ANOS PARADA", _f(64), (255, 255, 255))
    elif modo == "data":
        _playa(img, d, t, agua=0.4)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.4)
        x, y, w = W * 0.5, H * 0.32 - (1 - g) * 300, 360
        d.rounded_rectangle((x - w / 2, y - w * 0.6, x + w / 2, y + w * 0.6), radius=18, fill=(250, 248, 240), outline=(80, 70, 60), width=5)
        d.rectangle((x - w / 2, y - w * 0.6, x + w / 2, y - w * 0.3), fill=(220, 50, 50))
        _centro_texto(d, x, y - w * 0.45, "DEZ 2013", _f(56), (255, 255, 255))
        _centro_texto(d, x, y + w * 0.12, "21", _f(190), (40, 30, 30))
        f = (t * 0.25) % 1
        _rastro(d, W * 0.2, H * 0.62, W * (0.2 + 0.3 * _suave(u)), H * 0.68, 26, ate=1.0)
        _pedra_playa(d, W * (0.2 + 0.3 * _suave(u)), H * 0.69, 200)
    elif modo == "lagoa":                                             # corte de lado: lâmina d'água rasa
        img.paste(_gradiente([(90, 150, 220), (170, 205, 235), (240, 222, 195)], 0, int(H * 0.6)), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        d.polygon([(0, H * 0.6), (0, H * 0.48), (W * 0.2, H * 0.4), (W * 0.42, H * 0.47), (W * 0.66, H * 0.38), (W * 0.86, H * 0.45), (W, H * 0.42), (W, H * 0.6)],
                  fill=(120, 105, 125))
        d.rectangle((0, H * 0.6, W, H), fill=(150, 120, 90))
        for k in range(30):
            rnd = random.Random(k + 16600)
            _el(d, rnd.random() * W, H * (0.64 + 0.3 * rnd.random()), 30 + 30 * rnd.random(), 6, fill=(120, 96, 70))
        g = _suave(u / 0.6)
        nivel = H * 0.6 - 150 * g
        d.rectangle((0, nivel, W, H * 0.6), fill=(90, 150, 220, 170))
        for k in range(8):
            x = (k * 160 + t * 60) % (W + 100) - 50
            d.line((x, nivel + 6, x + 70, nivel + 6), fill=(230, 245, 255, 200), width=4)
        _pedra_playa(d, W * 0.4, H * 0.6, 420, sombra=False)
        x = W * 0.78
        d.line((x, nivel, x, H * 0.6), fill=p["acento"], width=10)
        for y in (nivel, H * 0.6):
            d.line((x - 30, y, x + 30, y), fill=p["acento"], width=10)
        d.rounded_rectangle((W * 0.62, H * 0.38, W * 0.94, H * 0.47), radius=22, fill=(8, 18, 46, 220))
        _centro_texto(d, W * 0.78, H * 0.425, f"{int(round(7 * g))} CM", _f(80), p["acento"])
    elif modo == "gelo":
        _playa(img, d, t, noite=True, agua=1.0, gelo=_suave(u / 0.7))
        d = ImageDraw.Draw(img, "RGBA")
        _el(d, W * 0.2, H * 0.14, 50, 50, fill=(240, 240, 225))
        _pedra_playa(d, W * 0.45, H * 0.66, 240, cor=(70, 66, 72))
        g = _suave((u - 0.3) / 0.4)
        if g > 0:                                                     # a lupa mostrando a espessura da placa
            lx, ly, lr = W * 0.7, H * 0.32, 170 * g
            _el(d, lx, ly, lr, lr, fill=(20, 30, 60, 235), outline=(255, 255, 255), width=10)
            d.rectangle((lx - lr * 0.8, ly - lr * 0.06, lx + lr * 0.8, ly + lr * 0.06), fill=(225, 245, 255))
            d.rectangle((lx - lr * 0.8, ly + lr * 0.06, lx + lr * 0.8, ly + lr * 0.5), fill=(70, 110, 190))
            d.line((lx + lr * 0.7, ly + lr * 0.7, lx + lr * 1.25, ly + lr * 1.25), fill=(255, 255, 255), width=16)
    elif modo == "placas":
        _playa(img, d, t, agua=0.9)
        d = ImageDraw.Draw(img, "RGBA")
        hz = H * 0.46
        for k in range(9):                                            # placas de gelo rachadas, à deriva
            rnd = random.Random(k + 16700)
            f = (k % 3) / 3 + 0.15
            y = hz + (H * 0.78 - hz) * (0.15 + 0.8 * (k // 3) / 2.5)
            esc = 0.4 + 0.6 * (y - hz) / (H * 0.32)
            x = W * (0.1 + 0.34 * (k % 3)) + t * 40 * esc + rnd.uniform(-30, 30)
            w, h_ = 260 * esc, 70 * esc
            pts = [(x - w / 2, y), (x - w * 0.2, y - h_ / 2), (x + w * 0.45, y - h_ * 0.4), (x + w / 2, y + h_ * 0.1), (x + w * 0.1, y + h_ / 2)]
            d.polygon(pts, fill=(230, 244, 255, 200), outline=(255, 255, 255), width=3)
        for k in range(5):                                            # o vento soprando
            f = (t * 0.9 + k / 5) % 1
            y = H * (0.18 + 0.06 * k)
            x = -200 + f * (W + 400)
            d.line((x, y, x + 180, y), fill=(255, 255, 255, int(200 * math.sin(math.pi * f))), width=8)
        d.rounded_rectangle((W * 0.08, H * 0.2, W * 0.92, H * 0.3), radius=26, fill=(8, 18, 46, 220))
        _seta_simples(d, W * 0.14, H * 0.25, W * 0.46, H * 0.25, (255, 255, 255), 14)
        _centro_texto(d, W * 0.7, H * 0.25, "VENTO", _f(70), p["acento"])
        _pedra_playa(d, W * 0.62, H * 0.7, 220)
    elif modo == "empurra":
        _playa(img, d, t, agua=0.8)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.85)
        px = W * (0.4 + 0.25 * g)
        _rastro(d, W * 0.12, H * 0.69, px, H * 0.69, 40, ate=1.0)
        _pedra_playa(d, px, H * 0.7, 280)
        x = px - 330                                                  # a placa de gelo encostada na pedra
        d.polygon([(x - 300, H * 0.72), (x - 200, H * 0.66), (x + 180, H * 0.655), (x + 190, H * 0.715), (x - 100, H * 0.735)],
                  fill=(230, 244, 255, 215), outline=(255, 255, 255), width=4)
        for k in range(3):
            _seta_simples(d, x - 260 + k * 40, H * (0.58 + 0.03 * k), x - 40 + k * 40, H * (0.58 + 0.03 * k), (255, 255, 255), 10)
    else:                                                             # você no lago seco e a pedra andando sozinha
        _playa(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.9)
        px = W * (0.3 + 0.16 * g)
        _rastro(d, -60, H * 0.6, px - 120, H * 0.71, 60, curva=-40, ate=1.0)
        for k in range(5):                                            # poeirinha saindo de trás da pedra andando
            f = (t * 1.2 + k / 5) % 1
            _el(d, px - 220 - f * 120, H * 0.7 - f * 60, 30 + 50 * f, 20 + 30 * f, fill=(230, 210, 180, int(150 * (1 - f))))
        _pedra_playa(d, px, H * 0.72, 420)
        _pessoa(d, W * 0.82, H * 0.77, 340, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.5, H * 0.32, "?", _f(int(170 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.2, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"pedras": _pedras})


# ---------------------------------------------------------------- a sonda que passou raspando no Sol (24/12/2024)
def _sol_real(R):
    """O Sol com volume: coroa em camadas, disco com escurecimento da borda, granulação, manchas e proeminências
    na borda. Sprite RGBA de 2,8R, calculado em no máximo R=420 e ampliado (cache)."""
    k_ = ("sol_real", int(R))
    if k_ in _cache:
        return _cache[k_]
    from .thumb_esfr import _ruido
    r = min(int(R), 420)
    S = int(r * 3.4)
    c = S / 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    dist = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / r
    mu = np.sqrt(np.clip(1 - dist ** 2, 0, 1))
    gran = _ruido(S, S, max(4, r // 30), 61)
    gran2 = _ruido(S, S, max(10, r // 6), 62)
    centro, borda = np.array([255, 246, 205], np.float32), np.array([236, 110, 24], np.float32)
    f = (mu ** 0.55)[..., None]
    cor = borda * (1 - f) + centro * f
    cor *= (0.86 + 0.18 * gran[..., None]) * (0.92 + 0.1 * gran2[..., None])
    rnd = random.Random(64)
    for _ in range(6):                                          # manchas solares
        a, rr = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.15, 0.7)
        mx, my = c + math.cos(a) * rr * r, c + math.sin(a) * rr * r
        m = np.exp(-(((xx - mx) ** 2 + (yy - my) ** 2) / (r * rnd.uniform(0.012, 0.03)) ** 2))
        cor *= (1 - 0.65 * m)[..., None]
    dentro = dist < 1
    coroa = np.exp(-np.clip(dist - 1, 0, None) * 4.0) * (dist >= 1) * np.clip((1.68 - dist) / 0.3, 0, 1)
    rgb = np.where(dentro[..., None], cor, np.array([255, 196, 90], np.float32) * coroa[..., None])
    alfa = np.where(dentro, 255, np.clip(coroa * 235, 0, 255))
    img = Image.fromarray(np.dstack([rgb.clip(0, 255), alfa]).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    for j in range(40):                                         # labaredas finas saindo da borda
        a = rnd.uniform(0, 2 * math.pi)
        L = r * rnd.uniform(0.03, 0.09)
        pts = [(c + math.cos(a + 0.01 * math.sin(q)) * (r + L * q / 6), c + math.sin(a + 0.01 * math.sin(q)) * (r + L * q / 6)) for q in range(7)]
        d.line(pts, fill=(255, 150, 60, 150), width=max(2, r // 70))
    img = img.filter(ImageFilter.GaussianBlur(max(1, r * 0.004)))
    if r != int(R):
        img = img.resize((int(R * 3.4), int(R * 3.4)), Image.BICUBIC)
    _cache[k_] = img
    return img


def _cola_sol(img, x, y, R, t):
    s = _sol_real(R)
    pul = 1 + 0.015 * math.sin(t * 2.3)
    if abs(pul - 1) > 0.004:
        sz = int(s.width * pul)
        s = s.resize((sz, sz), Image.BILINEAR)
    img.paste(s, (int(x - s.width / 2), int(y - s.height / 2)), s)


def _espaco_fundo(img, d, t, quente=0.0):
    img.paste(_gradiente([(4, 6, 20), (12, 14, 40), (30, 16, 30)] if quente else [(4, 6, 20), (10, 18, 46), (6, 10, 30)]), (0, 0))
    _estrelas(d, t, 120)


def _sonda_parker(d, x, y, s, t=0.0, quente=0.0, rastro=0.0):
    """A sonda solar: o escudo de calor (placa grossa, lado claro virado para o Sol, à esquerda), o corpo hexagonal
    na sombra dele, os painéis solares pequenos saindo nas pontas e a haste comprida para trás. "quente" (0 a 1)
    deixa a frente do escudo em brasa; "rastro" desenha as linhas de velocidade."""
    if rastro > 0:
        for k in range(9):
            yy = y + (k - 4) * s * 0.1
            L = s * (1.2 + 1.8 * rastro) * (1 - abs(k - 4) / 6)
            d.line((x + s * 0.4, yy, x + s * 0.4 + L, yy), fill=(255, 230, 170, int(150 * rastro * (1 - abs(k - 4) / 5))), width=max(2, int(s * 0.025)))
    if quente > 0:
        for k in range(6, 0, -1):
            rr = s * (0.25 + 0.12 * k)
            _el(d, x - s * 0.18, y, rr * 0.7, rr * 1.4, fill=(255, 110, 40, int(22 * quente)))
    d.line((x + s * 0.3, y, x + s * 1.45, y), fill=(170, 176, 190), width=max(3, int(s * 0.03)))         # haste
    _el(d, x + s * 1.45, y, s * 0.04, s * 0.04, fill=(220, 220, 230))
    for sg in (-1, 1):                                                                                  # painéis solares
        d.polygon([(x + s * 0.02, y + sg * s * 0.5), (x + s * 0.3, y + sg * s * 0.62), (x + s * 0.34, y + sg * s * 0.8),
                   (x + s * 0.06, y + sg * s * 0.68)], fill=(30, 50, 110), outline=(120, 150, 210))
    hexa = [(x + s * (0.05 + 0.3 * (1 + math.cos(a)) / 2), y + s * 0.34 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]
    d.polygon(hexa, fill=(150, 130, 80), outline=(90, 76, 46))                                            # corpo dourado
    d.polygon(hexa[:3] + [(x + s * 0.2, y)], fill=(185, 160, 100))
    d.rectangle((x + s * 0.1, y - s * 0.06, x + s * 0.26, y + s * 0.06), fill=(60, 60, 70))
    w_, h_ = s * 0.11, s * 0.56                                                                          # o escudo (de lado)
    d.ellipse((x - w_ * 1.1, y - h_, x + w_ * 0.4, y + h_), fill=(70, 70, 80))
    cf = (int(240 + 15 * quente), int(240 - 130 * quente), int(236 - 200 * quente))
    d.ellipse((x - w_ * 1.6, y - h_, x - w_ * 0.1, y + h_), fill=cf)
    d.ellipse((x - w_ * 1.3, y - h_ * 0.8, x - w_ * 0.6, y - h_ * 0.1), fill=(255, 255, 255, int(120 * (1 - quente))))


def _antena_terra(d, x, chao, s, t, sinal=None):
    """A antena parabólica grande no chão da Terra, à noite, apontada para o alto à esquerda."""
    d.polygon([(x - s * 0.2, chao), (x + s * 0.2, chao), (x + s * 0.06, chao - s * 0.5), (x - s * 0.06, chao - s * 0.5)], fill=(150, 156, 170))
    cx, cy = x - s * 0.05, chao - s * 0.62
    ang = math.radians(-40)
    def elipse(ra, rb, dx=0.0, dy=0.0):
        return [(cx + dx + math.cos(ang) * ra * math.cos(q) - math.sin(ang) * rb * math.sin(q),
                 cy + dy + math.sin(ang) * ra * math.cos(q) + math.cos(ang) * rb * math.sin(q)) for q in [k * math.pi / 24 for k in range(48)]]
    d.polygon(elipse(s * 0.56, s * 0.26, s * 0.03, s * 0.04), fill=(120, 126, 140))           # a parte de trás
    d.polygon(elipse(s * 0.55, s * 0.24), fill=(236, 239, 246))
    d.polygon(elipse(s * 0.42, s * 0.17, s * 0.02, s * 0.02), fill=(205, 210, 222))
    nx, ny = -math.sin(ang) * -1, math.cos(ang) * -1                                             # para fora da concha
    fx, fy = cx + nx * s * 0.42 - s * 0.12, cy + ny * s * 0.42 - s * 0.12
    for sg in (-1, 1):
        d.line((cx + sg * s * 0.25 * math.cos(ang), cy + sg * s * 0.25 * math.sin(ang), fx, fy), fill=(190, 196, 208), width=max(3, int(s * 0.012)))
    _el(d, fx, fy, s * 0.04, s * 0.04, fill=(255, 80, 60) if sinal is None else sinal)
    return fx, fy


def _parker(img, cena, t, dur, n, p):
    """A sonda que passou mais perto do Sol (24/12/2024). Sem modo: o Sol enorme à esquerda, a sonda passando rente
    com o rastro de velocidade e você flutuando com medo ("pergunta": você apontando e o "?"). Modos: "data" (o
    calendário cai em 24 DEZ 2024), "distancia" (a régua da superfície até a sonda; "medida"), "recorde" (as duas
    passagens: 2023 mais longe e 2024 mais perto, com o carimbo), "velocidade" (velocímetro contando até "ate"),
    "caca" (um caça e a sonda correndo; "x300"), "escudo" (o escudo em brasa e o termômetro até "ate" °C),
    "sombra" (atrás do escudo, a zona azul fresca com os instrumentos), "venus" (a sonda contornando Vênus, contador
    até "ate"), "silencio" (a antena na Terra sem sinal e os dias passando), "sinal" (o sinal chega e acende "OK")."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "data":
        _espaco_fundo(img, d, t, 1)
        _cola_sol(img, -W * 0.1, H * 0.62, W * 0.55, t)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.4)
        x, y, w = W * 0.6, H * 0.36 - (1 - g) * 320, 380
        d.rounded_rectangle((x - w / 2, y - w * 0.6, x + w / 2, y + w * 0.6), radius=18, fill=(250, 248, 240), outline=(80, 70, 60), width=5)
        d.rectangle((x - w / 2, y - w * 0.6, x + w / 2, y - w * 0.3), fill=(220, 50, 50))
        _centro_texto(d, x, y - w * 0.45, "DEZ 2024", _f(60), (255, 255, 255))
        _centro_texto(d, x, y + w * 0.12, "24", _f(200), (40, 30, 30))
        sx = W * (1.1 - 0.5 * _suave(u / 0.9))
        _sonda_parker(d, sx, H * 0.62, 170, t, quente=0.4, rastro=0.6)
    elif modo == "distancia":
        _espaco_fundo(img, d, t, 1)
        R = W * 0.9
        cx = -R * 0.62
        _cola_sol(img, cx, H * 0.5, R, t)
        d = ImageDraw.Draw(img, "RGBA")
        sup = cx + R                                                   # a borda do Sol na altura da sonda
        sx = W * 0.8
        _sonda_parker(d, sx, H * 0.5, 150, t, quente=0.8)
        g = _suave(u / 0.6)
        x1 = sup + 20 + (sx - 120 - sup - 20) * g
        d.line((sup + 20, H * 0.62, x1, H * 0.62), fill=p["acento"], width=10)
        d.line((sup + 20, H * 0.6, sup + 20, H * 0.64), fill=p["acento"], width=10)
        if g > 0.95:
            d.line((x1, H * 0.6, x1, H * 0.64), fill=p["acento"], width=10)
        _centro_texto(d, (sup + sx) / 2, H * 0.67, "DA SUPERFÍCIE ATÉ A SONDA", _f(44), (255, 255, 255))
    elif modo == "recorde":
        _espaco_fundo(img, d, t, 1)
        cx, cy = W * 0.32, H * 0.5
        _cola_sol(img, cx, cy, 90, t)
        d = ImageDraw.Draw(img, "RGBA")
        for k, (per, cor, ano) in enumerate(((260, (150, 170, 210), "2023"), (175, p["acento"], "2024"))):
            g = _suave((u - k * 0.3) / 0.3)
            if g <= 0:
                continue
            a_, b_ = W * 0.42, H * (0.2 - 0.03 * k)                    # órbita esticada com o Sol num foco: o ponto mais perto à esquerda
            ex = cx - per + a_
            for ang in range(0, int(360 * g), 5):
                aa = math.radians(180 + ang)
                x0, y0 = ex + math.cos(aa) * a_, cy + math.sin(aa) * b_
                _el(d, x0, y0, 5, 5, fill=cor + (230,))
            px = cx - per
            _el(d, px, cy, 15, 15, fill=cor)
            ly = cy + (180 if k == 0 else -180)
            d.rounded_rectangle((px - 90, ly - 40, px + 90, ly + 40), radius=18, fill=(8, 18, 46, 230))
            _centro_texto(d, px, ly, ano, _f(56), cor)
        _sonda_parker(d, cx - 175, cy, 60, t, quente=0.8)
        if u > 0.65:
            g = _suave((u - 0.65) / 0.15)
            s_ = 1.4 - 0.4 * g
            d.rounded_rectangle((W * 0.5 - 300 * s_, H * 0.24 - 70 * s_, W * 0.5 + 300 * s_, H * 0.24 + 70 * s_), radius=20,
                                outline=(235, 50, 50, int(255 * g)), width=12)
            _centro_texto(d, W * 0.5, H * 0.24, "RECORDE", _f(int(110 * s_)), (235, 50, 50, int(255 * g)))
    elif modo == "velocidade":
        _espaco_fundo(img, d, t, 1)
        _cola_sol(img, -W * 0.25, H * 0.3, W * 0.5, t)
        d = ImageDraw.Draw(img, "RGBA")
        cx, cy, r = W * 0.5, H * 0.5, 330
        _el(d, cx, cy, r + 26, r + 26, fill=(8, 18, 46, 235))
        d.arc((cx - r, cy - r, cx + r, cy + r), 150, 390, fill=(60, 80, 120), width=34)
        g = _suave(u / 0.75)
        d.arc((cx - r, cy - r, cx + r, cy + r), 150, 150 + 240 * g, fill=(255, 90, 50), width=34)
        a = math.radians(150 + 240 * g)
        d.line((cx, cy, cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82), fill=(255, 255, 255), width=14)
        _el(d, cx, cy, 30, 30, fill=(255, 255, 255))
        v = int(round(int(cena.get("ate", 692000)) * g / 1000.0)) * 1000
        _centro_texto(d, cx, cy + 150, f"{v:,}".replace(",", "."), _f(92), p["acento"])
        _centro_texto(d, cx, cy + 240, "KM/H", _f(56), (255, 255, 255))
        _sonda_parker(d, W * (1.2 - 1.5 * ((t * 0.6) % 1)), H * 0.2, 90, t, quente=0.5, rastro=1.0)
    elif modo == "caca":
        img.paste(_gradiente([(70, 120, 200), (150, 190, 235), (210, 225, 245)], 0, H), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(5):                                              # nuvens passando
            x = (W * 1.2 - (t * 160 + k * 300) % (W * 1.6))
            _el(d, x, H * (0.2 + 0.12 * k), 180, 50, fill=(255, 255, 255, 150))
        jx, jy = W * (0.55 - 0.06 * u), H * 0.58                        # o caça (silhueta genérica, sem marca)
        k_ = 1.8
        def P(pts):
            return [(jx + a * k_, jy + b * k_) for a, b in pts]
        for kk in range(6):                                               # rastro do motor
            d.line((jx + 160 * k_ + kk * 30, jy, jx + 160 * k_ + kk * 30 + 26, jy), fill=(255, 255, 255, 140 - kk * 20), width=10)
        d.polygon(P([(-150, 0), (120, -14), (160, 0), (120, 14)]), fill=(110, 118, 130))
        d.polygon(P([(-10, -6), (60, -90), (90, -90), (50, 0)]), fill=(95, 102, 114))
        d.polygon(P([(-10, 6), (60, 90), (90, 90), (50, 0)]), fill=(80, 86, 98))
        d.polygon(P([(110, -10), (150, -60), (165, -60), (150, 0)]), fill=(95, 102, 114))
        d.polygon(P([(-150, 0), (-100, -8), (-100, 8)]), fill=(140, 148, 160))
        _el(d, jx - 70 * k_, jy - 8 * k_, 34 * k_, 9 * k_, fill=(60, 90, 130))
        sx = W * (1.3 - 1.9 * _suave(u / 0.6))                          # a sonda passando como um raio
        _sonda_parker(d, sx, H * 0.36, 120, t, quente=0.3, rastro=1.0)
        g = _suave((u - 0.45) / 0.25)
        if g > 0:
            n_ = int(300 * g)
            d.rounded_rectangle((W * 0.25, H * 0.13, W * 0.75, H * 0.25), radius=26, fill=(8, 18, 46, 225))
            _centro_texto(d, W * 0.5, H * 0.19, f"x{n_}", _f(120), p["acento"])
        _centro_texto(d, jx, jy + 200, "CAÇA", _f(60), (30, 40, 60))
    elif modo == "escudo":
        _espaco_fundo(img, d, t, 1)
        _cola_sol(img, -W * 0.45, H * 0.5, W * 0.7, t)
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.8)
        _sonda_parker(d, W * 0.58, H * 0.5, 430, t, quente=g)
        tx, ty0, ty1 = W * 0.88, H * 0.3, H * 0.66                    # termômetro
        d.rounded_rectangle((tx - 34, ty0, tx + 34, ty1), radius=34, fill=(240, 240, 245), outline=(30, 30, 40), width=5)
        _el(d, tx, ty1, 58, 58, fill=(230, 60, 40), outline=(30, 30, 40), width=5)
        nivel = ty1 - (ty1 - ty0 - 30) * g
        d.rounded_rectangle((tx - 18, nivel, tx + 18, ty1), radius=18, fill=(230, 60, 40))
        d.rounded_rectangle((W * 0.5, H * 0.18, W * 0.94, H * 0.26), radius=22, fill=(8, 18, 46, 225))
        _centro_texto(d, W * 0.72, H * 0.22, f"{int(round(int(cena.get('ate', 980)) * g))} °C", _f(80), p["acento"])
    elif modo == "sombra":
        _espaco_fundo(img, d, t, 1)
        _cola_sol(img, -W * 0.45, H * 0.5, W * 0.7, t)
        d = ImageDraw.Draw(img, "RGBA")
        sx = W * 0.42
        d.polygon([(sx + 20, H * 0.5 - 240), (W + 20, H * 0.5 - 300), (W + 20, H * 0.5 + 300), (sx + 20, H * 0.5 + 240)], fill=(60, 140, 255, 60))
        _sonda_parker(d, sx, H * 0.5, 430, t, quente=1.0)
        g = _suave(u / 0.5)
        tx, ty0, ty1 = W * 0.86, H * 0.33, H * 0.6
        d.rounded_rectangle((tx - 30, ty0, tx + 30, ty1), radius=30, fill=(240, 240, 245), outline=(30, 30, 40), width=5)
        _el(d, tx, ty1, 50, 50, fill=(60, 140, 255), outline=(30, 30, 40), width=5)
        d.rounded_rectangle((tx - 15, ty1 - (ty1 - ty0) * 0.35, tx + 15, ty1), radius=15, fill=(60, 140, 255))
        d.rounded_rectangle((W * 0.5, H * 0.22, W * 0.96, H * 0.29), radius=22, fill=(8, 18, 46, int(225 * g)))
        _centro_texto(d, W * 0.73, H * 0.255, "AMBIENTE", _f(58), (120, 200, 255, int(255 * g)))
        _seta_simples(d, W * 0.66, H * 0.3, W * 0.6, H * 0.4, (255, 255, 255), 10)
    elif modo == "venus":
        _espaco_fundo(img, d, t)
        from .planetas import planeta
        vx, vy, vr = W * 0.5, H * 0.5, 170
        v = planeta("venus", vr, t)
        img.paste(v, (int(vx - v.width / 2), int(vy - v.height / 2)), v)
        d = ImageDraw.Draw(img, "RGBA")
        tot = int(cena.get("ate", 7))
        g = _suave(u / 0.85)
        voltas = g * tot
        for a in range(0, 360, 8):
            aa = math.radians(a)
            d.arc((vx - 330, vy - 170, vx + 330, vy + 170), a, a + 4, fill=(255, 214, 60, 160), width=5)
        aa = voltas * 2 * math.pi - math.pi / 2
        sx, sy = vx + math.cos(aa) * 330, vy + math.sin(aa) * 170
        _sonda_parker(d, sx, sy, 70, t, quente=0.2)
        k = max(1, min(tot, int(voltas) + 1)) if t > 0.05 else 1
        d.rounded_rectangle((W * 0.2, H * 0.17, W * 0.8, H * 0.29), radius=26, fill=(8, 18, 46, 225))
        _centro_texto(d, W * 0.5, H * 0.23, f"{k}ª PASSAGEM", _f(84), p["acento"])
        _centro_texto(d, vx, vy + 270, "VÊNUS", _f(60), (255, 225, 170))
    elif modo in ("silencio", "sinal"):
        img.paste(_gradiente([(4, 8, 26), (14, 24, 60), (30, 40, 80)], 0, int(H * 0.7)), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        _estrelas(d, t, 80)
        d.rectangle((0, H * 0.7, W, H), fill=(18, 26, 30))
        for k in range(6):
            _el(d, W * (k / 5), H * 0.7, 160, 40, fill=(26, 36, 40))
        ok = modo == "sinal" and u > 0.45
        ax_, ay_ = _antena_terra(d, W * 0.66, H * 0.7, 520, t, sinal=(60, 255, 120) if ok else None)
        if modo == "silencio":
            for k in range(4):                                          # folhas do calendário voando (os dias passando)
                f = (t * 0.7 + k / 4) % 1
                fx_, fy_ = W * (0.22 + 0.5 * f), H * (0.3 - 0.12 * f)
                d.rounded_rectangle((fx_ - 70, fy_ - 80, fx_ + 70, fy_ + 80), radius=10, fill=(250, 248, 240, int(230 * (1 - f))))
                d.rectangle((fx_ - 70, fy_ - 80, fx_ + 70, fy_ - 40), fill=(220, 50, 50, int(230 * (1 - f))))
            d.rounded_rectangle((W * 0.1, H * 0.15, W * 0.9, H * 0.23), radius=24, fill=(8, 18, 46, 225))
            _centro_texto(d, W * 0.5, H * 0.19, "QUASE 1 SEMANA", _f(72), p["acento"])
            for k in range(3):                                          # ondas que não voltam (cortadas)
                rr = 80 + k * 70 + (t * 60) % 70
                d.arc((ax_ - rr, ay_ - rr, ax_ + rr, ay_ + rr), 200, 250, fill=(255, 255, 255, 90), width=6)
            d.line((ax_ - 170, ay_ - 170, ax_ - 90, ay_ - 90), fill=(235, 50, 50), width=16)
            d.line((ax_ - 170, ay_ - 90, ax_ - 90, ay_ - 170), fill=(235, 50, 50), width=16)
            d.rounded_rectangle((W * 0.12, H * 0.5, W * 0.62, H * 0.58), radius=24, fill=(8, 18, 46, 225))
            _centro_texto(d, W * 0.37, H * 0.54, "SEM SINAL", _f(70), (235, 80, 80))
        else:
            g = _suave(u / 0.45)
            for k in range(5):                                          # o sinal vindo do alto à esquerda, em ondas
                f = ((t * 0.8 + k / 5) % 1.0)
                rr = 80 + 700 * (1 - f)
                d.arc((ax_ - rr, ay_ - rr, ax_ + rr, ay_ + rr), 190, 260, fill=(60, 255, 120, int(230 * f)), width=10)
            if ok:
                s_ = _suave((u - 0.45) / 0.15)
                d.rounded_rectangle((W * 0.1, H * 0.2, W * 0.6, H * 0.32), radius=26, fill=(8, 18, 46, 230))
                _centro_texto(d, W * 0.35, H * 0.26, "ESTÁ BEM!", _f(int(30 + 60 * s_)), (60, 255, 120))
                _calendario(d, W * 0.3, H * 0.5, 330, "26 DEZ", t, voando=False)
    else:                                                               # o Sol enorme e a sonda passando rente
        _espaco_fundo(img, d, t, 1)
        R = W * 1.0
        _cola_sol(img, -R * 0.55, H * 0.42, R, t)
        d = ImageDraw.Draw(img, "RGBA")
        g = (u * 0.9 + 0.05) % 1.0
        sx, sy = W * (0.78 - 0.3 * g), H * (0.3 + 0.2 * g)
        _sonda_parker(d, sx, sy, 230, t, quente=0.8, rastro=1.0)
        for k in range(10):                                             # brasas voando
            rnd = random.Random(k + 17000)
            f = (t * rnd.uniform(0.3, 0.7) + rnd.random()) % 1
            _el(d, W * (0.4 + 0.6 * f), H * rnd.uniform(0.1, 0.7), 5, 5, fill=(255, 180, 80, int(220 * (1 - f))))
        _pessoa(d, W * 0.8, H * 0.74, 330, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.8, H * 0.24, "?", _f(int(170 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.2, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"parker": _parker})


_EUROPA_SP = {}


def _sp_planeta(nome, R):
    """Sprite de planeta/lua (src/planetas.py) guardado: calcular de novo a cada quadro pesa."""
    from .planetas import planeta
    k = (nome, int(R))
    if k not in _EUROPA_SP:
        _EUROPA_SP[k] = planeta(nome, int(R), 0.0)
    return _EUROPA_SP[k]


def _europa_chao(img, d, t, hz=0.62):
    """O chão de gelo de Europa visto de perto: céu preto com estrelas, Júpiter enorme subindo atrás, a planície de
    gelo claro com as rachaduras marrons em perspectiva e blocos de gelo quebrado."""
    _espaco_fundo(img, d, t)
    jp = _sp_planeta("jupiter", int(W * 0.62))
    _cola(img, jp, (int(W * 0.62 - jp.width / 2), int(H * 0.30 - jp.height / 2 + math.sin(t * 0.4) * 6)))
    d = ImageDraw.Draw(img, "RGBA")
    y0 = H * hz
    chao = _gradiente([(150, 150, 160), (214, 210, 200), (238, 234, 226)], 0, int(H - y0))
    img.paste(chao.crop((0, 0, W, int(H - y0))), (0, int(y0)))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(18100)
    for k in range(9):                                                  # rachaduras (as "linhas" de Europa) em perspectiva
        x0 = rnd.uniform(-0.3, 1.3) * W
        x1 = W * 0.5 + (x0 - W * 0.5) * 0.12
        pts = []
        for j in range(16):
            f = j / 15
            y = y0 + (H - y0) * f ** 1.6
            x = x1 + (x0 - x1) * f ** 1.6 + math.sin(f * 9 + k) * 18 * f
            pts.append((x, y))
        larg = rnd.choice((5, 8, 12))
        d.line(pts, fill=(140, 78, 48, 230), width=larg)
        d.line([(x + larg * 0.6, y) for x, y in pts], fill=(250, 246, 240, 140), width=max(2, larg // 3))
    for k in range(7):                                                  # blocos de gelo com lado claro e lado na sombra
        x, y, s = rnd.uniform(0.05, 0.95) * W, y0 + rnd.uniform(0.05, 0.3) * (H - y0), rnd.uniform(40, 110)
        d.polygon([(x - s, y), (x - s * 0.4, y - s * 0.9), (x + s * 0.5, y - s * 0.7), (x + s, y)], fill=(236, 240, 248))
        d.polygon([(x + s * 0.5, y - s * 0.7), (x + s, y), (x + s * 0.2, y)], fill=(170, 180, 200))
        _el(d, x, y + 6, s * 1.05, 10, fill=(90, 90, 110, 90))
    d.rectangle((0, y0 - 4, W, y0 + 4), fill=(255, 255, 255, 60))


def _europa_corte(img, d, t, u, gelo=1.0, oceano=1.0, sub=0.0, p=None):
    """Europa em corte, de lado: a casca de gelo em cima, o oceano escuro embaixo (com brilho de cima) e o fundo de
    rocha. "gelo"/"oceano" de 0 a 1 acendem cada camada; "sub" de 0 a 1 é a descida do submarino."""
    img.paste(_gradiente([(4, 6, 20), (10, 18, 46)], 0, int(H * 0.28)).crop((0, 0, W, int(H * 0.28))), (0, 0))
    _estrelas(d, t, 40)
    yg, yo, yr = H * 0.28, H * 0.42, H * 0.88
    d.rectangle((0, yg, W, yo), fill=(206, 222, 238))
    for k in range(40):                                                 # textura do gelo: camadas e bolhas
        rnd = random.Random(18200 + k)
        x, y = rnd.random() * W, yg + rnd.random() * (yo - yg)
        d.line((x - 60, y, x + 60, y + rnd.uniform(-6, 6)), fill=(180, 200, 224), width=3)
    oc = _gradiente([(26, 92, 150), (10, 40, 90), (4, 14, 40)], 0, int(yr - yo))
    img.paste(oc.crop((0, 0, W, int(yr - yo))), (0, int(yo)))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(6):                                                  # raios de luz fracos e partículas no oceano
        f = (t * 0.07 + k / 6) % 1
        _el(d, W * ((k * 0.17 + 0.1) % 1), yo + (yr - yo) * f, 5, 5, fill=(170, 220, 255, int(140 * (1 - f))))
    d.rectangle((0, yr, W, H), fill=(78, 62, 54))
    for k in range(10):
        rnd = random.Random(18300 + k)
        x = rnd.random() * W
        d.polygon([(x - 90, yr + 4), (x, yr - rnd.uniform(20, 70)), (x + 90, yr + 4)], fill=(96, 78, 66))
    if gelo < 1:
        d.rectangle((0, yg, W, yo), fill=(8, 18, 46, int(200 * (1 - gelo))))
    if oceano < 1:
        d.rectangle((0, yo, W, yr), fill=(8, 18, 46, int(200 * (1 - oceano))))
    for y_, nome, cor in ((yg, "GELO", (40, 70, 120)), (yo + 40, "OCEANO", (200, 235, 255)), (yr + 30, "ROCHA", (230, 210, 190))):
        d.text((40, y_ + 14), nome, font=_f(48), fill=cor)
    if sub > 0:
        _submarino(d, W * 0.62, yo + 60 + (yr - yo - 200) * sub, p, t, luz=True, esc=0.9)


def _clipper(d, x, y, s, t=0.0):
    """A sonda Europa Clipper: corpo central com a antena grande e dois painéis solares compridos (muito maiores que ela)."""
    for lado in (-1, 1):
        x0 = x + lado * s * 0.18
        x1 = x + lado * s * 1.15
        d.polygon([(x0, y - s * 0.12), (x1, y - s * 0.16), (x1, y + s * 0.16), (x0, y + s * 0.12)], fill=(30, 50, 110), outline=(150, 190, 255), width=3)
        for k in range(1, 6):
            xx = x0 + (x1 - x0) * k / 6
            d.line((xx, y - s * 0.14, xx, y + s * 0.14), fill=(90, 130, 210), width=2)
    d.rounded_rectangle((x - s * 0.18, y - s * 0.3, x + s * 0.18, y + s * 0.3), radius=int(s * 0.05), fill=(200, 200, 210), outline=(90, 90, 100), width=3)
    _el(d, x, y - s * 0.42, s * 0.26, s * 0.09, fill=(240, 240, 245), outline=(120, 120, 130), width=3)
    d.line((x, y - s * 0.42, x, y - s * 0.3), fill=(120, 120, 130), width=4)
    d.rectangle((x - s * 0.08, y - s * 0.05, x + s * 0.08, y + s * 0.12), fill=(230, 190, 60))


def _europa(img, cena, t, dur, n, p):
    """Europa, a lua de Júpiter com um oceano escondido. Sem modo: você no gelo, Júpiter enorme no céu e uma
    rachadura com o azul do oceano lá embaixo ("pergunta": você apontando e o "?"). Modos: "tamanho" (Europa ao lado
    da nossa Lua), "corte" (casca de gelo, oceano e rocha; "camada": gelo | oceano; "sub": true faz o submarino
    descer), "agua" (a gota com a água dos oceanos da Terra e a de Europa, mais que o dobro), "mare" (Júpiter puxa e
    Europa estica e volta; "calor": true acende o interior), "pluma" (jato de água saindo de uma rachadura; possível),
    "data" (calendário "ate": texto, ex.: "14 OUT 2024"; "de": texto de cima), "sonda" (a sonda passando rente ao
    gelo várias vezes, com o contador "ate")."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    if modo == "tamanho":
        _espaco_fundo(img, d, t)
        g = _suave(u / 0.6)
        lua_ = _sp_planeta("lua", 260)
        eu = _sp_planeta("europa", 234)
        _cola(img, lua_, (int(W * 0.28 - lua_.width / 2), int(H * 0.5 - lua_.height / 2)))
        _cola(img, eu, (int(W * 0.72 - eu.width / 2 + (1 - g) * 500), int(H * 0.5 + 26 - eu.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        _centro_texto(d, W * 0.28, H * 0.66, "NOSSA LUA", _f(54), (220, 225, 235))
        _centro_texto(d, W * 0.72, H * 0.66, "EUROPA", _f(54), p["acento"])
        d.line((W * 0.5, H * 0.42, W * 0.5, H * 0.6), fill=(255, 255, 255, 90), width=4)
    elif modo == "corte":
        cam = cena.get("camada", "")
        _europa_corte(img, d, t, u, gelo=1.0 if cam != "oceano" else 0.5, oceano=1.0 if cam != "gelo" else 0.25,
                      sub=_suave(u / 0.9) if cena.get("sub") else 0.0, p=p)
        d = ImageDraw.Draw(img, "RGBA")
        y0, y1 = (H * 0.28, H * 0.42) if cam == "gelo" else (H * 0.42, H * 0.88)
        g = _suave(u / 0.5)
        xr = W * 0.42
        ym = y0 + (y1 - y0) * g
        d.line((xr, y0, xr, ym), fill=p["acento"], width=12)
        d.line((xr - 30, y0, xr + 30, y0), fill=p["acento"], width=10)
        if g > 0.95:
            d.line((xr - 30, y1, xr + 30, y1), fill=p["acento"], width=10)
    elif modo == "agua":
        _espaco_fundo(img, d, t)
        g = _suave(u / 0.7)
        for k, (x, r_, cor, nome) in enumerate(((W * 0.27, 150, (60, 140, 230), "TERRA"), (W * 0.68, 150 * 2 ** (1 / 3) * 1.04, (90, 200, 255), "EUROPA"))):
            rr = r_ * (g if k else min(1.0, g * 2))
            if rr < 4:
                continue
            cy = H * 0.5
            d.polygon([(x - rr * 0.72, cy - rr * 0.68), (x, cy - rr * 2.0), (x + rr * 0.72, cy - rr * 0.68)], fill=cor)
            _el(d, x, cy, rr, rr, fill=cor)
            _el(d, x - rr * 0.35, cy - rr * 0.3, rr * 0.22, rr * 0.3, fill=(255, 255, 255, 120))
            _centro_texto(d, x, cy + r_ + 70, nome, _f(54), (255, 255, 255) if k == 0 else p["acento"])
        _centro_texto(d, W * 0.5, H * 0.74, "TODA A ÁGUA DOS OCEANOS", _f(44), (210, 225, 245))
    elif modo == "mare":
        _espaco_fundo(img, d, t)
        jp = _sp_planeta("jupiter", 520)
        _cola(img, jp, (int(-260 - jp.width / 2 + 260), int(H * 0.48 - jp.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        est = 0.5 + 0.5 * math.sin(t * 2.4)                             # aperta e solta
        R = 190
        rx, ry = R * (1 + 0.16 * est), R * (1 - 0.1 * est)
        cx, cy = W * 0.7, H * 0.48
        eu = _sp_planeta("europa", R).resize((int(rx * 2 * 1.3), int(ry * 2 * 1.3)))
        if cena.get("calor"):
            glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(glow).ellipse((cx - rx * 0.7, cy - ry * 0.7, cx + rx * 0.7, cy + ry * 0.7), fill=(255, 120, 40, int(120 + 100 * est)))
            glow = glow.filter(ImageFilter.GaussianBlur(40))
            img.paste(glow, (0, 0), glow)
        _cola(img, eu, (int(cx - eu.width / 2), int(cy - eu.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        if cena.get("calor"):
            _el(d, cx, cy, rx * 0.45, ry * 0.45, fill=(255, 140, 50, int(70 + 80 * est)))
        for sgn in (-1, 1):                                             # setas da força puxando para os lados
            x0 = cx + sgn * (rx + 40)
            _seta_simples(d, x0, cy, x0 + sgn * (40 + 60 * est), cy, p["acento"], 12)
        _centro_texto(d, W * 0.25, H * 0.7, "JÚPITER", _f(54), (255, 220, 180))
    elif modo == "pluma":
        _europa_chao(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        x, y = W * 0.4, H * 0.7
        g = _suave(u / 0.5)
        for k in range(90):                                              # gotas e vapor subindo num leque
            rnd = random.Random(18400 + k)
            f = (t * rnd.uniform(0.4, 0.9) + rnd.random()) % 1
            hh = H * 0.45 * f * g
            xx = x + rnd.uniform(-1, 1) * 160 * f
            _el(d, xx, y - hh, 12 + 40 * f, 12 + 40 * f, fill=(225, 242, 255, int(210 * (1 - f) ** 0.7)))
        d.line((x - 160, y + 10, x + 160, y - 4), fill=(60, 130, 200), width=14)
        _pessoa(d, W * 0.8, H * 0.8, 300, p["fig"], t, "apontando", fundo=p["fundo"])
        s = 1 + 0.08 * math.sin(t * 4)
        _centro_texto(d, W * 0.8, H * 0.5, "?", _f(int(150 * s)), p["acento"])
    elif modo == "data":
        _espaco_fundo(img, d, t)
        g = _suave(u / 0.4)
        x, y, w = W * 0.5, H * 0.45 - (1 - g) * 340, 420
        d.rounded_rectangle((x - w / 2, y - w * 0.6, x + w / 2, y + w * 0.6), radius=18, fill=(250, 248, 240), outline=(80, 70, 60), width=5)
        d.rectangle((x - w / 2, y - w * 0.6, x + w / 2, y - w * 0.3), fill=(220, 50, 50))
        _centro_texto(d, x, y - w * 0.45, str(cena.get("de", "")), _f(58), (255, 255, 255))
        _centro_texto(d, x, y + w * 0.12, str(cena.get("ate", "")), _f(int(w * 0.36)), (40, 30, 30))
        sx = W * (-0.2 + 1.3 * _suave(u / 0.95))
        _clipper(d, sx, H * 0.75, 150, t)
    elif modo == "sonda":
        _espaco_fundo(img, d, t)
        eu = _sp_planeta("europa", 760)
        _cola(img, eu, (int(W * 0.5 - eu.width / 2), int(H * 1.05 - eu.height / 2)))
        d = ImageDraw.Draw(img, "RGBA")
        f = (u * 1.4) % 1
        sx = W * (-0.25 + 1.5 * f)
        sy = H * 0.36 + math.sin(f * math.pi) * 30
        for k in range(6):                                               # rastro
            _el(d, sx - 60 - k * 50, sy, 10 - k, 10 - k, fill=(255, 214, 60, 200 - 30 * k))
        _clipper(d, sx, sy, 130, t)
        voltas = int(cena.get("ate", 50) * min(1.0, u / 0.85))
        _centro_texto(d, W * 0.5, H * 0.3, f"{max(1, voltas)}ª PASSAGEM", _f(76), p["acento"])
    else:                                                                # você no gelo, Júpiter no céu e a rachadura azul
        _europa_chao(img, d, t)
        d = ImageDraw.Draw(img, "RGBA")
        g = 0.6 + 0.4 * math.sin(t * 2)
        hx, hy = W * 0.3, H * 0.84                                       # o buraco no gelo com a água azul lá embaixo
        _el(d, hx, hy, 230, 70, fill=(250, 252, 255))
        _el(d, hx, hy + 6, 200, 56, fill=(30, 80, 150))
        _el(d, hx, hy + 12, 170, 42, fill=(50, 140, 220, int(150 + 80 * g)))
        for k in range(3):                                               # ondinhas
            f = (t * 0.5 + k / 3) % 1
            d.ellipse((hx - 160 * f, hy + 12 - 40 * f, hx + 160 * f, hy + 12 + 40 * f), outline=(200, 235, 255, int(200 * (1 - f))), width=4)
        _pessoa(d, W * 0.66, H * 0.74, 340, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.3, H * 0.6, "?", _f(int(170 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.2, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"europa": _europa})


def _mar_brilho(img, d, horiz, t, brilho=1.0, lua=0.0):
    """Noite sem lua em alto-mar e o mar inteiro aceso por baixo (o "mar de leite"): céu azul-escuro com estrelas, o
    horizonte claro, a água branco-esverdeada com ondulação escura andando. "brilho" (0 a 1) acende o mar; "lua" (0 a 1)
    sobe a Lua e apaga o brilho (ele só aparece em noite sem lua)."""
    b = max(0.0, min(1.0, brilho * (1 - 0.9 * lua)))
    ceu = [(int(4 + 30 * lua), int(8 + 36 * lua), int(24 + 60 * lua)), (int(10 + 40 * lua), int(22 + 40 * lua), int(48 + 60 * lua)),
           (int(30 + 60 * b), int(56 + 70 * b), int(70 + 60 * b))]
    img.paste(_gradiente(ceu, 0, int(horiz)), (0, 0))
    _estrelas(d, t, int(120 * (1 - 0.7 * lua)))
    if lua > 0:
        lx, ly = W * 0.78, horiz - horiz * 0.55 * _suave(lua)
        _brilho_sol(d, lx, ly, 60, cor=(230, 236, 255), aneis=7)
        _el(d, lx, ly, 60, 60, fill=(246, 246, 240))
        _el(d, lx - 18, ly - 10, 14, 12, fill=(214, 214, 210))
    escuro = [(14, 30, 48), (8, 20, 34), (4, 10, 20)]
    claro = [(196, 236, 214), (170, 222, 200), (120, 190, 170)]
    cores = [tuple(int(e[i] + (c[i] - e[i]) * b) for i in range(3)) for e, c in zip(escuro, claro)]
    img.paste(_gradiente(cores, 0, H - int(horiz)), (0, int(horiz)))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(80):                                               # ondulação: sombras das cristas andando
        rnd = random.Random(k + 19000)
        f = rnd.random()
        y = horiz + (H - horiz) * f ** 1.5
        x = (rnd.random() * (W + 300) + t * (20 + 70 * f)) % (W + 300) - 150
        larg = 30 + 180 * f
        cor = (40, 90, 80, int((50 + 110 * f) * b)) if b > 0.2 else (120, 160, 180, int(40 + 80 * f))
        d.arc((x - larg, y - larg * 0.14, x + larg, y + larg * 0.14), 200, 340, fill=cor, width=max(2, int(2 + 5 * f)))
    if b > 0.05:
        d.rectangle((0, horiz - 3, W, horiz + 3), fill=(220, 255, 236, int(120 * b)))
        _el(d, W * 0.5, horiz, W * 0.8, 40, fill=(200, 255, 230, int(40 * b)))
    return d


def _iate(d, x, y, s, t, inc=0.0):
    """Veleiro moderno de 16 m, de lado: casco branco com faixa azul, cabine, mastro alto e vela branca, luz no topo."""
    inc = inc + math.sin(t * 1.4) * 0.05
    def rot(px, py):
        return (x + px * math.cos(inc) - py * math.sin(inc), y + px * math.sin(inc) + py * math.cos(inc))
    borda = (210, 255, 236)                                               # contraluz do mar aceso nas bordas
    d.polygon([rot(-s, -s * 0.1), rot(s * 1.1, -s * 0.14), rot(s * 0.75, s * 0.16), rot(-s * 0.8, s * 0.13)], fill=(26, 34, 52), outline=borda, width=max(2, int(s * 0.025)))
    d.line([rot(-s * 0.95, 0), rot(s * 1.0, -s * 0.04)], fill=(40, 90, 180), width=max(3, int(s * 0.05)))
    d.polygon([rot(-s * 0.4, -s * 0.1), rot(s * 0.25, -s * 0.12), rot(s * 0.15, -s * 0.3), rot(-s * 0.3, -s * 0.28)], fill=(44, 54, 74), outline=borda)
    for k in range(3):
        a_, b_ = rot(-s * 0.3 + k * s * 0.16, -s * 0.22), rot(-s * 0.2 + k * s * 0.16, -s * 0.16)
        d.rectangle((min(a_[0], b_[0]), min(a_[1], b_[1]), max(a_[0], b_[0]), max(a_[1], b_[1])), fill=(255, 220, 130))
    d.line([rot(s * 0.32, -s * 0.13), rot(s * 0.32, -s * 1.7)], fill=(30, 36, 50), width=max(3, int(s * 0.035)))
    d.polygon([rot(s * 0.3, -s * 1.62), rot(s * 0.3, -s * 0.2), rot(-s * 0.55, -s * 0.22)], fill=(70, 86, 112), outline=borda, width=max(2, int(s * 0.02)))
    d.polygon([rot(s * 0.36, -s * 1.5), rot(s * 1.05, -s * 0.18), rot(s * 0.36, -s * 0.18)], fill=(58, 72, 98), outline=borda, width=max(2, int(s * 0.02)))
    lx, ly = rot(s * 0.32, -s * 1.72)
    if (t * 1.2) % 1 < 0.6:
        _el(d, lx, ly, 7, 7, fill=(255, 240, 160))


def _bacteria(d, x, y, s, ang, luz):
    """Bactéria em bastão (vista no microscópio); "luz" (0 a 1) acende em ciano."""
    cx, cy = math.cos(ang) * s, math.sin(ang) * s
    cor = (int(80 + 150 * luz), int(110 + 145 * luz), int(120 + 120 * luz))
    if luz > 0.1:
        d.line((x - cx, y - cy, x + cx, y + cy), fill=(170, 255, 230, int(70 * luz)), width=int(s * 1.6))
    d.line((x - cx, y - cy, x + cx, y + cy), fill=cor, width=int(s * 0.7))
    _el(d, x - cx, y - cy, s * 0.35, s * 0.35, fill=cor)
    _el(d, x + cx, y + cy, s * 0.35, s * 0.35, fill=cor)


def _mar_leite(img, cena, t, dur, n, p):
    """O "mar de leite" (milky sea): o oceano aceso à noite por bactérias. Sem modo: você no veleiro com o mar inteiro
    brilhando ("pergunta"; "medo" faz o você tremer). Modos: "lenda" (navio antigo no mar aceso; "carimbo": "LENDA?"),
    "diario" (o diário de bordo com o ano "ano" e a frase "frase" sendo escrita), "registros" (pontos de relatos
    acendendo no mar escuro, com o contador até "ate"), "satelite" (a Terra à noite vista do espaço, o satélite passando
    e a mancha clara aparecendo), "area" (a mancha vista de cima crescendo, com o contador em km² até "ate"), "iate" (o
    veleiro cruzando o mar aceso; "ate": horas no relógio), "fundo" (corte: o barco em cima e a camada de luz uns
    "ate" metros abaixo), "balde" (o balde com pontinhos acesos que apagam quando a colher mexe), "bacterias" (o
    microscópio: as bactérias se juntam e acendem todas de uma vez), "lua" (a Lua sobe e o brilho some), "foto" (o
    celular fotografando o mar aceso, com o flash e "1ª FOTO"). "medida" e "rotulo" em todos."""
    d = ImageDraw.Draw(img, "RGBA")
    modo = cena.get("modo", "")
    u = t / max(0.1, dur)
    horiz = H * 0.4
    if modo == "lenda":
        d = _mar_brilho(img, d, horiz, t, 0.85)
        _veleiro(d, W * 0.48, H * 0.6, 220, -0.05, t)
        if cena.get("carimbo") and u > 0.4:
            k_ = _suave((u - 0.4) / 0.12)
            s = 1.6 - 0.6 * k_
            cx_, cy_ = W * 0.5, H * 0.24
            d.rounded_rectangle((cx_ - 250 * s, cy_ - 90 * s, cx_ + 250 * s, cy_ + 90 * s), radius=20, outline=(230, 40, 50, int(255 * k_)), width=16)
            _centro_texto(d, cx_, cy_, "LENDA?", _f(int(120 * s)), (230, 40, 50, int(255 * k_)))
    elif modo == "diario":
        img.paste(_gradiente([(40, 28, 20), (20, 14, 10)]), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        g = _suave(u / 0.3)
        x0, y0, x1, y1 = W * 0.08, H * 0.3 + (1 - g) * 200, W * 0.92, H * 0.72 + (1 - g) * 200
        d.rounded_rectangle((x0 + 14, y0 + 18, x1 + 14, y1 + 18), radius=16, fill=(0, 0, 0, 120))
        d.rounded_rectangle((x0, y0, x1, y1), radius=16, fill=(236, 222, 188), outline=(120, 90, 60), width=6)
        d.line((W * 0.5, y0, W * 0.5, y1), fill=(150, 120, 86), width=5)
        for k in range(12):
            yy = y0 + 60 + k * (y1 - y0 - 80) / 12
            d.line((x0 + 40, yy, x1 - 40, yy), fill=(196, 178, 140), width=2)
        _centro_texto(d, W * 0.29, y0 + 110, str(cena.get("ano", "")), _f(110), (120, 40, 30))
        frase = str(cena.get("frase", "")).upper()
        mostra = frase[:int(len(frase) * min(1.0, max(0.0, (u - 0.15) / 0.7)))]
        linhas, atual = [], ""
        for w_ in mostra.split(" "):
            if len(atual) + len(w_) > 11:
                linhas.append(atual)
                atual = w_
            else:
                atual = (atual + " " + w_).strip()
        linhas.append(atual)
        for k, ln in enumerate(linhas[:6]):
            d.text((W * 0.54, y0 + 70 + k * 78), ln, font=_f(50), fill=(50, 34, 26))
        for k in range(5):                                            # rabiscos da página da esquerda
            yy = y0 + 230 + k * 60
            d.line((x0 + 50, yy, x0 + 50 + (W * 0.3) * (0.6 + 0.4 * ((k * 7) % 5) / 5), yy), fill=(110, 86, 64, int(160 * g)), width=5)
    elif modo == "registros":
        d = _mar_brilho(img, d, H * 0.18, t, 0.0)
        total = int(cena.get("ate", 400))
        vis = int(total * min(1.0, u / 0.8))
        rnd = random.Random(19500)
        for k in range(min(vis, 160)):
            x, y = rnd.uniform(0.06, 0.94) * W, rnd.uniform(0.26, 0.7) * H
            pul = 0.6 + 0.4 * math.sin(t * 4 + k)
            _el(d, x, y, 20, 20, fill=(180, 255, 220, int(60 * pul)))
            _el(d, x, y, 8, 8, fill=(220, 255, 236))
        _centro_texto(d, W * 0.5, H * 0.58, f"{vis}", _f(170), p["acento"])
        _centro_texto(d, W * 0.5, H * 0.67, "RELATOS", _f(64), (230, 240, 250))
    elif modo == "satelite":
        _espaco_fundo(img, d, t)
        R = W * 1.3
        cx, cy = W * 0.5, H * 0.5 + R * 0.62
        d.ellipse((cx - R * 1.03, cy - R * 1.03, cx + R * 1.03, cy + R * 1.03), fill=(40, 80, 160, 60))
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(10, 22, 46))
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(110, 170, 255, 200), width=8)
        rnd = random.Random(19600)
        for k in range(120):                                          # luzes de cidades no litoral
            a = rnd.uniform(-2.3, -0.8)
            rr = R * rnd.uniform(0.7, 0.99)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            if x < W * 0.4 and rnd.random() < 0.8:
                _el(d, x, y, 3, 3, fill=(255, 210, 120, 200))
        g = _suave((u - 0.3) / 0.5)
        mx, my = W * 0.62, H * 0.62
        if g > 0:
            for k in range(5, 0, -1):
                _el(d, mx, my, 160 * g * (1 + k * 0.25), 70 * g * (1 + k * 0.25), fill=(170, 255, 220, int(30 * g)))
            _el(d, mx, my, 160 * g, 70 * g, fill=(200, 255, 230, int(200 * g)))
        sx = W * (-0.1 + 1.2 * u)
        sy = H * 0.24
        d.polygon([(sx, sy + 30), (mx - 180, my), (mx + 180, my)], fill=(170, 230, 255, int(40 + 30 * math.sin(t * 6))))
        d.rectangle((sx - 30, sy - 20, sx + 30, sy + 20), fill=(210, 210, 220), outline=(90, 90, 100), width=3)
        for lado in (-1, 1):
            d.rectangle((min(sx + lado * 40, sx + lado * 130), sy - 14, max(sx + lado * 40, sx + lado * 130), sy + 14), fill=(40, 70, 150), outline=(150, 190, 255), width=2)
    elif modo == "area":
        d.rectangle((0, 0, W, H), fill=(6, 14, 30))
        for k in range(40):
            rnd = random.Random(19700 + k)
            x, y = rnd.random() * W, rnd.random() * H
            d.arc((x - 80, y - 10, x + 80, y + 10), 200, 340, fill=(30, 60, 90), width=3)
        g = 1.0 if cena.get("fixo") else _suave(u / 0.75)
        cx, cy = W * 0.5, H * 0.42
        pts = []
        for k in range(48):
            a = k / 48 * 2 * math.pi
            r_ = (0.5 + 0.5 * g) * 380 * (1 + 0.14 * math.sin(a * 3 + 1) + 0.08 * math.sin(a * 5))
            pts.append((cx + math.cos(a) * r_, cy + math.sin(a) * r_ * 0.8))
        for k in range(4, 0, -1):
            esc = 1 + k * 0.06
            d.polygon([(cx + (x - cx) * esc, cy + (y - cy) * esc) for x, y in pts], fill=(170, 255, 220, 26))
        d.polygon(pts, fill=(196, 250, 224, 230))
        num = int(cena.get("ate", 100000) * g)
        txt = f"{num:,}".replace(",", ".") + " KM²"
        d.rounded_rectangle((W * 0.1, H * 0.6, W * 0.9, H * 0.69), radius=30, fill=(8, 18, 46, 220))
        _centro_texto(d, W * 0.5, H * 0.645, txt, _f(110), p["acento"])
    elif modo == "iate":
        d = _mar_brilho(img, d, horiz, t, 1.0)
        x = W * (0.1 + 0.8 * u)
        for k in range(12):                                           # o rastro escurece (não acende)
            _el(d, x - 80 - k * 40, H * 0.62 + 30, 60 + k * 10, 14, fill=(60, 110, 100, int(120 * (1 - k / 12))))
        _iate(d, x, H * 0.62, 170, t)
        if cena.get("ate"):
            hrs = cena.get("ate") * min(1.0, u / 0.9)
            cxr, cyr, rr = W * 0.5, H * 0.24, 110
            d.ellipse((cxr - rr, cyr - rr, cxr + rr, cyr + rr), fill=(250, 250, 245), outline=(40, 40, 50), width=8)
            a = -math.pi / 2 + hrs / 12 * 2 * math.pi
            d.line((cxr, cyr, cxr + math.cos(a) * rr * 0.8, cyr + math.sin(a) * rr * 0.8), fill=(220, 50, 50), width=10)
            _centro_texto(d, W * 0.5, H * 0.24 + rr + 60, f"{int(hrs)} H", _f(80), p["acento"])
    elif modo == "fundo":
        img.paste(_gradiente([(4, 8, 24), (10, 22, 48)], 0, int(H * 0.3)), (0, 0))
        _estrelas(d, t, 50)
        ys, yl = H * 0.3, H * 0.6
        img.paste(_gradiente([(16, 40, 56), (60, 130, 120), (190, 245, 220), (60, 130, 120), (10, 24, 40)], 0, int(H - ys)), (0, int(ys)))
        d = ImageDraw.Draw(img, "RGBA")
        for k in range(40):
            rnd = random.Random(19800 + k)
            x, y = rnd.random() * W, yl + rnd.uniform(-90, 90)
            _el(d, x, y, 5, 5, fill=(230, 255, 240, int(150 + 100 * math.sin(t * 3 + k))))
        _iate(d, W * 0.45, ys, 150, t)
        g = _suave(u / 0.6)
        xr = W * 0.82
        d.line((xr, ys, xr, ys + (yl - ys) * g), fill=p["acento"], width=12)
        d.line((xr - 30, ys, xr + 30, ys), fill=p["acento"], width=10)
        if g > 0.95:
            d.line((xr - 30, yl, xr + 30, yl), fill=p["acento"], width=10)
            _centro_texto(d, xr - 10, (ys + yl) / 2, f"{cena.get('ate', 10)} M", _f(64), (255, 255, 255))
        for k in range(5):                                            # setas de luz subindo
            x = W * (0.1 + k * 0.14)
            f = (t * 0.6 + k * 0.2) % 1
            _seta_simples(d, x, yl - 20 - f * 120, x, yl - 80 - f * 120, (220, 255, 236, int(220 * (1 - f))), 8)
    elif modo == "balde":
        img.paste(_gradiente([(6, 12, 28), (14, 26, 44)]), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        cx, top, bot, rw = W * 0.5, H * 0.38, H * 0.7, 300
        d.polygon([(cx - rw, top), (cx + rw, top), (cx + rw * 0.8, bot), (cx - rw * 0.8, bot)], fill=(70, 100, 150), outline=(30, 40, 60))
        _el(d, cx, top, rw, 60, fill=(14, 30, 40), outline=(30, 40, 60), width=6)
        mexe = u > 0.5
        rnd = random.Random(19900)
        for k in range(26):
            x, y = cx + rnd.uniform(-0.85, 0.85) * rw, top + rnd.uniform(-0.6, 0.6) * 50
            luz = 1.0 if not mexe else max(0.0, 1 - (u - 0.5) / 0.2)
            _el(d, x, y, 16, 8, fill=(170, 255, 220, int(60 * luz)))
            _el(d, x, y, 6, 4, fill=(220, 255, 236, int(255 * luz + 30)))
        if mexe:
            a = t * 6
            sx, sy = cx + math.cos(a) * 120, top + math.sin(a) * 26
            d.line((sx, sy, sx + 120, sy - 300), fill=(200, 200, 210), width=16)
        d.arc((cx - rw, top - 260, cx + rw, top + 60), 200, 340, fill=(150, 160, 180), width=8)
    elif modo == "bacterias":
        img.paste(_gradiente([(4, 8, 20), (10, 16, 30)]), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        cx, cy, R = W * 0.5, H * 0.45, 400
        d.ellipse((cx - R - 24, cy - R - 24, cx + R + 24, cy + R + 24), fill=(40, 44, 54))
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(10, 30, 40))
        nb = int(8 + 70 * _suave(u / 0.65))
        acende = _suave((u - 0.6) / 0.15)
        rnd = random.Random(20000)
        for k in range(nb):
            a, rr = rnd.uniform(0, 2 * math.pi), R * 0.85 * math.sqrt(rnd.random())
            x = cx + math.cos(a) * rr + math.sin(t * 1.3 + k) * 6
            y = cy + math.sin(a) * rr + math.cos(t * 1.1 + k) * 6
            _bacteria(d, x, y, 22, rnd.uniform(0, math.pi), acende)
        if acende > 0:
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(170, 255, 220, int(50 * acende)))
    elif modo == "lua":
        d = _mar_brilho(img, d, horiz, t, 1.0, lua=_suave(u / 0.8))
        _iate(d, W * 0.4, H * 0.6, 140, t)
    elif modo == "foto":
        d = _mar_brilho(img, d, horiz, t, 1.0)
        _iate(d, W * 0.3, H * 0.52, 110, t)
        x0, y0, x1, y1 = W * 0.2, H * 0.3, W * 0.8, H * 0.72
        d.rounded_rectangle((x0 - 24, y0 - 24, x1 + 24, y1 + 24), radius=50, outline=(20, 20, 26), width=40)
        for k in range(4):
            xx, yy = (x0, x1)[k % 2], (y0, y1)[k // 2]
            sx, sy = (1 if k % 2 == 0 else -1), (1 if k // 2 == 0 else -1)
            d.line((xx, yy, xx + sx * 60, yy), fill=(255, 255, 255), width=6)
            d.line((xx, yy, xx, yy + sy * 60), fill=(255, 255, 255), width=6)
        _el(d, W * 0.5, y1 + 90, 50, 50, fill=(240, 240, 245), outline=(120, 120, 130), width=6)
        if 0.45 < u < 0.52:
            d.rectangle((0, 0, W, H), fill=(255, 255, 255, 200))
        if u > 0.5:
            _centro_texto(d, W * 0.5, H * 0.24, "1ª FOTO", _f(110), p["acento"])
    else:
        d = _mar_brilho(img, d, horiz, t, min(1.0, 0.3 + u * 1.5) if cena.get("acende") else 1.0)
        _iate(d, W * 0.5, H * 0.66, 300, t)
        _pessoa(d, W * 0.3, H * 0.66 - 300 * 0.11 + math.sin(t * 1.4) * 4, 280, p["fig"], t, "apontando" if cena.get("pergunta") else "tremendo", fundo=p["fundo"])
        if cena.get("pergunta"):
            s = 1 + 0.08 * math.sin(t * 4)
            _centro_texto(d, W * 0.78, H * 0.28, "?", _f(int(170 * s)), p["acento"])
    if cena.get("medida"):
        _rotulo_caixa(d, H * 0.2, str(cena["medida"]).upper(), p)
    if cena.get("rotulo"):
        _rotulo_caixa(d, H * 0.14, str(cena["rotulo"]).upper(), p)


QUADROS.update({"mar_leite": _mar_leite})
