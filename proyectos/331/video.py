"""331 La guitarra que Dylan olvidó en un avión."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=331, nombre='La guitarra que Dylan olvidó en un avión', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 64),
           texto='¡Bob Dylan se olvidó una guitarra histórica en un avión! Era la eléctrica que enchufó en Newport, en mil novecientos sesenta y cinco, cuando parte del público lo abucheó. La familia del piloto la guardó casi cincuenta años. Se subastó en dos mil trece, ¡en casi un millón de dólares! ¿Aplauso o abucheo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "OBJETO PERDIDO", AC, m=38)
    for j in range(4):
        x = 460 - (j * 127 + t * 70) % 470
        y = 96 + (j * 47) % 74
        if 66 < x < 424:
            for dx, r in ((-18, 10), (0, 15), (18, 11)):
                tp.circle(x + dx, y, r, fill=(196, 220, 240))
    b = 5 * math.sin(t * 2)
    x, y = 214, 146 + b
    tp.poly([(x - 128, y - 8), (x - 154, y - 52), (x - 126, y - 52), (x - 92, y - 12)], fill=AC, outline=TINTA, w=4)
    tp.poly([(x - 138, y - 6), (x - 60, y - 24), (x + 80, y - 26), (x + 122, y - 14), (x + 146, y + 4), (x + 118, y + 20), (x - 70, y + 24)], fill=WHITE, outline=TINTA, w=5)
    tp.poly([(x + 88, y - 24), (x + 118, y - 14), (x + 126, y - 6), (x + 90, y - 6)], fill=(150, 206, 240), outline=TINTA, w=3)
    for i in range(6):
        tp.circle(x - 54 + i * 24, y - 5, 7, fill=(150, 206, 240), outline=TINTA, w=3)
    tp.poly([(x - 12, y + 8), (x + 44, y + 8), (x - 6, y + 56), (x - 38, y + 56)], fill=(214, 218, 228), outline=TINTA, w=4)
    q = t * 30
    tp.line([(x + 150, y + 4 - 30 * math.cos(q)), (x + 150, y + 4 + 30 * math.cos(q))], 6, (120, 126, 142))
    guitar(tp, 156, 306, 0.3, 82 + 3 * math.sin(t * 2.3), "electrica")
    f = P.giro(356, 306, 1, 12 * math.sin(t * 2.6))
    tp.line([(300, 298), f(-34, 0)], 4, TINTA)
    tp.poly([f(-46, 0), f(-32, -24), f(82, -24), f(82, 24), f(-32, 24)], fill=(255, 220, 120), outline=TINTA, w=4)
    tp.circle(*f(-30, 0), 5, fill=TINTA)
    tp.text(*f(29, 0), "¿DE QUIÉN?", "arialblack", 15, TINTA)


SPEC = P.spec(
    331, "rojo", "folk", ['DYLAN SE OLVIDÓ', 'SU GUITARRA EN', 'UN AVIÓN'], 'Era', 'avion', '¡OLVIDADA!',
    fondos=[(None, 109), ('La familia', 114), ('Se subasto', 91)],
    poses=[(None, 'señala'), ('avion', 'susto'), ('Era', 'explica'), ('La familia', 'explica'), ('Se subasto', 'festeja'), ('Aplauso', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era', 'La familia', 'NEWPORT, 1965:', 'LO ABUCHEARON'), ('La familia', 'Se subasto', 'GUARDADA CASI', '50 AÑOS'), ('Se subasto', 'Aplauso', 'US$ 965.000', 'EN 2013')],
    preg=('Aplauso', '¿Aplauso', 'o abucheo?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
