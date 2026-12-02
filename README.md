# RelojPalabras

Reloj de pared que da la hora en palabras: una matriz de 11 × 10 letras, cada una con su LED,
que se encienden para formar frases como «SON LAS DOS MENOS CUARTO».

- Unos 42 × 38 cm, impreso entero en 3D: frente blanco que no deja ver las letras hasta que se
  encienden.
- Tira de LEDs SK6812 RGBW y un M5Stack AtomS3 Lite con ESPHome; se pone en hora solo por wifi.
- Precisión de 5 minutos, con indicador AM/PM.

```
python3 herramientas/frases.py         # comprueba que todas las frases caben en la matriz
python3 herramientas/frases.py 13:47   # dibuja qué letras se encienden a esa hora
```

Estado: en diseño. Detalles y decisiones en `CLAUDE.md`.
