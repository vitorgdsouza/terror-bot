"""O elenco inteiro na luz do filme. python3 elenco_noir.py pasta_recortes saida.jpg"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent)); from noir import nevoa
D = sys.argv[1]; W, H = 1920, 2300; F = str(Path(__file__).resolve().parents[3] / "fontes") + "/"; f = lambda n, t: ImageFont.truetype(F + n, t)
y = np.linspace(0, 1, H)[:, None, None]; A = np.array([.03, .045, .06]) * (1 - y) + np.array([.07, .10, .12]) * y; A = np.repeat(A, W, 1).astype(np.float32); X, Y = np.meshgrid(np.arange(W), np.arange(H))
L = [("r_gancho", "GANCHO", 400), ("r_rei", "O REI", 960), ("r_muralha", "MURALHA", 1540)], [("r_risco", "TIO RISCO", 200), ("r_rodo", "RODO", 580), ("r_voce", "VOCÊ", 960), ("r_balde", "BALDE", 1330), ("r_gongo", "GONGO", 1700)]
def mist(A, s, y0, y1, k, c): n = nevoa(H, W, s) ** 1.7; m = np.clip((Y - y0) / (y1 - y0), 0, 1) * np.clip((y1 + 190 - Y) / 190, 0, 1); q = (n * m * k)[..., None]; return A * (1 - q) + np.array(c, np.float32) * q
nomes = []
for r, (linha, base, k) in enumerate(((L[0], 1150, .600), (L[1], 2130, .575))):
    for n, t, x in linha: d = np.exp(-(((X - x) / 230) ** 2 + ((Y - base + 520) / 440) ** 2))[..., None]; A += d * np.array([.10, .15, .17])
    A = mist(A, 30 + r, base - 760, base, .42, (.27, .35, .39))
    for n, t, x in linha:
        im = Image.open(f"{D}/{n}_noir.png"); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); T = Image.new("RGBA", (W, H)); T.paste(im, (x - im.width // 2, base - im.height)); t4 = np.asarray(T).astype(np.float32) / 255; c = t4[..., :3]; l = c.mean(2, keepdims=True); c = l + (c - l) * .74
        R = Image.new("RGBA", (W, H)); R.paste(im.transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(5)), (x - im.width // 2, base - 8)); q = np.asarray(R).astype(np.float32) / 255; ra = (q[..., 3] * .32 * np.clip(1 - (Y - base) / 90, 0, 1))[..., None]; A = A * (1 - ra) + q[..., :3] * .7 * ra
        A = A * (1 - t4[..., 3:]) + c * t4[..., 3:]; nomes.append((x, base + 74, t))
    A = mist(A, 40 + r, base - 210, base + 10, .62, (.24, .32, .36))
v = 1 - .5 * np.clip(((X - W / 2) / (W * .66)) ** 2 + ((Y - H / 2) / (H * .64)) ** 2, 0, 1)[..., None]; A = np.clip(A * v + np.random.default_rng(3).normal(0, .014, (H, W, 1)), 0, 1)
S = Image.fromarray((A * 255).astype(np.uint8)); d = ImageDraw.Draw(S); d.text((960, 120), "R O D O", font=f("ArchivoBlack-Regular.ttf", 92), fill="#e9e4d6", anchor="mm")
for x, yy, t in nomes: d.text((x, yy), " ".join(t), font=f("Poppins-Bold.ttf", 27), fill="#b9c4c6", anchor="mm")
S.save(sys.argv[2], quality=93)
