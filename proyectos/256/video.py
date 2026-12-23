"""256 La guitarra del tamaño de una célula."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=256, nombre='La guitarra del tamaño de una célula', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='¡Esta guitarra mide lo mismo que una célula! La hicieron en la universidad de Cornell, en mil novecientos noventa y siete, tallada en silicio. Tiene seis cuerdas, y cada una es de unos cien átomos de ancho. En el grosor de un pelo entran varias. ¿Cómo harías para afinarla?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t, 0.8, 1.0)
    P.tit(tp, w, "ZOOM x%d" % (10 ** int(1 + 3.99 * k)), COLOR)
    x, y, r = 240, 216, 128
    tp.circle(x, y, r, fill=(196, 232, 240), outline=WHITE, w=9)
    for i in range(9):
        a = i * 2.4 + 0.12 * t
        d = (22 + i * 11) * (1 + 0.9 * k)
        px, py = x + d * math.cos(a), y + d * math.sin(a)
        q = 9 + 17 * k
        if math.hypot(px - x, py - y) + q < r - 6:
            tp.circle(px, py, q, fill=(240, 170, 190), outline=(214, 110, 140), w=3)
            tp.circle(px, py, q * 0.36, fill=(190, 70, 110))
    guitar(tp, x - 6, y + 10 + 24 * k, 0.03 + 0.31 * k, 14, "acustica")
    tp.circle(x, y, r, outline=WHITE, w=9)
    tp.line([(x - r - 26, y), (x - r - 4, y)], 5, COLOR)
    tp.line([(x + r + 4, y), (x + r + 26, y)], 5, COLOR)
    tp.line([(168, 352), (312, 352)], 5, WHITE)
    for a in (168, 312):
        tp.line([(a, 343), (a, 361)], 5, WHITE)
    tp.text(394, 334, "10 micrones", "arialblack", 19, WHITE)


SPEC = P.spec(
    256, "cian", "lofi", ['UNA GUITARRA', 'DEL TAMAÑO DE', 'UNA CÉLULA'], 'hicieron', 'celula', '¡MICROSCÓPICA!',
    fondos=[(None, 111), ('cuerdas', 88), ('pelo', 99)],
    poses=[(None, 'señala'), ('celula', 'susto'), ('hicieron', 'explica'), ('cuerdas', 'explica'), ('pelo', 'festeja'), ('afinarla', 'señala')],
    dibujo=dibujo,
    tarjetas=[('hicieron', 'cuerdas', 'CORNELL, 1997:', 'TALLADA EN SILICIO'), ('cuerdas', 'pelo', 'CADA CUERDA:', '100 ÁTOMOS'), ('pelo', 'afinarla', 'ENTRAN VARIAS', 'EN UN PELO')],
    preg=('afinarla', '¿Cómo harías', 'para afinarla?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
