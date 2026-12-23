"""163 La madrina del rock tocaba góspel."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=163, nombre='La madrina del rock tocaba góspel', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='Antes que Elvis… ¡ella ya rockeaba con música de iglesia! Sister Rosetta Tharpe cantaba góspel con una guitarra eléctrica, en los años cuarenta. ¡Y ya la hacía sonar distorsionada! Por eso le dicen la madrina del rock. En dos mil dieciocho entró al Salón de la Fama. ¿La conocías?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "ROSETTA THARPE", "arialblack", 38, AC)
    for j in range(12):
        q = math.radians(j * 30 + t * 20)
        tp.line([(240 + 95 * math.cos(q), 195 + 70 * math.sin(q)), (240 + 215 * math.cos(q), 195 + 112 * math.sin(q))], 7, (255, 205, 120))
    guitar(tp, 150, 205, 0.6, 90 + 5 * math.sin(t * 5), "crema")
    tp.rect(60, 292, 420, 350, fill=(210, 45, 45), r=14)
    tp.text(w / 2, 321, "AÑOS CUARENTA", "arialblack", 34, WHITE)


SPEC = P.spec(
    163, "rojo", "rock", ['ANTES QUE ELVIS', 'ELLA YA ROCKEABA', 'EN LA IGLESIA'], 'Sister', 'iglesia', '¡GÓSPEL!',
    fondos=[(None, 81), ('distorsionada', 86), ('dieciocho', 91)],
    poses=[(None, 'señala'), ('iglesia', 'festeja'), ('Sister', 'explica'), ('distorsionada', 'festeja'), ('madrina', 'explica'), ('conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Sister', 'distorsionada', 'ROSETTA THARPE', 'GÓSPEL Y ELÉCTRICA'), ('distorsionada', 'dieciocho', 'LE DICEN LA', 'MADRINA DEL ROCK'), ('dieciocho', 'conocias', 'SALÓN DE LA FAMA', 'DEL ROCK, 2018')],
    preg=('conocias', '¿La', 'conocías?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
