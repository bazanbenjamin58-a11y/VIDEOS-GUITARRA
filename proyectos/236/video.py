"""236 U2 cerraba con un salmo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=236, nombre='U2 cerraba con un salmo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¡U2 cerraba los recitales cantando un salmo! Les faltaba un tema para terminar el disco War, y se les acababa el tiempo de estudio. Bono abrió la Biblia en el salmo cuarenta, y lo grabaron en un ratito. Le pusieron, simplemente, Cuarenta. ¡Y la gente se iba cantándolo! ¿Lo conocías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SALMO 40", AC)
    P.libro(tp, 250, 192, 0.88, (("", "", ""), ("“40”", "")), (120, 30, 40), size=52)
    g = 10 * math.sin(t * 3)
    for i in range(12):
        x = 60 + i * 34
        a = 14 * math.sin(t * 2.4)
        y = 338 + (6 if i % 2 else 0)
        tp.line([(x, y), (x + a, y - 38)], 8, (60, 30, 40))
        tp.circle(x, y + 8, 13, fill=(60, 30, 40))
        tp.rect(x + a - 5, y - 54, x + a + 5, y - 38, fill=(240, 240, 240), r=2)
        k = 1 + 0.2 * math.sin(t * 9 + i * 2)
        tp.ellipse(x + a - 6 * k, y - 74 * k + (k - 1) * 40, x + a + 6 * k, y - 54, fill=(255, 170, 50))
        tp.ellipse(x + a - 3, y - 66, x + a + 3, y - 55, fill=(255, 240, 160))


SPEC = P.spec(
    236, "rojo", "epica", ['U2 CERRABA', 'LOS RECITALES CON', 'UN SALMO'], 'faltaba', 'salmo', '¡UN SALMO!',
    fondos=[(None, 103), ('faltaba', 87), ('gente', 89)],
    poses=[(None, 'señala'), ('salmo', 'susto'), ('faltaba', 'explica'), ('Bono', 'explica'), ('gente', 'festeja'), ('conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('faltaba', 'Bono', 'LES FALTABA', 'UN TEMA'), ('Bono', 'gente', 'ABRIERON LA BIBLIA:', 'SALMO 40'), ('gente', 'conocias', 'TODO EL ESTADIO', 'LO CANTABA')],
    preg=('conocias', '¿Lo', 'conocías?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
