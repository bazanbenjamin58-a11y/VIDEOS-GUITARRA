"""300 Casi ocho mil guitarras a la vez."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=300, nombre='Casi ocho mil guitarras a la vez', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='¡Casi ocho mil guitarras tocando el mismo tema a la vez! Pasó en Breslavia, Polonia, el primero de mayo de dos mil veintitrés. Todos los años la plaza se llena para tocar Hey Joe, el clásico de Hendrix. ¡Esa vez fueron siete mil novecientos sesenta y siete! ¿Vos irías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡TODOS JUNTOS!", AC, m=38)
    s = math.sin(t * 6.3)
    for f in range(2):
        for i in range(6):
            x = 82 + i * 67 + (14 if f else 0)
            y = 170 + f * 102
            guitar(tp, x, y + 4 * abs(s), 0.185, 14 * s + (4 if i % 2 else -4), ("electrica", "acustica", "crema")[(i + f) % 3])
    k = min(0.8, 0.8 * t / TT["x"]) + 0.2 * smooth(max(0, min(1, (t - TT["x"]) / 1.8))) if TT else smooth((t % 5.0) / 3.2)
    n = min(7967, int(7967 * k + 0.5))
    tx = "%d.%03d" % (n // 1000, n % 1000) if n > 999 else str(n)
    tp.rect(122, 312, 358, 362, fill=AC, outline=TINTA, w=4, r=14)
    tp.text(240, 337, tx, "arialblack", 38, WHITE)


SPEC = P.spec(
    300, "rojo", "rock", ['CASI 8 MIL', 'GUITARRAS', 'A LA VEZ'], 'Paso', 'mil', '¡OCHO MIL!',
    fondos=[(None, 145), ('Todos', 84), ('Esa vez', 103)],
    poses=[(None, 'señala'), ('mil', 'susto'), ('Paso', 'explica'), ('Todos', 'explica'), ('Esa vez', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paso', 'Todos', 'BRESLAVIA, POLONIA', '1 DE MAYO DE 2023'), ('Todos', 'Esa vez', 'LA PLAZA ENTERA', 'TOCA HEY JOE'), ('Esa vez', 'Vos', '7.967 GUITARRAS', 'AL MISMO TIEMPO')],
    preg=('Vos', '¿Vos', 'irías?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'siete mil'})
