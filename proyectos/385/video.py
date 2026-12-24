"""385 La nota que convierte todo en blues."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=385, nombre='La nota que convierte todo en blues', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='¡Una sola nota convierte cualquier solo en blues! Tocá la pentatónica de La menor, en el traste cinco. En la quinta cuerda usás el cinco y el siete. Ahora metele el seis en el medio, de pasada. ¡Esa es la nota azul! No te quedes ahí: pasala rápido, como si quemara. ¿La escuchaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA NOTA AZUL", (90, 170, 255))
    gris = (120, 130, 150)
    v = (t * 3.4) % 8
    n = int(v)
    f = v - n
    sec = ((5, 7), (5, 6), (5, 5), (6, 8), (5, 5), (5, 6), (5, 7), (4, 5))
    base = [(6, 5), (6, 8), (5, 5), (5, 7), (4, 5), (4, 7), (3, 5), (3, 7), (2, 5), (2, 8), (1, 5), (1, 8)]
    x0, x1, y0, dy = 45, w - 25, 112, 36
    dx = (x1 - x0) / 4
    P.mastil(tp, w, [], WHITE, primero=5, trastes=4, y0=y0, dy=dy, x0=x0)
    for s, fr in base:
        tp.circle(x0 + (fr - 5 + 0.5) * dx, y0 + (s - 1) * dy, 14, fill=(236, 200, 120), outline=(60, 34, 20), w=3)
    g = 0.5 + 0.5 * math.sin(t * 8)
    for r, c in ((25 + 5 * g, (40, 80, 190)), (18 + 2 * g, (70, 150, 255))):
        tp.circle(x0 + 1.5 * dx, y0 + 4 * dy, r, fill=c)
    tp.circle(x0 + 1.5 * dx, y0 + 4 * dy, 9, fill=(210, 234, 255))
    s, fr = sec[n]
    tp.circle(x0 + (fr - 5 + 0.5) * dx, y0 + (s - 1) * dy, 22 + 12 * f, outline=P.lerp3(WHITE, (105, 65, 40), f), w=5)


SPEC = P.spec(
    385, "cian", "blues", ['UNA SOLA NOTA', 'Y TODO SUENA', 'A BLUES'], 'Toca', 'blues', '¡BLUES!',
    fondos=[(None, 161), ('Ahora', 88), ('No te quedes', 82)],
    poses=[(None, 'señala'), ('blues', 'susto'), ('Toca', 'explica'), ('Ahora', 'explica'), ('Esa es', 'festeja'), ('La escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Toca', 'Ahora', 'PENTATÓNICA', 'DE LA MENOR'), ('Ahora', 'No te quedes', '5ª CUERDA:', '5, 6 Y 7'), ('No te quedes', 'La escuchaste', 'PASALA RÁPIDO,', 'QUEMA')],
    preg=('La escuchaste', '¿La', 'escuchaste?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
