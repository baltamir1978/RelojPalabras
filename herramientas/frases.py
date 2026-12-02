#!/usr/bin/env python3
"""Qué letras de la matriz se encienden a cada hora.

Es la referencia de la lógica del reloj: el programa del AtomS3 (ESPHome) tiene que dar
lo mismo que esto. Ejecutado sin argumentos comprueba que las 144 frases (12 horas × 12
pasos de 5 minutos) caben en la matriz leyendo en orden y enseña qué letras sobran.
Con una hora («python3 frases.py 13:47») dibuja la matriz encendida.
"""
import sys
from pathlib import Path

FILAS = (Path(__file__).resolve().parent.parent / "datos" / "matriz.txt").read_text().split()
ANCHO = len(FILAS[0])
PLANA = "".join(FILAS)

HORAS = ["DOCE", "UNA", "DOS", "TRES", "CUATRO", "CINCO",
         "SEIS", "SIETE", "OCHO", "NUEVE", "DIEZ", "ONCE"]
MINUTOS = {0: [], 5: ["Y", "CINCO"], 10: ["Y", "DIEZ"], 15: ["Y", "CUARTO"],
           20: ["Y", "VEINTE"], 25: ["Y", "VEINTICINCO"], 30: ["Y", "MEDIA"],
           35: ["MENOS", "VEINTICINCO"], 40: ["MENOS", "VEINTE"],
           45: ["MENOS", "CUARTO"], 50: ["MENOS", "DIEZ"], 55: ["MENOS", "CINCO"]}


def palabras(h, m):
    """Frase para la hora h (0–23) y el minuto m, redondeando hacia abajo a 5 minutos.

    Desde el minuto 35 se cuenta hacia la hora siguiente («las tres menos veinte»).
    AM/PM va aparte: es un indicador, no forma parte de la frase leída en orden.
    """
    m5 = m - m % 5
    h12 = (h + (1 if m5 >= 35 else 0)) % 12
    inicio = ["ES", "LA"] if h12 == 1 else ["SON", "LAS"]
    # AM/PM sale de la hora real: a las 11:40 es «las doce menos veinte» pero aún AM.
    return inicio + [HORAS[h12]] + MINUTOS[m5], ("AM" if h < 12 else "PM")


def celdas(frase, ampm):
    """Índices (fila*ANCHO + columna) de las letras que se encienden.

    Cada palabra se busca después de la anterior y sin partirse entre filas, que es
    como se lee el reloj; así «DIEZ» de la hora y «DIEZ» de los minutos no se confunden.
    """
    out, pos = [], 0
    for p in frase:
        i = PLANA.find(p, pos)
        while i >= 0 and i // ANCHO != (i + len(p) - 1) // ANCHO:
            i = PLANA.find(p, i + 1)
        if i < 0:
            raise ValueError(f"«{p}» no cabe después de la posición {pos}")
        out += range(i, i + len(p))
        pos = i + len(p)
    i = PLANA.find(ampm)
    return out + [i, i + 1]


def dibujar(encendidas):
    return "\n".join(" ".join(PLANA[f * ANCHO + c] if f * ANCHO + c in encendidas else "·"
                              for c in range(ANCHO)) for f in range(len(FILAS)))


def comprobar():
    usadas, maximo = set(), 0
    for h in range(24):
        for m in range(0, 60, 5):
            c = celdas(*palabras(h, m))
            usadas |= set(c)
            maximo = max(maximo, len(c))
    sobran = len(PLANA) - len(usadas)
    print(f"144 frases correctas; como mucho {maximo} letras encendidas; sobran {sobran} letras:")
    print("\n".join(" ".join(PLANA[f * ANCHO + c] if f * ANCHO + c in usadas
                             else PLANA[f * ANCHO + c].lower() for c in range(ANCHO))
                    for f in range(len(FILAS))))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        h, m = map(int, sys.argv[1].split(":"))
        frase, ampm = palabras(h, m)
        print(" ".join(frase), ampm)
        print(dibujar(set(celdas(frase, ampm))))
    else:
        comprobar()
