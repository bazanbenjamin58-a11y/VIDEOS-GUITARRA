"""137 De Sol a Re con un dedo quieto."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=137, nombre='De Sol a Re con un dedo quieto', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='Para pasar de Sol a Re… ¡hay un dedo que no se mueve! Es el anular: se queda clavado en la segunda cuerda, tercer traste. Los demás giran alrededor de él. Practicalo mirando solo ese dedo. ¿Vos lo levantabas?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t)
    tp.text(w / 2, 48, "SOL" if k < 0.5 else "RE", "arialblack", 46, AC)
    pul = 4 * math.sin(t * 6)
    tp.circle(130 + 4 * 44, 115 + 2.5 * 58, 30 + pul, outline=ROJO, w=5)
    P.diagrama(tp, [(lerp(6, 1, k), lerp(3, 2, k), "2", TINTA), (lerp(5, 3, k), 2, "1", TINTA), (2, 3, "3", ROJO)]
               + ([(1, 3, "4", TINTA)] if k < 0.35 else []), TINTA,
               arriba=[(6, "X", ROJO), (5, "X", ROJO)] if k > 0.65 else None)


SPEC = P.spec(
    137, "azul", "pop", ['DE SOL A RE HAY', 'UN DEDO QUE', '¡NO SE MUEVE!'], 'anular', 'mueve', '¡QUIETO!',
    fondos=[(None, 120), ('anular', 102), ('Practicalo', 99)],
    poses=[(None, 'señala'), ('mueve', 'susto'), ('anular', 'explica'), ('Practicalo', 'festeja'), ('levantabas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('anular', 'demas', 'EL ANULAR SE QUEDA', '2ª CUERDA, TRASTE 3'), ('demas', 'Practicalo', 'LOS DEMÁS GIRAN', 'ALREDEDOR DE ÉL'), ('Practicalo', 'levantabas', 'MIRÁ SOLO', 'ESE DEDO')],
    preg=('levantabas', '¿Vos lo', 'levantabas?'),
    lado='izq', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
