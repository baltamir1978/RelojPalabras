"""Composiciones del frente con las juntas a la vista (tipo Mondrian): docs/composiciones.png.

Uso: python3 composiciones.py <carpeta de fuentes con Jost> <salida.png>. Reparte la rejilla de
11 × 11 en rectángulos que siguen las paredes de las casillas y caben en la cama de la A1
(250 mm con el borde), de 5 a 8 piezas, sin tiras de una casilla y con tamaños variados.
"""
import sys, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from frases import PLANA, ANCHO
from PIL import Image, ImageDraw, ImageFont
N = 11; PASO = 100/3; BORDE = 25; MAXMM = 250
def mm(a, b):  # tamaño en mm de las casillas a..b-1, con borde si toca el canto
    return (b-a)*PASO + BORDE*((a == 0) + (b == N))
def cabe(r):
    c0, f0, c1, f1 = r
    return mm(c0, c1) <= MAXMM and mm(f0, f1) <= MAXMM
def partir(r, rng, prof=0):
    c0, f0, c1, f1 = r
    w, h = c1-c0, f1-f0
    obligado = not cabe(r)
    if not obligado and (prof >= 2 and rng.random() < 0.55 or (w < 4 and h < 4)):
        return [r]
    opciones = []
    if w >= 4: opciones += [("v", x) for x in range(c0+2, c1-1)]
    if h >= 4: opciones += [("h", y) for y in range(f0+2, f1-1)]
    if not opciones: return [r]
    t, p = rng.choice(opciones)
    if t == "v": return partir((c0, f0, p, f1), rng, prof+1) + partir((p, f0, c1, f1), rng, prof+1)
    return partir((c0, f0, c1, p), rng, prof+1) + partir((c0, p, c1, f1), rng, prof+1)
def buena(rs):
    if not all(cabe(r) for r in rs): return False
    if not 5 <= len(rs) <= 8: return False
    lados = [min(r[2]-r[0], r[3]-r[1]) for r in rs]
    if min(lados) < 2: return False
    # que no haya una línea que cruce el reloj entero en las dos direcciones a la vez (cuadrícula)
    areas = sorted((r[2]-r[0])*(r[3]-r[1]) for r in rs)
    return areas[-1] >= 2*areas[0]   # tamaños variados
props = []; seed = 0
while len(props) < 6 and seed < 20000:
    rng = random.Random(seed); rs = partir((0, 0, N, N), rng); seed += 1
    if buena(rs) and all(set(rs) != set(p) for _, p in props): props.append((seed-1, rs))
C = 34; B = 26
letra = ImageFont.truetype(sys.argv[1] + "/Jost[wght].ttf", 19); letra.set_variation_by_axes([500])
t = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
W = N*C + 2*B
hoja = Image.new("RGB", (3*W + 4*20, 2*(W+40) + 20), (40, 40, 44))
for k, (sd, rs) in enumerate(props):
    img = Image.new("RGB", (W, W), (246, 244, 239)); d = ImageDraw.Draw(img)
    for i, ch in enumerate(PLANA + "·"*11):
        x, y = B + (i % N + .5)*C, B + (i//N + .5)*C
        if i < 110: d.text((x, y), ch, font=letra, fill=(222, 218, 209), anchor="mm")
        else: d.ellipse([x-8, y-8, x+8, y+8], outline=(222, 218, 209), width=2)
    def px(v): return 0 if v == 0 else (W if v == N else B + v*C)
    for (c0, f0, c1, f1) in rs:
        d.rectangle([px(c0), px(f0), px(c1)-1, px(f1)-1], outline=(150, 145, 136), width=3)
    x0, y0 = 20 + (k % 3)*(W+20), 20 + (k//3)*(W+40)
    hoja.paste(img, (x0, y0+28))
    ImageDraw.Draw(hoja).text((x0, y0+2), f"{k+1}  ·  {len(rs)} piezas", font=t, fill=(235, 235, 235))
    print(k+1, sd, rs)
hoja.save(sys.argv[2])
