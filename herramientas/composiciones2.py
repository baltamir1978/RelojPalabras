"""Composiciones del frente tipo ladrillos y tipo tetris: docs/composiciones-2.png.

Uso: python3 composiciones2.py <carpeta de fuentes con Jost> <salida.png>.
Cada pieza es un conjunto de casillas de la rejilla de 11 × 11 (las juntas van siempre por las
paredes) y su recuadro cabe en la cama de la A1: 250 mm como mucho, con el borde de 25 mm si la
pieza toca el canto.
"""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frases import PLANA  # noqa: E402

N, PASO, BORDE, MAXMM = 11, 100 / 3, 25, 250


def cabe(celdas):
    fs = [f for f, c in celdas]; cs = [c for f, c in celdas]
    w = (max(cs) - min(cs) + 1) * PASO + BORDE * ((min(cs) == 0) + (max(cs) == N - 1))
    h = (max(fs) - min(fs) + 1) * PASO + BORDE * ((min(fs) == 0) + (max(fs) == N - 1))
    return w <= MAXMM and h <= MAXMM


def ladrillos(alturas, largos):
    """Bandas horizontales; cada banda partida en ladrillos con los largos dados."""
    g = [[None] * N for _ in range(N)]
    f0, pieza = 0, 0
    for h, fila in zip(alturas, largos):
        c0 = 0
        for l in fila:
            for f in range(f0, f0 + h):
                for c in range(c0, c0 + l):
                    g[f][c] = pieza
            pieza += 1; c0 += l
        assert c0 == N
        f0 += h
    assert f0 == N
    return g


def tetris(seed):
    """Reparto aleatorio en piezas de casillas que crecen a bloques de 2 × 2 desde semillas.

    Crecer a bloques (y no casilla a casilla) da formas de L, T, S… con brazos gruesos, que es
    lo que hace que parezcan piezas de tetris y no manchas.
    """
    rng = random.Random(seed)
    g = [[None] * N for _ in range(N)]
    n = rng.randint(8, 10)
    libres = [(f, c) for f in range(N) for c in range(N)]
    semillas = rng.sample(libres, n)
    for i, (f, c) in enumerate(semillas):
        g[f][c] = i
    cambio = True
    while cambio:
        cambio = False
        orden = list(range(n)); rng.shuffle(orden)
        for i in orden:
            mias = [(f, c) for f in range(N) for c in range(N) if g[f][c] == i]
            # candidatos: bloques de 2×2 (o 1×2 en los bordes) pegados a la pieza
            cand = []
            for f, c in mias:
                for df, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    for bh, bw in ((2, 2), (1, 2), (2, 1), (1, 1)):
                        f1 = f + df if df >= 0 else f - bh
                        c1 = c + dc if dc >= 0 else c - bw
                        if df == 0: f1 = f - (bh - 1) * rng.randint(0, 1)
                        if dc == 0: c1 = c - (bw - 1) * rng.randint(0, 1)
                        bloque = [(a, b) for a in range(f1, f1 + bh) for b in range(c1, c1 + bw)]
                        if all(0 <= a < N and 0 <= b < N and g[a][b] is None for a, b in bloque):
                            cand.append((bh * bw, bloque))
            if not cand:
                continue
            mayor = max(t for t, _ in cand)
            for _, bloque in rng.sample([x for x in cand if x[0] == mayor], 1):
                if cabe(mias + bloque):
                    for a, b in bloque:
                        g[a][b] = i
                    cambio = True
    if any(g[f][c] is None for f in range(N) for c in range(N)):
        return None
    tam = [sum(row.count(i) for row in g) for i in range(n)]
    if min(tam) < 8:
        return None
    return g if grueso(g) else None


def grueso(g):
    """Cada casilla está en algún cuadrado de 2 × 2 de su misma pieza: brazos de 2 casillas o
    más, sin picos de una casilla, que es lo que hace que parezca una pieza de tetris."""
    for f in range(N):
        for c in range(N):
            if not any(all(0 <= f + a + df < N and 0 <= c + b + dc < N
                           and g[f + a + df][c + b + dc] == g[f][c]
                           for a in (0, 1) for b in (0, 1))
                       for df in (0, -1) for dc in (0, -1)):
                return False
    return True


def tetris_a_mano():
    """Un reparto diseñado: L, J, T e I gruesas, simétrico."""
    filas = ["AAAAAABBBBB",
             "AAAAAABBBBB",
             "AACCCCCCCBB",
             "AACCCCCCCBB",
             "AAFFCCCGGBB",
             "DDFFCCCGGEE",
             "DDFFHHHGGEE",
             "DDFFHHHGGEE",
             "DDDDHHHEEEE",
             "DDDDHHHEEEE",
             "DDDDHHHEEEE"]
    return [list(f) for f in filas]


def tetris_a_mano_2():
    """Otro reparto diseñado, asimétrico: L, J, S, O e I gruesas."""
    filas = ["AAAABBBBCCC",
             "AAAABBBBCCC",
             "AADDDDBBCCC",
             "AADDDDBBEEE",
             "AADDGGGGEEE",
             "FFDDGGGGEEE",
             "FFHHHHGGIII",
             "FFHHHHGGIII",
             "FFFFHHJJIII",
             "FFFFHHJJIII",
             "FFFFHHJJIII"]
    return [list(f) for f in filas]


def dibujar(g, letra):
    C, B = 34, 26
    W = N * C + 2 * B
    img = Image.new("RGB", (W, W), (246, 244, 239)); d = ImageDraw.Draw(img)
    for i in range(121):
        x, y = B + (i % N + .5) * C, B + (i // N + .5) * C
        if i < 110: d.text((x, y), PLANA[i], font=letra, fill=(222, 218, 209), anchor="mm")
        else: d.ellipse([x - 8, y - 8, x + 8, y + 8], outline=(222, 218, 209), width=2)

    def px(v): return 0 if v == 0 else (W if v == N else B + v * C)
    tono = (150, 145, 136)
    for f in range(N):
        for c in range(N):
            if c + 1 < N and g[f][c] != g[f][c + 1]:
                d.line([(px(c + 1), px(f)), (px(c + 1), px(f + 1))], fill=tono, width=3)
            if f + 1 < N and g[f][c] != g[f + 1][c]:
                d.line([(px(c), px(f + 1)), (px(c + 1), px(f + 1))], fill=tono, width=3)
    d.rectangle([0, 0, W - 1, W - 1], outline=tono, width=3)
    return img


if __name__ == "__main__":
    letra = ImageFont.truetype(sys.argv[1] + "/Jost[wght].ttf", 19); letra.set_variation_by_axes([500])
    props = [
        ("Ladrillos A", ladrillos([4, 3, 4], [[6, 5], [3, 5, 3], [5, 6]])),
        ("Ladrillos B", ladrillos([3, 3, 3, 2], [[6, 5], [3, 5, 3], [5, 6], [2, 5, 4]])),
        ("Ladrillos C", ladrillos([2, 2, 2, 2, 2, 1], [[4, 4, 3], [2, 4, 5], [4, 4, 3],
                                                     [2, 4, 5], [4, 4, 3], [6, 5]])),
    ]
    props.append(("Tetris a mano 1", tetris_a_mano()))
    props.append(("Tetris a mano 2", tetris_a_mano_2()))
    for _, g in props[3:]:
        assert grueso(g), "pieza con picos de una casilla"
    t = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
    W = N * 34 + 52
    hoja = Image.new("RGB", (3 * W + 80, 2 * (W + 40) + 20), (40, 40, 44))  # 3 + 2 propuestas
    for k, (nombre, g) in enumerate(props):
        piezas = len({x for fila in g for x in fila})
        for i in {x for fila in g for x in fila}:
            assert cabe([(f, c) for f in range(N) for c in range(N) if g[f][c] == i])
        x0, y0 = 20 + (k % 3) * (W + 20), 20 + (k // 3) * (W + 40)
        hoja.paste(dibujar(g, letra), (x0, y0 + 28))
        ImageDraw.Draw(hoja).text((x0, y0 + 2), f"{nombre}  ·  {piezas} piezas", font=t,
                                  fill=(235, 235, 235))
    hoja.save(sys.argv[2])
    print(sys.argv[2])
