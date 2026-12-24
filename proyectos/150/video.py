"""150 Océanos, 61 semanas en el uno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=150, nombre='Océanos, 61 semanas en el uno', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='Océanos, de Hillsong, estuvo sesenta y una semanas… ¡en el número uno! Fue en el ranking cristiano de Billboard, y sumó más de un año entero arriba de todo. En ese momento, nadie había durado tanto. La voz que la canta es la de Taya Smith. ¿Cuál es tu favorita de Hillsong?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "OCÉANOS", "arialblack", 48, AC)
    n = 61 if t < 0.6 else min(61, int(smooth(ramp(t, 0.6, 1.8)) * 61))
    tp.text(w / 2, 165, str(n), "arialblack", 130, TINTA)
    tp.text(w / 2, 248, "SEMANAS N.º 1", "arialblack", 34, AC)
    for j, c in enumerate(((40, 110, 170), (50, 150, 200), (90, 200, 235))):
        y = 295 + j * 20
        top = [(16 + i * (w - 32) / 40, y + 10 * math.sin(i * 0.5 + t * (2 + j) + j * 2)) for i in range(41)]
        tp.poly(top + [(w - 16, h - 14), (16, h - 14)], fill=c)


SPEC = P.spec(
    150, "cian", "lofi", ['OCÉANOS ESTUVO', '61 SEMANAS', 'EN EL N.º 1'], 'ranking', 'uno', '¡RÉCORD!',
    fondos=[(None, 131), ('momento', 127), ('voz', 103)],
    poses=[(None, 'señala'), ('uno', 'festeja'), ('ranking', 'explica'), ('momento', 'explica'), ('voz', 'explica'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('ranking', 'momento', 'RANKING CRISTIANO', 'DE BILLBOARD'), ('momento', 'voz', 'EN ESE MOMENTO', 'FUE RÉCORD'), ('voz', 'Cual', 'LA VOZ ES DE', 'TAYA SMITH')],
    preg=('Cual', '¿Cuál es tu', 'favorita de Hillsong?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
