"""253 El concierto que termina en 2640."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=253, nombre='El concierto que termina en 2640', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='¡Este concierto termina en el año dos mil seiscientos cuarenta! En una iglesia de Alemania, un órgano toca una obra de John Cage que se llama Lo Más Lento Posible. Cada acorde dura meses, o años. El próximo cambio es en octubre de dos mil veintisiete. ¿Irías a escucharlo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LO MÁS LENTO POSIBLE", COLOR)
    xs = [92 + i * 37 for i in range(9)]
    for i, x in enumerate(xs):
        h_ = 134 - 19 * abs(i - 4)
        on = i in (1, 4, 6)
        c = (255, 214, 110) if on else (150, 164, 186)
        tp.rect(x - 14, 246 - h_, x + 14, 246, fill=c, outline=WHITE, w=3, r=5)
        tp.poly([(x - 14, 246), (x + 14, 246), (x + 5, 272), (x - 5, 272)], fill=c, outline=WHITE, w=3)
        tp.rect(x - 9, 224, x + 9, 233, fill=(24, 26, 38))
        if on:
            for q in range(2):
                u = (t * 0.7 + q / 2 + i * 0.1) % 1
                tp.arc(x, 238 - h_, 10 + 20 * u, 205, 335, 5 * (1 - u) + 1, (255, 214, 110))
    tp.rect(66, 270, 414, 286, fill=(120, 80, 48), outline=WHITE, w=3, r=4)
    tp.rect(60, 312, 420, 330, fill=(52, 60, 84), outline=WHITE, w=3, r=9)
    tp.rect(60, 312, 60 + 360 * 0.04 + 4, 330, fill=COLOR, r=9)
    x = 60 + 360 * 0.04
    b = 4 * abs(math.sin(t * 4))
    tp.poly([(x - 8, 298 - b), (x + 8, 298 - b), (x, 310 - b)], fill=COLOR)
    tp.text(72, 350, "2001", "arialblack", 21, WHITE)
    tp.text(146, 350, "HOY", "arialblack", 21, COLOR)
    tp.text(410, 350, "2640", "arialblack", 21, WHITE)


SPEC = P.spec(
    253, "cian", "lofi", ['ESTE CONCIERTO', 'TERMINA EN EL', 'AÑO 2640'], 'iglesia', 'cuarenta', '¡AÑO 2640!',
    fondos=[(None, 108), ('acorde', 113), ('octubre', 132)],
    poses=[(None, 'señala'), ('cuarenta', 'susto'), ('iglesia', 'explica'), ('acorde', 'explica'), ('octubre', 'festeja'), ('Irias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('iglesia', 'acorde', 'JOHN CAGE:', 'LO MÁS LENTO POSIBLE'), ('acorde', 'octubre', 'UN ACORDE', 'DURA AÑOS'), ('octubre', 'Irias', 'PRÓXIMO CAMBIO:', 'OCTUBRE DE 2027')],
    preg=('Irias', '¿Irías a', 'escucharlo?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
