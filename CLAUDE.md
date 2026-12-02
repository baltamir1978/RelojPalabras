# RelojPalabras

Reloj de pared que da la hora en español encendiendo letras de una matriz de 11 × 10
(«SON LAS DOS MENOS CUARTO»). Todo impreso en 3D (Bambu Lab A1 con AMS) y con un M5Stack
AtomS3 Lite. Empezó el 2-dic-2026 a partir de `datos/Reloj.xlsx`, la matriz que hizo Bruno.

No es una app de Android: lo de `~/Proyectos/CLAUDE.md` sobre Gradle, Play o firma no aplica.
Sí aplica el estilo: español, explicar el porqué y no publicar datos personales si algún día
va a GitHub (de momento no es un repositorio git).

## Qué hay

| Fichero | Qué es |
|---|---|
| `datos/Reloj.xlsx` | La matriz original de Bruno (la «O» de A8 en rojo es un error suyo, no significa nada) |
| `datos/matriz.txt` | La misma matriz en texto: la fuente de verdad para el programa y el diseño |
| `docs/tipografias.png`, `herramientas/tipografias.py` | Muestras de tipografías para el frente |
| `docs/diagramas/` | Diagramas de montaje (SVG + PNG), generados con `herramientas/diagramas.py` y `herramientas/png.sh`: se cambian las medidas en el script, nunca a mano. Llevan el aviso «en construcción» hasta que el reloj esté montado y probado |
| `datos/compra.md` | Lista de la compra con enlaces y precios |
| `herramientas/frases.py` | Qué letras se encienden a cada hora. Sin argumentos comprueba las 144 frases; con `13:47` dibuja la matriz encendida. El programa del reloj tiene que dar lo mismo |

## La matriz

```
E S O N e L A S U N A      ES / SON · LA / LAS · UNA
D O S i T R E S o A M      DOS · TRES · AM
C U A T R O C I N C O      CUATRO · CINCO
S E I S a S I E T E n      SEIS · SIETE
O C H O N U E V E P M      OCHO · NUEVE · PM
l a D I E Z s O N C E      DIEZ · ONCE
D O C E l Y M E N O S      DOCE · Y · MENOS
o V E I N T E D I E Z      VEINTE · DIEZ (minutos)
V E I N T I C I N C O      VEINTICINCO / CINCO (minutos)
M E D I A C U A R T O      MEDIA · CUARTO
```

- 110 letras; **10 de relleno** (minúsculas) que no se encienden nunca, pero llevan LED
  igual para que la tira sea un zigzag continuo de 110.
- Precisión de 5 minutos, redondeando hacia abajo. **Sin los 4 puntos de minutos** (Bruno no
  los quiere).
- Desde el minuto 35 se cuenta hacia la hora siguiente. AM/PM es un indicador y sale de la
  hora real (a las 11:40, «las doce menos veinte» y AM).
- Como mucho se encienden 30 letras («SON LAS DOCE MENOS VEINTICINCO» + PM).
- **AM y PM, en su propio color** (idea de Bruno), distinto del de la hora, para que no se lean
  como parte de la frase. Colores por decidir; en la imagen de muestra, PM en azul.

## Decisiones (2-dic-2026)

**Tamaño y forma**
- De pared. Tira de 60 LEDs/m (16,7 mm) con **2 LEDs por letra** → celdas de 33,3 mm, en horizontal y en vertical.
- **Rejilla de 11 × 11 casillas, sin separación** (decidido el 2-dic-2026): 10 filas de letras y,
  debajo, **una fila de 11 iconos** al mismo paso. Lo que es hora y lo que es icono se distingue por
  el color. 366 × 366 mm de rejilla; con un borde de unos 25 mm, **417 × 417 mm** (cuadrado) y unos
  30 mm de fondo.

**Frente: opción B («dead front»), impreso con AMS**
- Boca abajo, de unos 1,2 mm: 2 a 4 capas blancas seguidas en toda la cara; detrás, negro
  alrededor de las letras y **PLA natural** dentro de ellas (deja pasar más luz que el blanco).
- Apagado es una cara blanca donde las letras apenas se adivinan; encendidas aparecen.
- Como es macizo, **no hace falta fuente stencil**. Los cambios de color son sólo en las primeras
  capas; la rejilla va entera en negro.
- Se descartaron: A (letras blancas sobre negro) y C (letras caladas con papel vegetal).

**Despiece: 8 piezas, todas impresas** (cama de la A1: 256 × 256 mm)
- **Colores (2-dic-2026): por fuera todo blanco.** A Bruno el negro le parecía «muchísimo»: la
  cara, los cantos (pared exterior y borde de 25 mm) y la trasera, en blanco; el **negro sólo en
  las paredes interiores** entre casillas, porque el PLA blanco de 1,2 mm deja pasar la luz a la
  casilla de al lado. La trasera blanca refleja más luz dentro de la casilla. Comprobar con la
  muestra que la luz no atraviesa la trasera y hace halo en la pared; si lo hace, 2 capas negras
  por dentro (por fuera sigue blanca).
- **Despiece en molinillo** (propuesto el 2-dic-2026, tras decir Bruno que no hace falta ceñirse a
  4 piezas rectas y que pueden ser «estilo tetris»): el frente en 4 piezas, rectángulos de 6 × 5 y
  5 × 6 casillas que giran alrededor de la casilla central (que se queda la pieza A). Ninguna junta
  cruza el reloj entero (como ladrillos) y todas van por paredes de la rejilla. La trasera es el
  molinillo al revés: sus juntas caen a una casilla de las del frente y lo atan. Pieza mayor
  225 × 225 mm, con el borde. Diagrama 5; el reparto está en `reparto()` de `herramientas/diagramas.py`.
- **Juntas a la vista, a propósito** (Bruno, 2-dic-2026): en vez de esconderlas, que formen una
  composición tipo Mondrian en la cara. 6 propuestas en `docs/composiciones.png`
  (`herramientas/composiciones.py`): rectángulos por las paredes de la rejilla, de 5 a 8 piezas,
  cada uno de 250 mm como mucho con el borde. Para que la línea se vea limpia y querida, chaflán
  de 0,5–0,8 mm en el canto de la cara de cada pieza (una «V» fina). La trasera se calcula
  después para que tape las juntas. Luego pidió verlas **tipo ladrillos o tipo tetris**: `docs/composiciones-2.png`
  (`herramientas/composiciones2.py`): 3 de ladrillos (7, 10 y 17 piezas, bandas con juntas a
  tresbolillo) y 2 de tetris diseñadas a mano (8 y 10 piezas; brazos de 2 casillas o más, sin
  picos). El generador aleatorio de tetris con esa regla casi nunca encuentra solución: mejor a mano.
  **Pendiente de que elija una**; el molinillo queda como
  alternativa si prefiere las juntas escondidas.
- Límite que manda: la cama de la A1. Una pieza no puede pasar de 6 casillas + borde en ninguna
  dirección, así que las formas tipo tetris sólo pueden escalonar una casilla si se quedan en 4
  piezas. Más piezas dan más libertad, pero son más juntas que pegar y alinear y, en el frente,
  más purgas del AMS.
- **Uniones: todo en 3D, sin metal** (lo pidió Bruno). Agujeros y pasadores de PLA impresos
  que luego se pegan.
- **La trasera se puede quitar** (decidido el 2-dic-2026): las 4 piezas del frente se pegan
  entre sí y, aparte, las 4 de la trasera; la trasera se une al frente con pasadores o pestañas
  a presión impresos, **sin pegamento**, para poder abrirlo si muere un LED o se suelta un
  cable. Tapa con clip para llegar al AtomS3 sin desmontar la trasera.

**Electrónica**

| Pieza | Detalle |
|---|---|
| Tira SK6812 **RGBW** de BTF-LIGHTING | **60 LEDs/m** (decidido el 2-dic-2026: 2 LEDs por letra, luz más pareja tras el frente blanco), 5 V, IP30, **PCB blanco**, rollo de 5 m (hacen falta 242 LEDs —11 filas de 22—, 4 m; sobran 58). RGBW por el blanco de verdad (con RGB el blanco sale azulado). Blanco cálido (RGB WW, unos 3000 K) |
| M5Stack **AtomS3 Lite** | ESP32-S3. Mejor que el Atom Lite (ESP32 más antiguo) |
| M5Stack **Unit DLight** (BH1750) | En el Grove; brillo automático. Asoma por un agujerito del frente o del borde |
| Fuente **Mean Well GST25E05-P1J** (5 V, 4 A) + clavija de panel (5,5 × 2,1 mm) | Una sola entrada: tira (alimentada por las dos puntas) y Atom por su pin de 5 V. la hora (30 letras) y 2 iconos en blanco cálido son ~1,3 A; con los cuatro canales a tope pasarían de 4 A: el programa limita el brillo |
| Condensador de 1000 µF / 10 V | A la entrada de la tira |
| 74AHCT125 + 330 Ω | Paso de 3,3 a 5 V de los datos. **Probar primero sin él**; ponerlo si hay fallos |
| Sin RTC | Con wifi el ESP32 se pone en hora solo; se añadiría un Unit RTC si fuera a vivir sin red |

**Montaje de la tira** (decidido el 2-dic-2026)
- 11 tramos horizontales de 22 LEDs (el último, el de los iconos), en la cara interior de la trasera,
  con los LEDs hacia el frente. Cada tramo va en un **canal** de 0,5–1 mm con **pestañas impresas**
  cada pocos centímetros (el adhesivo sobre PLA no basta con el tiempo). Las paredes verticales de
  la rejilla llevan abajo una muesca (ancho de tira + 1 mm, unos 3 mm de alto) para que pase la tira.
- Datos en **zigzag**: fila 1 de izquierda a derecha, fila 2 al revés…; 10 puentes cortos de datos
  en los bordes. El programa invierte las filas pares.
- Alimentación aparte: dos **buses** (5 V y GND) por cada lado, en el borde de 25 mm, y cada fila
  conectada por los dos extremos con derivaciones finas. Las pestañas sujetan también los cables
  junto a cada soldadura para que un tirón no arranque el pad.
- Entre el AtomS3 y la primera fila, el conector JST SM de 3 pines que trae el rollo, para
  desconectarlo sin desoldar.
- Bruno tiene soldador y estaño.

**Cables y pequeño material**

| Qué | Cuánto |
|---|---|
| Cable de silicona 0,5 mm² (20 AWG) rojo y negro, para los buses | 2 m de cada |
| Cable de silicona 0,3 mm² (22 AWG), rojo, negro y otro color (datos) | 1,5 m rojo, 1,5 m negro, 1 m de datos |
| Funda termorretráctil, clavija de panel de 5,5 × 2,1 mm, pines macho de 2,54 mm (para los zócalos del AtomS3), placa perforada de unos 3 × 4 cm | — |

**Programa:** ESPHome. **Independiente por ahora**: wifi sólo para la hora (SNTP), sin Home
Assistant. Conectarlo después a Home Assistant en `plex` es añadir `api:`, sin cambiar nada más.
La lógica tiene que coincidir con `herramientas/frases.py`.

**Filamento** (aproximado, con cantos y trasera en blanco): unos 650 g de PLA mate blanco,
unos 250 g de negro (paredes interiores) y un poco de natural. Pegamento para PLA (cianoacrilato
en gel o epoxi) para pasadores y juntas.

## Compra

Lista completa con enlaces (casi todo en AliExpress, la fuente en Amazon) en `datos/compra.md`:
unos 96 € en total. Se miraron Amazon.es, AliExpress y btf-lighting.com; en AliExpress, las
tiendas oficiales de BTF y M5Stack salían a la mitad que en Amazon. La fuente no se compra en
AliExpress porque va enchufada siempre y allí puede haber copias de Mean Well.

## Ideas pendientes (Bruno lo está pensando, 2-dic-2026)

- **Mensajes ocultos:** faltan exactamente 9 letras en la matriz (B F G J K Ñ Q W X) y hay 10
  casillas de relleno. Con las 9 + un símbolo (♥ propuesto), el reloj puede escribir cualquier
  mensaje **letra a letra** (el orden de la matriz deja de importar). A cambio, casi ningún
  mensaje se lee de golpe en orden (ni «HOLA»). La alternativa es elegir ahora 2 o 3 frases que
  quepan de golpe. Propuesta: lo primero. La hora no cambia en ningún caso.
- **Iconos: decidido el 2-dic-2026** que van en la fila 11 (ver «Tamaño y forma»). Le gustan
  sobre todo **el tiempo y la luna**. Propuesta de los 11: sol, sol y nubes, nubes, lluvia,
  tormenta, nieve y niebla, más 4 fases de la luna (`docs/iconos-propuesta.png`, generada con
  `herramientas/iconos.py`; los iconos del tiempo son de muestra). Un icono del tiempo encendido
  con el color según la temperatura (Open-Meteo, sin clave; ubicación en la configuración del
  reloj, nunca en GitHub). La fase de la luna se calcula con la fecha. Límites: un color por
  casilla, iconos gruesos y sencillos de unos 22–25 mm. **Pendiente: cerrar los 11 iconos**
  (¿viento en vez de niebla? ¿3 lunas y un termómetro?). Otras ideas para más adelante:
  calefacción de Netatmo, puertas abiertas, día de la basura, estado de ánimo, wifi caído.

## Siguientes pasos

1. **Comprar la tira y medirla antes de diseñar**: separación real entre LEDs, ancho (10 o 12 mm,
   para el canal) y dónde están las soldaduras de fábrica (suele haber una cada 50 cm y ahí se
   descuadra la separación). Las 10 filas de 11 LEDs se cortan evitando esas soldaduras.
2. **Muestra de 3 × 3 celdas** con O, A y M, por ejemplo, y con 2, 3 y 4 capas blancas, encendida
   con un trozo de tira, para decidir el grosor blanco, la tipografía y el fondo de la rejilla
   (~22 mm de partida).
3. Elegir **tipografía**: hoja de muestras en `docs/tipografias.png` (11 fuentes, apagado y
   encendido), generada con `herramientas/tipografias.py`. Letras de unos 20–22 mm de alto en celdas de 33,3 mm.
4. Diseñar las 8 piezas (paramétrico, para cambiar medidas cuando llegue la tira) y el programa.

## Estado

El README dice que es **work in progress** (lo pidió Bruno): quitar el aviso, y el de los
diagramas, cuando esté montado y funcionando.

- 2-dic-2026: matriz revisada (las 144 frases caben), decisiones de diseño y componentes
  tomadas. Nada comprado ni impreso todavía.
- 2-dic-2026: repositorio en GitHub, lista de la compra con enlaces (tira de 60 LEDs/m) y
  5 diagramas de montaje.
- 2-dic-2026: 11 × 11 con fila de iconos; composiciones del frente con juntas a la vista
  (Mondrian, ladrillos, tetris) y **por fuera todo blanco**, negro sólo en las paredes interiores.
  Quedan por decidir, a la espera de Bruno: composición, los 11 iconos, colores de AM/PM,
  tipografía y mensajes ocultos.
