# RelojPalabras

> **🚧 En construcción (work in progress).** Esto es un diseño en marcha, todavía **sin
> construir ni probar**: no hay nada comprado, impreso ni soldado. Las medidas son de partida y
> cambiarán cuando llegue la tira de LEDs y se imprima una muestra. No lo uses como guía
> definitiva todavía.

Reloj de pared que da la hora en palabras: una rejilla de 11 × 11 casillas (10 filas de letras y una de iconos) que se encienden para
formar frases como «SON LAS DOS MENOS CUARTO».

- Unos 42 × 42 cm y 3 cm de fondo, **impreso entero en 3D** (Bambu Lab A1 con AMS), uniones
  incluidas: pasadores de PLA.
- Frente blanco liso: las letras apenas se adivinan hasta que se encienden.
- Tira de LEDs SK6812 RGBW (60 LEDs/m, 2 por casilla) y un **M5Stack AtomS3 Lite** con ESPHome;
  se pone en hora solo por wifi. Brillo automático con un sensor de luz.
- Precisión de 5 minutos, con indicador AM/PM en su propio color.
- Debajo de las letras, **una fila de 11 iconos de colores**: el tiempo que hace (el color dice la
  temperatura) y la fase de la luna. Idea en [`docs/iconos-propuesta.png`](docs/iconos-propuesta.png).

```
E S O N e L A S U N A
D O S i T R E S o A M
C U A T R O C I N C O
S E I S a S I E T E n
O C H O N U E V E P M
l a D I E Z s O N C E
D O C E l Y M E N O S
o V E I N T E D I E Z
V E I N T I C I N C O
M E D I A C U A R T O
☀ ⛅ ☁ ☂ ⛈ ❄ ≋ ○ ◑ ● ◐      ← fila 11: iconos (provisionales)
```

(Las minúsculas son relleno: no se encienden nunca.)

## Diagramas

Todos llevan el aviso «en construcción»: son el plan, no algo ya montado y comprobado.

### 1 · Esquema general
![Esquema general](docs/diagramas/1-esquema-general.svg)

### 2 · Placa perforada
![Placa perforada](docs/diagramas/2-placa.svg)

### 3 · La tira dentro del reloj
![Filas en zigzag](docs/diagramas/3-filas.svg)

### 4 · Corte del reloj
![Corte](docs/diagramas/4-corte.svg)

### 5 · Despiece para imprimir
![Despiece](docs/diagramas/5-despiece.svg)

Hay PNG de cada uno en la misma carpeta, por si se quieren imprimir.

## Materiales

Lista de la compra con enlaces en [`datos/compra.md`](datos/compra.md) (unos 96 €).

## Herramientas

```
python3 herramientas/frases.py         # comprueba que todas las frases caben en la matriz
python3 herramientas/frases.py 13:47   # dibuja qué letras se encienden a esa hora
python3 herramientas/diagramas.py      # regenera los diagramas (SVG)
herramientas/png.sh                    # y sus PNG (usa Chrome sin ventana)
```

## Estado

- [x] Matriz revisada: las 144 frases caben
- [x] Decisiones de diseño y lista de la compra
- [x] Diagramas de montaje (borrador)
- [ ] Cerrar los 11 iconos
- [ ] Comprar y medir la tira
- [ ] Imprimir una muestra de 3 × 3 celdas (grosor del frente, tipografía, fondo de la rejilla)
- [ ] Diseñar las 8 piezas
- [ ] Programa de ESPHome
- [ ] Montaje

Decisiones y detalles en [`CLAUDE.md`](CLAUDE.md).
