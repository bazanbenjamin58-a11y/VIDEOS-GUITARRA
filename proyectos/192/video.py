"""192 La jueza que cantó la victoria."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=192, nombre='La jueza que cantó la victoria', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='Ganaron la batalla… ¡y lo primero que hicieron fue cantar! Débora era jueza y profetisa en Israel. Después de la victoria cantó junto a Barac, y quedó todo escrito en Jueces cinco. Para muchos estudiosos, es de lo más antiguo de la Biblia. ¿Vos qué cantás cuando ganás?')


def dibujo(tp, w, h, t, ki):
    P.rayos(tp, 240, 225, 60, 136, 18, (255, 226, 150), t * 0.5, 14)
    P.tit(tp, w, "JUECES 5", AC)
    b = 7 * abs(math.sin(t * 5))
    for x, c, pelo in ((168, (170, 60, 90), (60, 34, 22)), (312, (50, 110, 150), (40, 26, 20))):
        y = 178 - (b if x < 240 else 7 - b)
        if x < 240:
            tp.poly([(x - 44, y + 60), (x - 34, y - 26), (x, y - 44), (x + 34, y - 26), (x + 44, y + 60)], fill=c)
        tp.poly([(x - 50, 345), (x - 28, y + 38), (x + 28, y + 38), (x + 50, 345)], fill=c, outline=TINTA, w=4)
        tp.circle(x, y, 32, fill=(232, 184, 144), outline=TINTA, w=4)
        if x < 240:
            tp.poly([(x - 34, y - 2), (x - 26, y - 30), (x, y - 40), (x + 26, y - 30), (x + 34, y - 2), (x, y - 22)], fill=c)
        else:
            tp.poly([(x - 31, y - 10), (x, y - 38), (x + 31, y - 10)], fill=pelo)
            tp.poly([(x - 24, y + 14), (x, y + 44), (x + 24, y + 14)], fill=pelo)
        for s in (-1, 1):
            tp.circle(x + s * 11, y - 3, 4, fill=(30, 20, 20))
        tp.ellipse(x - 8, y + 9, x + 8, y + 13 + 1.2 * b, fill=(120, 30, 40))
    P.notas(tp, t, 60, 430, 300, 90, 5, (225, 60, 60), 0.8)


SPEC = P.spec(
    192, "azul", "folk", ['GANARON Y', 'LO PRIMERO FUE', 'CANTAR'], 'Debora', 'cantar', '¡A CANTAR!',
    fondos=[(None, 124), ('Debora', 123), ('Jueces', 164)],
    poses=[(None, 'señala'), ('cantar', 'festeja'), ('Debora', 'explica'), ('Jueces', 'festeja'), ('antiguo', 'susto'), ('ganas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Debora', 'victoria', 'DÉBORA: JUEZA', 'Y PROFETISA'), ('victoria', 'estudiosos', 'JUECES 5: LA', 'CANCIÓN ENTERA'), ('estudiosos', 'ganas', 'DE LO MÁS ANTIGUO', 'DE LA BIBLIA')],
    preg=('ganas', '¿Qué cantás', 'cuando ganás?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
