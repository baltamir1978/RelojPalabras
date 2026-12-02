"""Propuesta de fila de iconos (tiempo y luna) bajo la matriz: docs/iconos-propuesta.png.

Uso: python3 iconos.py <carpeta de fuentes con Jost> <salida.png>. Los iconos del tiempo son de
la fuente Symbola, sólo para hacerse una idea: los de verdad se dibujarán gruesos para imprimir.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from frases import palabras, celdas, PLANA, ANCHO
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FU = sys.argv[1]; OUT = sys.argv[2]
C = 64
letra = ImageFont.truetype(f"{FU}/Jost[wght].ttf", int(C*0.55)); letra.set_variation_by_axes([500])
sym = ImageFont.truetype("/usr/share/fonts/truetype/ancient-scripts/Symbola_hint.ttf", int(C*0.62))
ICON = [("☀",(255,200,60)),("⛅",None),("☁",None),("☂",None),("⛈",None),("❄",None),("🌫",None),
        ("🌑",None),("🌓",None),("🌕",(235,235,255)),("🌗",None)]
NOMBRES = ["sol","sol y\nnubes","nubes","lluvia","tormenta","nieve","niebla","luna\nnueva","cuarto\ncreciente","llena","cuarto\nmenguante"]
frase, ampm = palabras(21, 15); lit = set(celdas(frase, ampm))
B = 40; GAP = 0   # sin separación: la fila de iconos va al mismo paso que las letras
W, H = ANCHO*C + 2*B, 11*C + GAP + 2*B
def panel(enc):
    img = Image.new("RGB", (W, H), (150,146,140) if enc else (246,244,239))
    m_on = Image.new("L", (W,H)); m_off = Image.new("L",(W,H)); col = Image.new("RGB",(W,H))
    d_on, d_off, dc = ImageDraw.Draw(m_on), ImageDraw.Draw(m_off), ImageDraw.Draw(col)
    for i,ch in enumerate(PLANA):
        x,y = B+(i%ANCHO+.5)*C, B+(i//ANCHO+.5)*C
        (d_on if enc and i in lit else d_off).text((x,y),ch,font=letra,fill=255,anchor="mm")
        if enc and i in lit:
            ampm_c = i in (PLANA.find("AM"), PLANA.find("AM")+1, PLANA.find("PM"), PLANA.find("PM")+1)
            dc.text((x,y),ch,font=letra,fill=(150,190,255) if ampm_c else (255,236,205),anchor="mm")
    y = B + 10*C + GAP + C/2
    for k,(g,c) in enumerate(ICON):
        x = B+(k+.5)*C
        on = enc and c is not None
        dd = d_on if on else d_off
        if k >= 7:   # lunas dibujadas: lo relleno es lo que se ilumina (hemisferio norte)
            r = C*0.26; bb = [x-r, y-r, x+r, y+r]
            dd.ellipse(bb, outline=255, width=3)
            if k == 8: dd.pieslice(bb, 270, 90, fill=255)     # creciente: mitad derecha
            if k == 9: dd.ellipse(bb, fill=255)
            if k == 10: dd.pieslice(bb, 90, 270, fill=255)    # menguante: mitad izquierda
            if on: dc.ellipse(bb, fill=c)
        else:
            dd.text((x,y),g,font=sym,fill=255,anchor="mm")
            if on: dc.text((x,y),g,font=sym,fill=c,anchor="mm")
    off = (141,137,131) if enc else (222,218,209)
    img.paste(off, mask=m_off.point(lambda v:v*0.75))
    if enc:
        halo = m_on.filter(ImageFilter.GaussianBlur(8))
        img.paste((255,196,120), mask=halo.point(lambda v:min(255,v*1.2)))
        img.paste(col, mask=m_on)
    # raya separadora apenas marcada
    return img
pad=24; t=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",20)
hoja = Image.new("RGB",(2*W+3*pad, H+2*pad+120),(40,40,44)); d=ImageDraw.Draw(hoja)
hoja.paste(panel(False),(pad,pad+30)); hoja.paste(panel(True),(2*pad+W,pad+30))
d.text((pad,pad),"Apagado, de día",font=t,fill=(235,235,235))
d.text((2*pad+W,pad),"Encendido: «son las nueve y cuarto PM», despejado, luna llena, PM en azul",font=t,fill=(235,235,235))
s=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15)
for k,n in enumerate(NOMBRES):
    d.multiline_text((pad+B+(k+.5)*C, pad+30+H+8), n, font=s, fill=(200,200,200), anchor="ma", align="center")
hoja.save(OUT); print(OUT)
