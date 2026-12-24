"""373 Un Do en cinco lugares."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=373, nombre='Un Do en cinco lugares', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 70),
           texto='¡Un mismo acorde se puede tocar en cinco lugares! Son cinco formas que ya conocés: Do, La, Sol, Mi y Re. En inglés se escriben C, A, G, E, D: ¡caged, enjaulado! Las corrés con cejilla, y cada una se engancha con la que sigue. ¿Cuál de las cinco te cuesta más?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TODOS SON UN DO", AC, m=41)
    x0, x1, y0, dy = 34, 446, 128, 23
    dx = (x1 - x0) / 13
    tp.rect(x0, y0 - 14, x1, y0 + 5 * dy + 14, fill=(105, 65, 40), r=6)
    d = t - TT["x"] if TT else t % 5
    n = 0 if d < 0 else min(4, int(d / 0.5)) if d < 3 else int(d * 1.1) % 5
    formas = (("C", 0, 3, ((5, 3), (4, 2), (2, 1)), (230, 70, 60)), ("A", 3, 5, ((5, 3), (4, 5), (3, 5), (2, 5), (1, 3)), (245, 150, 40)), ("G", 5, 8, ((6, 8), (5, 7), (4, 5), (3, 5), (2, 5), (1, 8)), (60, 170, 90)), ("E", 8, 10, ((6, 8), (5, 10), (4, 10), (3, 9), (2, 8), (1, 8)), (40, 130, 220)), ("D", 10, 13, ((4, 10), (3, 12), (2, 13), (1, 12)), (150, 80, 200)))
    a, b, c = formas[n][1], formas[n][2], formas[n][4]
    tp.rect(x0 + max(0, a - 1) * dx + 2, y0 - 12, x0 + b * dx - 2, y0 + 5 * dy + 12, fill=P.lerp3((105, 65, 40), c, 0.55), r=5)
    for i in range(14):
        tp.line([(x0 + i * dx, y0 - 14), (x0 + i * dx, y0 + 5 * dy + 14)], 7 if i == 0 else 3, (225, 225, 230))
    for s in range(6):
        tp.line([(x0, y0 + s * dy), (x1, y0 + s * dy)], 1.6 + s * 0.5, (235, 215, 170))
    for s, fr in formas[n][3]:
        tp.circle(x0 + (fr - 0.5) * dx, y0 + (s - 1) * dy, 11, fill=c, outline=WHITE, w=3)
    for i, (l, a, b, _, c) in enumerate(formas):
        on = i == n
        x = 66 + i * 87
        r = 38 if on else 29
        tp.circle(x, 318, r, fill=c if on else P.lerp3(c, WHITE, 0.55), outline=TINTA, w=5 if on else 3)
        tp.text(x, 318, l, "arialblack", 40 if on else 28, WHITE if on else TINTA)
    for fr in (3, 5, 7, 9, 12):
        tp.circle(x0 + (fr - 0.5) * dx, y0 + 5 * dy + 26, 4, fill=TINTA)


SPEC = P.spec(
    373, "azul", "rock", ['UN ACORDE EN', 'CINCO LUGARES', 'DISTINTOS'], 'Son cinco', 'lugares', '¡CINCO!',
    fondos=[(None, 88), ('En ingles', 107), ('Las corres', 87)],
    poses=[(None, 'señala'), ('lugares', 'susto'), ('Son cinco', 'explica'), ('En ingles', 'explica'), ('Las corres', 'festeja'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Son cinco', 'En ingles', 'DO, LA, SOL,', 'MI Y RE'), ('En ingles', 'Las corres', 'C-A-G-E-D:', 'ENJAULADO'), ('Las corres', 'Cual', 'SE ENGANCHAN', 'UNA CON OTRA')],
    preg=('Cual', '¿Cuál de las cinco', 'te cuesta más?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Do'})
