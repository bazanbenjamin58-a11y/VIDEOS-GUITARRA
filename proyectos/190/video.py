"""190 El capítulo más corto es una canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=190, nombre='El capítulo más corto es una canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='El capítulo más corto de la Biblia… ¡es una canción! El Salmo ciento diecisiete tiene solo dos versículos. Y muy cerquita está el más largo: el ciento diecinueve, con ciento setenta y seis. ¡Y los dos se hicieron para cantar! ¿Vos preferís las canciones cortas o las largas?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CORTO Y LARGO", AC)
    k = smooth(ramp(t % 4, 0.3, 2.2))
    P.rollo(tp, 60, 105, 190, 165, [])
    for i in range(2):
        tp.line([(76, 126 + i * 20), (174, 126 + i * 20)], 4, (110, 70, 34))
    tp.text(125, 212, "117", "arialblack", 40, TIZA)
    tp.text(125, 250, "2", "arialblack", 30, (255, 170, 60))
    y1 = 125 + 152 * k
    P.rollo(tp, 270, 105, 420, y1, [])
    for i in range(int((y1 - 135) / 9)):
        tp.line([(284, 128 + i * 9), (406 - (i % 3) * 14, 128 + i * 9)], 3, (110, 70, 34))
    tp.text(345, 309, "119", "arialblack", 36, TIZA)
    tp.text(345, 342, str(int(176 * k)), "arialblack", 28, (255, 170, 60))


SPEC = P.spec(
    190, "pizarra", "lofi", ['EL CAPÍTULO', 'MÁS CORTO ES', 'UNA CANCIÓN'], 'Salmo', 'cancion', '¡DOS VERSÍCULOS!',
    fondos=[(None, 107), ('Salmo', 81), ('largo', 105)],
    poses=[(None, 'señala'), ('cancion', 'festeja'), ('Salmo', 'explica'), ('largo', 'susto'), ('cantar', 'festeja'), ('preferis', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Salmo', 'cerquita', 'SALMO 117', '2 VERSÍCULOS'), ('cerquita', ('dos', 1), 'SALMO 119', '176 VERSÍCULOS'), (('dos', 1), 'preferis', 'LOS DOS SON', 'PARA CANTAR')],
    preg=('preferis', '¿Preferís cortas', 'o largas?'),
    lado='izq', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
