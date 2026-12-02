#!/usr/bin/env python3
"""Dibuja los diagramas de montaje en docs/diagramas/*.svg.

Se generan desde aquí (y no a mano en un editor) para que cambiar una medida —cuando llegue
la tira y se mida de verdad— sea tocar un número y volver a ejecutar. Los PNG se sacan de los
SVG con Chrome sin ventana (ver al final).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "diagramas"

# Medidas del reloj (mm). Cambiarlas aquí cuando se mida la tira.
PASO = 100 / 3          # 33,3 mm por celda: 2 LEDs de una tira de 60/m
COLS, FILAS = 11, 11   # 10 filas de letras + 1 de iconos
BORDE = 25
ANCHO = COLS * PASO + 2 * BORDE
ALTO = FILAS * PASO + 2 * BORDE

ROJO, NEGRO, VERDE, AZUL, GRIS = "#d62828", "#222222", "#1a9e5c", "#2463b0", "#8a8a8a"
FUENTE = "font-family='Inter, DejaVu Sans, Arial, sans-serif'"


class Svg:
    def __init__(self, w, h, titulo):
        self.w, self.h, self.p = w, h, []
        self.rect(0, 0, w, h, fill="white", stroke="none")
        self.text(30, 48, titulo, size=28, weight="bold")
        # Aviso de que nada de esto está probado todavía.
        self.rect(w - 330, 22, 300, 36, fill="#fff3cd", stroke="#e0a800", rx=6)
        self.text(w - 180, 46, "EN CONSTRUCCIÓN · sin probar", size=15, weight="bold",
                  anchor="middle", fill="#8a6100")

    def add(self, s):
        self.p.append(s)

    def rect(self, x, y, w, h, fill="none", stroke=NEGRO, sw=2, rx=0, dash=None):
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.add(f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx}' "
                 f"fill='{fill}' stroke='{stroke}' stroke-width='{sw}'{d}/>")

    def line(self, pts, color=NEGRO, sw=3, dash=None, arrow=False):
        d = f" stroke-dasharray='{dash}'" if dash else ""
        m = f" marker-end='url(#fl{color[1:]})'" if arrow else ""
        path = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f"<polyline points='{path}' fill='none' stroke='{color}' stroke-width='{sw}' "
                 f"stroke-linejoin='round' stroke-linecap='round'{d}{m}/>")

    def dot(self, x, y, color=NEGRO, r=5):
        self.add(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{color}'/>")

    def text(self, x, y, s, size=16, weight="normal", anchor="start", fill=NEGRO, italic=False):
        st = " font-style='italic'" if italic else ""
        for i, linea in enumerate(s.split("\n")):
            self.add(f"<text x='{x:.1f}' y='{y + i * size * 1.3:.1f}' {FUENTE} font-size='{size}' "
                     f"font-weight='{weight}' text-anchor='{anchor}' fill='{fill}'{st}>"
                     f"{linea.replace('&', '&amp;').replace('<', '&lt;')}</text>")

    def caja(self, x, y, w, h, titulo, sub="", fill="#f4f6f8", stroke=NEGRO):
        self.rect(x, y, w, h, fill=fill, stroke=stroke, rx=10)
        self.text(x + w / 2, y + 30, titulo, size=18, weight="bold", anchor="middle")
        if sub:
            self.text(x + w / 2, y + 54, sub, size=14, anchor="middle", fill="#444")

    def leyenda(self, x, y, items):
        for i, (color, txt, dash) in enumerate(items):
            yy = y + i * 28
            self.line([(x, yy), (x + 46, yy)], color, 4, dash)
            self.text(x + 58, yy + 5, txt, size=15)

    def save(self, nombre):
        marcadores = "".join(
            f"<marker id='fl{c[1:]}' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='6' "
            f"markerHeight='6' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' "
            f"fill='{c}'/></marker>" for c in (ROJO, NEGRO, VERDE, AZUL, GRIS))
        svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{self.w}' height='{self.h}' "
               f"viewBox='0 0 {self.w} {self.h}'><defs>{marcadores}</defs>"
               + "".join(self.p) + "</svg>\n")
        (OUT / f"{nombre}.svg").write_text(svg)


def esquema_general():
    s = Svg(1400, 860, "1 · Esquema general: qué se conecta con qué")
    # Bloques
    s.caja(40, 120, 230, 110, "Fuente Mean Well", "GST25E05 · 5 V · 4 A")
    s.caja(360, 120, 200, 110, "Clavija de panel", "DC-022B · 5,5 × 2,1 mm")
    s.caja(980, 70, 380, 340, "Tira LED (dentro del reloj)", "11 filas × 22 LEDs · SK6812 RGBW",
           fill="#fff8ec")
    s.caja(40, 560, 260, 200, "M5Stack AtomS3 Lite", "pines de abajo")
    s.caja(420, 470, 380, 290, "Placa perforada", "3 × 7 cm · junto al AtomS3", fill="#eef6ff")
    s.caja(40, 330, 260, 110, "Unit Light", "sensor de luz BH1750")

    # Alimentación: fuente → clavija
    s.line([(270, 160), (360, 160)], ROJO, 5)
    s.line([(270, 195), (360, 195)], NEGRO, 5)
    s.text(315, 150, "+5 V", size=14, anchor="middle", fill=ROJO)
    s.text(315, 215, "GND", size=14, anchor="middle")

    # Clavija → condensador → buses de la tira
    s.line([(560, 160), (980, 160)], ROJO, 5)
    s.line([(560, 195), (980, 195)], NEGRO, 5)
    s.text(1000, 165, "5 V (bus rojo)", size=15, fill=ROJO)
    s.text(1000, 200, "GND (bus negro)", size=15)
    # Condensador
    cx = 660
    s.dot(cx, 160, ROJO); s.dot(cx + 40, 195, NEGRO)
    s.line([(cx, 160), (cx, 250)], ROJO, 3)
    s.line([(cx, 195), (cx + 40, 195), (cx + 40, 290)], NEGRO, 3)
    s.rect(cx - 25, 250, 90, 40, fill="#fffbe6", stroke=NEGRO, rx=6)
    s.text(cx + 20, 276, "1000 µF", size=15, weight="bold", anchor="middle")
    s.text(cx + 20, 312, "condensador: la pata larga (+) al rojo,\nla franja blanca (−) al negro",
           size=13, anchor="middle", fill="#444")

    # 5 V y GND al AtomS3 (desde los buses)
    s.dot(860, 160, ROJO); s.dot(900, 195, NEGRO)
    s.line([(860, 160), (860, 420), (330, 420), (330, 640), (300, 640)], ROJO, 4)
    s.line([(900, 195), (900, 440), (350, 440), (350, 680), (300, 680)], NEGRO, 4)
    s.text(285, 645, "5V", size=15, weight="bold", anchor="end", fill=ROJO)
    s.text(285, 685, "GND", size=15, weight="bold", anchor="end")
    s.text(285, 725, "G5", size=15, weight="bold", anchor="end", fill=VERDE)

    # Placa: alimentación del chip
    s.dot(860, 420, ROJO); s.dot(900, 440, NEGRO)
    s.line([(860, 420), (860, 520), (800, 520)], ROJO, 3)
    s.line([(900, 440), (900, 545), (800, 545)], NEGRO, 3)

    # Datos: G5 → 74AHCT125 → 330 Ω → DIN fila 1
    s.line([(300, 720), (470, 720), (470, 640), (500, 640)], VERDE, 4)
    s.rect(500, 590, 130, 110, fill="white", stroke=NEGRO, rx=6)
    s.text(565, 635, "74AHCT125", size=15, weight="bold", anchor="middle")
    s.text(565, 657, "3,3 V → 5 V", size=13, anchor="middle", fill="#444")
    s.text(565, 680, "(ver diagrama 2)", size=12, anchor="middle", fill="#666", italic=True)
    s.line([(630, 640), (670, 640)], VERDE, 4)
    s.rect(670, 625, 70, 30, fill="#fffbe6", stroke=NEGRO, rx=4)
    s.text(705, 646, "330 Ω", size=14, weight="bold", anchor="middle")
    s.line([(740, 640), (940, 640), (940, 360), (980, 360)], VERDE, 4, arrow=True)
    s.text(1000, 365, "DIN de la fila 1 (entrada de datos)", size=15, fill=VERDE)
    s.text(1000, 395, "conector JST de 3 pines que trae la tira", size=13, fill="#555",
           italic=True)

    # Unit Light por Grove
    s.line([(170, 440), (170, 560)], AZUL, 6)
    s.text(185, 495, "cable Grove\n(viene con el sensor)", size=14, fill=AZUL)

    # Notas
    s.text(420, 795, "Los tres GND (fuente, AtomS3 y tira) tienen que estar unidos.", size=15,
           weight="bold")
    s.text(420, 820, "Con la fuente conectada, no enchufar el USB del AtomS3: se programa la "
           "primera vez sin la fuente y luego por wifi.", size=14, fill="#444")
    s.leyenda(1000, 470, [(ROJO, "+5 V", None), (NEGRO, "GND (tierra)", None),
                          (VERDE, "datos de los LEDs", None), (AZUL, "Grove (I2C)", None)])
    s.text(1000, 610, "El nombre de cada pin del AtomS3\nviene serigrafiado en la placa:\n"
           "comprobarlo antes de soldar.", size=14, fill="#444")
    s.save("1-esquema-general")


def placa():
    s = Svg(1300, 820, "2 · Placa perforada: el 74AHCT125 y la resistencia")
    # Chip DIP-14 visto desde arriba
    x0, y0, pw, ph = 440, 170, 300, 400
    s.rect(x0, y0, pw, ph, fill="#2b2b2b", stroke=NEGRO, rx=8)
    s.add(f"<path d='M{x0 + pw / 2 - 22},{y0} a22,22 0 0,0 44,0' fill='white'/>")
    s.text(x0 + pw / 2, y0 + ph / 2 - 10, "74AHCT125", size=20, weight="bold", anchor="middle",
           fill="white")
    s.text(x0 + pw / 2, y0 + ph / 2 + 18, "visto desde arriba", size=14, anchor="middle",
           fill="#ccc")
    s.text(x0 + pw / 2, y0 - 14, "la muesca (o un punto) marca el lado del pin 1", size=14,
           anchor="middle", fill="#444")
    s.dot(x0 + 22, y0 + 22, "white", 5)
    izq = ["1OE", "1A", "1Y", "2OE", "2A", "2Y", "GND"]
    der = ["VCC", "4OE", "4A", "4Y", "3OE", "3A", "3Y"]
    conex_izq = {
        1: ("a GND", NEGRO, "activa la salida 1 (se activa con 0)"),
        2: ("← G5 del AtomS3", VERDE, "entrada de datos (3,3 V)"),
        3: ("→ 330 Ω → DIN de la fila 1", VERDE, "salida de datos (5 V)"),
        4: ("a 5 V", ROJO, "canal 2 apagado"),
        5: ("a GND", NEGRO, "entrada sin usar"),
        6: ("sin conectar", GRIS, ""),
        7: ("a GND", NEGRO, "tierra del chip"),
    }
    conex_der = {
        14: ("a 5 V", ROJO, "alimentación del chip"),
        13: ("a 5 V", ROJO, "canal 4 apagado"),
        12: ("a GND", NEGRO, "entrada sin usar"),
        11: ("sin conectar", GRIS, ""),
        10: ("a 5 V", ROJO, "canal 3 apagado"),
        9: ("a GND", NEGRO, "entrada sin usar"),
        8: ("sin conectar", GRIS, ""),
    }
    for i in range(7):
        y = y0 + 45 + i * 52
        # izquierda: pines 1-7
        n = i + 1
        s.rect(x0 - 26, y - 9, 26, 18, fill="#c0c0c0", stroke=NEGRO, sw=1)
        s.text(x0 + 12, y + 5, f"{n} {izq[i]}", size=14, fill="white")
        t, c, sub = conex_izq[n]
        s.line([(x0 - 26, y), (x0 - 90, y)], c, 4, dash="6,5" if c == GRIS else None)
        s.text(x0 - 100, y + 5, t, size=16, weight="bold", anchor="end", fill=c)
        if sub:
            s.text(x0 - 100, y + 24, sub, size=12, anchor="end", fill="#666")
        # derecha: pines 14-8
        n = 14 - i
        s.rect(x0 + pw, y - 9, 26, 18, fill="#c0c0c0", stroke=NEGRO, sw=1)
        s.text(x0 + pw - 12, y + 5, f"{der[i]} {n}", size=14, anchor="end", fill="white")
        t, c, sub = conex_der[n]
        s.line([(x0 + pw + 26, y), (x0 + pw + 90, y)], c, 4, dash="6,5" if c == GRIS else None)
        s.text(x0 + pw + 100, y + 5, t, size=16, weight="bold", fill=c)
        if sub:
            s.text(x0 + pw + 100, y + 24, sub, size=12, fill="#666")

    s.text(40, 640, "Sólo se usa el canal 1 del chip (pines 1, 2 y 3). A los otros tres se les "
           "atan las entradas a GND y se apagan sus salidas,", size=15)
    s.text(40, 662, "para que no oscilen ni se calienten.", size=15)
    s.text(40, 700, "Primero probar SIN el chip: G5 → 330 Ω → DIN directamente. Si los LEDs "
           "parpadean o salen colores raros, se pone el chip.", size=15, weight="bold")
    s.text(40, 740, "En la misma placa va el condensador de 1000 µF entre 5 V y GND (pata larga "
           "al 5 V) y la resistencia de 330 Ω pegada al cable que va a la tira.", size=15)
    s.save("2-placa")


def filas():
    s = Svg(1500, 1170, "3 · La tira dentro del reloj: filas en zigzag y alimentación por los lados")
    x0, y0, paso_y = 260, 150, 78
    ancho = 900
    leds = 22
    for f in range(FILAS):
        y = y0 + f * paso_y
        derecha = f % 2 == 0
        s.rect(x0, y - 14, ancho, 28, fill="#fafafa", stroke="#bbb", sw=1, rx=4)
        for k in range(leds):
            x = x0 + 20 + k * (ancho - 40) / (leds - 1)
            s.rect(x - 7, y - 7, 14, 14, fill="#ffe9a8", stroke="#c89b00", sw=1, rx=2)
        # flecha de sentido de los datos
        xa, xb = (x0 + 380, x0 + 520) if derecha else (x0 + 520, x0 + 380)
        s.line([(xa, y - 24), (xb, y - 24)], VERDE, 3, arrow=True)
        s.text(x0 + ancho / 2 + (90 if derecha else -90), y - 20, "datos", size=12,
               anchor="middle", fill=VERDE)
        s.text(x0 - 150, y + 5, f"fila {f + 1}", size=16, weight="bold")
        if f == FILAS - 1:
            s.text(x0 - 150, y + 24, "(iconos)", size=13, fill="#666")
        # entrada y salida
        if f < FILAS - 1:
            xs = x0 + ancho if derecha else x0
            dx = 26 if derecha else -26
            s.line([(xs, y), (xs + dx, y), (xs + dx, y + paso_y), (xs, y + paso_y)], VERDE, 4,
                   arrow=True)
        # derivaciones de alimentación en los dos extremos
        for xe, xb_ in ((x0, x0 - 80), (x0 + ancho, x0 + ancho + 80)):
            s.line([(xe, y - 6), (xb_ + (0 if xe == x0 else 0), y - 6)], ROJO, 2)
            s.line([(xe, y + 6), (xb_ + (-14 if xe == x0 else 14), y + 6)], NEGRO, 2)
            s.dot(xb_, y - 6, ROJO, 4)
            s.dot(xb_ + (-14 if xe == x0 else 14), y + 6, NEGRO, 4)
    # buses verticales
    ytop, ybot = y0 - 50, y0 + (FILAS - 1) * paso_y + 40
    for xb_, d in ((x0 - 80, -14), (x0 + ancho + 80, 14)):
        s.line([(xb_, ytop), (xb_, ybot)], ROJO, 6)
        s.line([(xb_ + d, ytop), (xb_ + d, ybot)], NEGRO, 6)
    s.text(x0 - 87, ybot + 24, "bus izquierdo", size=14, anchor="middle")
    s.text(x0 + ancho + 87, ybot + 24, "bus derecho", size=14, anchor="middle")
    # entrada de datos y de alimentación
    s.line([(30, y0 - 40), (x0 - 40, y0 - 40), (x0 - 40, y0), (x0, y0)], VERDE, 4, arrow=True)
    s.text(30, y0 - 80, "DIN fila 1\n(desde la placa)", size=14, fill=VERDE, weight="bold")
    s.text(x0 + ancho + 140, y0 + 5, "los buses vienen\nde la clavija y el\ncondensador "
           "(diagrama 1)", size=14, fill="#444")
    s.text(x0 + ancho - 380, ybot + 24, "la fila 11 termina en su extremo derecho", size=13, fill="#666", italic=True)

    yl = ybot + 90
    s.leyenda(260, yl, [(ROJO, "5 V: bus de 20 AWG; derivación a cada fila de 22 AWG", None),
                         (NEGRO, "GND: igual", None),
                         (VERDE, "datos: 10 puentes cortos de 22 AWG, alternando lados", None)])
    s.text(900, yl + 5, "Cada fila: 22 LEDs (2 por letra), cortada por sus marcas.", size=15)
    s.text(900, yl + 33, "Las flechas impresas en la tira tienen que seguir el zigzag.", size=15)
    s.text(900, yl + 61, "Sin soldaduras de fábrica dentro de una fila.", size=15)
    s.save("3-filas")


def corte():
    s = Svg(1400, 580, "4 · Corte del reloj, de canto (las medidas son de partida)")
    k = 8          # px por mm
    x0, y_frente = 120, 150
    celdas = 2
    w = celdas * PASO * k
    fondo = 22     # rejilla
    capa = 14      # px por capa del frente: dibujado más grueso de lo real para que se vea
    s.rect(x0, y_frente, w, capa, fill="#ffffff", stroke=NEGRO, sw=1.5)
    lw = 14 * k
    for c in range(celdas):
        cx = x0 + (c + 0.5) * PASO * k
        s.rect(x0 + c * PASO * k, y_frente + capa, (PASO * k - lw) / 2, capa, fill=NEGRO,
               stroke=NEGRO, sw=1)
        s.rect(cx - lw / 2, y_frente + capa, lw, capa, fill="#f3e9cf", stroke=NEGRO, sw=1)
        s.rect(cx + lw / 2, y_frente + capa, (PASO * k - lw) / 2, capa, fill=NEGRO,
               stroke=NEGRO, sw=1)
    yr = y_frente + 2 * capa
    for c in range(celdas + 1):
        xp = x0 + c * PASO * k - 0.6 * k
        s.rect(xp, yr, 1.2 * k, (fondo - 3) * k, fill="#333", stroke=NEGRO, sw=1)
        s.rect(xp, yr + (fondo - 3) * k, 1.2 * k, 3 * k, fill="none", stroke="#999", sw=1,
               dash="4,3")
    yt = yr + fondo * k
    s.rect(x0 - 40, yt, w + 80, 3 * k, fill="#f4f4f4", stroke=NEGRO, sw=1.5)
    s.rect(x0 - 20, yt - 0.6 * k, w + 40, 1.4 * k, fill="#f7f7f7", stroke=NEGRO, sw=1)
    for c in range(celdas):
        for j in (0.25, 0.75):
            xl = x0 + (c + j) * PASO * k
            s.rect(xl - 2.5 * k, yt - 2.2 * k, 5 * k, 1.6 * k, fill="#ffe9a8", stroke="#c89b00",
                   sw=1)
            for a in (-28, 0, 28):
                s.line([(xl, yt - 2.4 * k), (xl + a, yt - 9 * k)], "#e8b400", 1.5, dash="3,4")
    for xp in (x0 - 30, x0 + w + 10):
        s.add(f"<path d='M{xp},{yt} l0,{-2.6 * k} l{20 if xp < x0 else -20},0' fill='none' "
              f"stroke='#bbb' stroke-width='5'/>")

    xr = x0 + w + 110

    def rotulo(y_obj, y_txt, txt, x_obj=None):
        x_obj = x_obj if x_obj is not None else x0 + w
        s.line([(x_obj + 6, y_obj), (xr - 30, y_txt), (xr - 10, y_txt)], GRIS, 1.5)
        s.text(xr, y_txt + 5, txt, size=15)

    rotulo(y_frente + capa / 2, y_frente - 30,
           "cara vista: 2–4 capas de PLA blanco (0,4–0,6 mm), seguida en toda la cara")
    rotulo(y_frente + 1.5 * capa, y_frente + 20,
           "detrás: PLA negro alrededor de la letra y PLA natural dentro (~0,6 mm)")
    rotulo(yr + 9 * k, yr + 9 * k, "paredes interiores en NEGRO (1,2 mm, ~22 mm): que la luz no pase a la de al lado")
    rotulo(yt - 1.4 * k, yt - 40, "LEDs (2 por celda) mirando al frente, tira dentro de un canal")
    rotulo(yt - 1.4 * k, yt - 5, "pestañas impresas que sujetan la tira", x_obj=x0 + w + 10)
    rotulo(yt + 1.5 * k, yt + 30, "trasera impresa en BLANCO, ~3 mm, con canal de 0,5–1 mm")
    s.text(x0 + PASO * k * 0.5, yr + 8 * k, "celda", size=14, anchor="middle", fill="#666")
    s.text(x0 + PASO * k * 0.5, y_frente + 2 * capa + 22, "letra", size=13, anchor="middle",
           fill="#9a7a2a")
    s.line([(x0, y_frente - 30), (x0 + PASO * k, y_frente - 30)], GRIS, 1.5)
    s.text(x0 + PASO * k / 2, y_frente - 38, "33,3 mm", size=14, anchor="middle", fill="#444")
    s.text(x0 - 50, yr + (fondo - 1.5) * k + 5, "muesca", size=13, anchor="end", fill="#666")
    s.line([(x0 - 45, yr + (fondo - 1.5) * k), (x0 - 8, yr + (fondo - 1.5) * k)], GRIS, 1.5)

    s.text(40, 450, "El frente está dibujado más grueso de lo que es para que se vean sus capas "
           "(en realidad mide ~1,2 mm).", size=15, fill="#444", italic=True)
    s.text(40, 478, "La muesca de abajo de cada pared vertical (ancho de tira + 1 mm, unos 3 mm de "
           "alto) deja pasar la tira por debajo de la rejilla.", size=15)
    s.text(40, 506, "El grosor de la capa blanca, la altura de la letra y el fondo de la rejilla "
           "se deciden con la muestra de 3 × 3 celdas.", size=15)
    s.text(40, 534, "Fondo total del reloj: unos 30 mm. Por fuera todo blanco (cara, cantos y "
           "trasera); el negro sólo en las paredes interiores.", size=15, weight="bold")
    s.save("4-corte")


def reparto(trasera):
    """Pieza de cada casilla (fila, columna) en el despiece en molinillo.

    Cuatro rectángulos de 6 × 5 y 5 × 6 casillas giran alrededor de la casilla central, que se
    queda una de ellas. Así ninguna junta cruza el reloj de lado a lado (se reparten como los
    ladrillos de una pared) y cada pieza cabe en la cama: 6 casillas + borde = 225 mm.
    La trasera es el molinillo al revés, de modo que sus juntas caen a una casilla de las del
    frente y cada pieza de la trasera tapa juntas del frente.
    """
    g = [[None] * COLS for _ in range(FILAS)]
    for f in range(FILAS):
        for c in range(COLS):
            if not trasera:
                if f <= 4 and c <= 5: p = "A"
                elif f <= 5 and c >= 6: p = "B"
                elif f >= 6 and c >= 5: p = "C"
                elif f >= 5 and c <= 4: p = "D"
                else: p = "A"            # la casilla central
            else:
                if f <= 5 and c <= 4: p = "E"
                elif f <= 4 and c >= 5: p = "F"
                elif f >= 5 and c >= 6: p = "G"
                elif f >= 6 and c <= 5: p = "H"
                else: p = "F"
            g[f][c] = p
    return g


def medidas(g, pieza):
    fs = [f for f in range(FILAS) for c in range(COLS) if g[f][c] == pieza]
    cs = [c for f in range(FILAS) for c in range(COLS) if g[f][c] == pieza]
    w = (max(cs) - min(cs) + 1) * PASO + BORDE * ((min(cs) == 0) + (max(cs) == COLS - 1))
    h = (max(fs) - min(fs) + 1) * PASO + BORDE * ((min(fs) == 0) + (max(fs) == FILAS - 1))
    return w, h, sum(fs) / len(fs), sum(cs) / len(cs)


def despiece():
    s = Svg(1500, 960, "5 · Despiece en molinillo (cama de la A1: 256 × 256 mm)")
    k = 1.55
    tonos = {"A": "#fde2e2", "B": "#fff1cc", "C": "#dff3e4", "D": "#dde9fb",
             "E": "#fde2e2", "F": "#fff1cc", "G": "#dff3e4", "H": "#dde9fb"}
    for idx, (titulo, tras) in enumerate((("Frente + rejilla: 4 piezas que se pegan entre sí",
                                          False),
                                         ("Trasera: el molinillo al revés", True))):
        g = reparto(tras)
        ox, oy = 60 + idx * 730, 130
        s.text(ox, oy - 15, titulo, size=19, weight="bold")
        W, H = ANCHO * k, ALTO * k

        def cx(c):    # borde izquierdo de la columna c, en px; el borde exterior se suma fuera
            return ox + (BORDE + c * PASO) * k if 0 < c < COLS else (ox if c == 0 else ox + W)

        def cy(f):
            return oy + (BORDE + f * PASO) * k if 0 < f < FILAS else (oy if f == 0 else oy + H)

        for f in range(FILAS):
            for c in range(COLS):
                s.rect(cx(c), cy(f), cx(c + 1) - cx(c), cy(f + 1) - cy(f), fill=tonos[g[f][c]],
                       stroke="#d6d6d6", sw=0.8)
        # juntas: donde cambia de pieza
        color = ROJO if not tras else AZUL
        for f in range(FILAS):
            for c in range(COLS - 1):
                if g[f][c] != g[f][c + 1]:
                    s.line([(cx(c + 1), cy(f)), (cx(c + 1), cy(f + 1))], color, 4)
        for f in range(FILAS - 1):
            for c in range(COLS):
                if g[f][c] != g[f + 1][c]:
                    s.line([(cx(c), cy(f + 1)), (cx(c + 1), cy(f + 1))], color, 4)
        s.rect(ox, oy, W, H, stroke=NEGRO, sw=2.5)
        if tras:   # juntas del frente encima, finas, para ver que no coinciden
            gf = reparto(False)
            for f in range(FILAS):
                for c in range(COLS - 1):
                    if gf[f][c] != gf[f][c + 1]:
                        s.line([(cx(c + 1), cy(f)), (cx(c + 1), cy(f + 1))], ROJO, 1.5, dash="4,4")
            for f in range(FILAS - 1):
                for c in range(COLS):
                    if gf[f][c] != gf[f + 1][c]:
                        s.line([(cx(c), cy(f + 1)), (cx(c + 1), cy(f + 1))], ROJO, 1.5, dash="4,4")
        for pz in sorted(set(x for fila in g for x in fila)):
            w, h, fm, cm = medidas(g, pz)
            x, y = cx(int(cm)) + PASO * k * (cm % 1 + 0.5), cy(int(fm)) + PASO * k * (fm % 1 + 0.5)
            s.text(x, y - 4, pz, size=26, weight="bold", anchor="middle", fill=color)
            s.text(x, y + 20, f"{w:.0f} × {h:.0f} mm", size=14, anchor="middle", fill="#333")
        s.text(ox + W / 2, oy + H + 30, f"total {ANCHO:.0f} × {ALTO:.0f} mm (la fila de abajo es "
               "la de iconos)", size=14, anchor="middle", fill="#444")
    s.text(60, 850, "Ninguna junta cruza el reloj entero: van por las paredes de la rejilla (entre "
           "letras) y se cortan como los ladrillos de una pared, así no hay una línea débil.",
           size=15)
    s.text(60, 876, "La trasera gira al revés: sus juntas (azul) caen a una casilla de las del "
           "frente (rojo discontinuo), y cada pieza de la trasera tapa juntas del frente.", size=15)
    s.text(60, 902, "Medidas: el recuadro de cada pieza, con el borde exterior incluido; todas "
           "caben en la cama. Uniones: pasadores de PLA y pegamento.", size=15)
    s.text(60, 928, "La trasera se une al frente a presión, sin pegamento, para poder abrirlo.",
           size=15)
    s.save("5-despiece")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for f in (esquema_general, placa, filas, corte, despiece):
        f()
    print("SVG en", OUT)
    # PNG: for f in docs/diagramas/*.svg; do google-chrome --headless --disable-gpu
    #   --screenshot="${f%.svg}.png" --window-size=W,H "file://$PWD/$f"; done
