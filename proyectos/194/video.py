"""194 Corazones al mismo tiempo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=194, nombre='Corazones al mismo tiempo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='Cuando cantás con otros… ¡los corazones se sincronizan! Lo midieron en Suecia, con los chicos de un coro. Como todos respiran en los mismos lugares de la canción, el pulso sube y baja a la vez. Por eso cantar juntos se siente tan distinto. ¿Vos cantás en grupo o solo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "UN SOLO PULSO", AC)
    u = (t * 1.25) % 1
    b = math.exp(-u * 6) + 0.6 * math.exp(-((u - 0.22) % 1) * 9)
    for i in range(3):
        y = 130 + i * 84
        c = ((225, 60, 70), (235, 130, 50), (70, 140, 210))[i]
        P.corazon(tp, 72, y, 27 + 7 * b, c)
        pts = []
        for x in range(125, 451, 3):
            q = ((x - 125) / 163 - t * 1.25) % 1
            h = 0
            if 0.40 < q < 0.46:
                h = -10
            elif 0.46 < q < 0.50:
                h = 34
            elif 0.50 < q < 0.54:
                h = -18
            pts.append((x, y - h))
        tp.line(pts, 5, c)


SPEC = P.spec(
    194, "rojo", "lofi", ['AL CANTAR JUNTOS', 'LOS CORAZONES SE', 'SINCRONIZAN'], 'Suecia', 'corazones', '¡A LA VEZ!',
    fondos=[(None, 108), ('Suecia', 101), ('juntos', 93)],
    poses=[(None, 'señala'), ('corazones', 'festeja'), ('Suecia', 'explica'), ('respiran', 'explica'), ('juntos', 'festeja'), ('grupo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Suecia', 'respiran', 'LO MIDIERON', 'EN UN CORO'), ('respiran', 'juntos', 'RESPIRAN EN EL', 'MISMO LUGAR'), ('juntos', 'grupo', 'EL PULSO SUBE Y', 'BAJA A LA VEZ')],
    preg=('grupo', '¿Cantás en grupo', 'o solo?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
