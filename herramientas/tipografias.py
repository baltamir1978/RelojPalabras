"""Hoja de muestras de tipografías para el frente (docs/tipografias.png).

Uso: python3 tipografias.py <carpeta con las fuentes> <salida.png>
Las fuentes son de Google Fonts (licencia OFL), bajadas de github.com/google/fonts/tree/main/ofl;
URW Gothic viene con el sistema. Simula el frente blanco: apagado de día y encendido de noche.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from frases import palabras, celdas, PLANA, ANCHO
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = sys.argv[1]; OUT = sys.argv[2]
FUENTES = [
 ("Jost", "Jost[wght].ttf", 500, "geométrica, tipo Futura"),
 ("URW Gothic", "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf", None, "geométrica clásica (Avant Garde)"),
 ("Outfit", "Outfit[wght].ttf", 500, "geométrica moderna"),
 ("Montserrat", "Montserrat[wght].ttf", 600, "geométrica ancha"),
 ("Josefin Sans", "JosefinSans[wght].ttf", 600, "geométrica de los años 20"),
 ("Barlow Semi Cond.", "BarlowSemiCondensed-Medium.ttf", None, "tipo DIN, de carretera"),
 ("Oswald", "Oswald[wght].ttf", 500, "condensada"),
 ("Bebas Neue", "BebasNeue-Regular.ttf", None, "condensada de carteles"),
 ("Big Shoulders", "BigShouldersDisplay[wght].ttf", 700, "condensada industrial"),
 ("Space Mono", "SpaceMono-Bold.ttf", None, "monoespaciada, técnica"),
 ("DM Serif Display", "DMSerifDisplay-Regular.ttf", None, "con remates, clásica"),
]
C = 46                      # px por celda (33,3 mm en el reloj)
ALTO = 0.62                 # letra de ~21 mm en celda de 33,3 mm
frase, ampm = palabras(14, 45)
lit = set(celdas(frase, ampm))
def fuente(path, w):
    p = path if path.startswith("/") else f"{F}/{path}"
    f = ImageFont.truetype(p, 100)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    # escala para que la altura de la mayúscula sea ALTO*C
    bb = f.getbbox("H"); h = bb[3]-bb[1]
    f = ImageFont.truetype(p, int(100*ALTO*C/h))
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def panel(f, encendido):
    W, H = ANCHO*C, 10*C
    fondo = (150, 146, 140) if encendido else (246, 244, 239)
    img = Image.new("RGB", (W, H), fondo)
    mask_lit = Image.new("L", (W, H), 0); mask_off = Image.new("L", (W, H), 0)
    dl, do = ImageDraw.Draw(mask_lit), ImageDraw.Draw(mask_off)
    for i, ch in enumerate(PLANA):
        x, y = (i % ANCHO + .5)*C, (i//ANCHO + .5)*C
        (dl if (encendido and i in lit) else do).text((x, y), ch, font=f, fill=255, anchor="mm")
    # apagado: la letra apenas se adivina a través de la capa blanca
    img.paste((222, 218, 209) if not encendido else (141, 137, 131), mask=mask_off.point(lambda v: v*0.75))
    if encendido:
        halo = mask_lit.filter(ImageFilter.GaussianBlur(7))
        img.paste((255, 196, 120), mask=halo.point(lambda v: min(255, v*1.4)))
        img.paste((255, 244, 222), mask=mask_lit)
    return img
pad, lab = 14, 40
cols = 2
W = cols*(ANCHO*C*2 + 3*pad) ; row_h = 10*C + lab + pad
rows = (len(FUENTES)+cols-1)//cols
hoja = Image.new("RGB", (W, rows*row_h + pad), (40, 40, 44))
d = ImageDraw.Draw(hoja)
tit = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
for k, (nombre, path, w, desc) in enumerate(FUENTES):
    f = fuente(path, w)
    x0 = (k % cols)*(ANCHO*C*2 + 3*pad) + pad; y0 = (k//cols)*row_h + pad
    d.text((x0, y0+8), f"{k+1}. {nombre} — {desc}   (apagado, de día · encendido, de noche: 14:45)", font=tit, fill=(235, 235, 235))
    hoja.paste(panel(f, False), (x0, y0+lab)); hoja.paste(panel(f, True), (x0 + ANCHO*C + pad, y0+lab))
hoja.save(OUT)
print(OUT, hoja.size)
