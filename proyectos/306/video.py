"""306 El coro de iglesia que llegó al ranking."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=306, nombre='El coro de iglesia que llegó al ranking', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 62),
           texto='¡Lo grabaron en su iglesia, y terminó en los rankings del mundo! A fines de los sesenta, Edwin Hawkins le puso ritmo a un himno viejo, para su coro de jóvenes en California. Una radio lo pasó, ¡y Oh Happy Day explotó! Hasta ganó un Grammy. ¿La cantaron en tu iglesia?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "OH HAPPY DAY", AC)
    tp.circle(240, 190, 58, fill=(255, 220, 110))
    P.rayos(tp, 240, 190, 68, 104 + 8 * math.sin(t * 6), 20, (255, 206, 90), t * 0.7, 8)
    s = math.sin(t * 5.4)
    P2 = ((78, 344, (120, 78, 56)), (159, 332, (176, 124, 90)), (240, 344, (96, 62, 46)), (321, 332, (150, 104, 76)), (402, 344, (120, 78, 56)))
    pal = abs(math.sin(t * 5.4 + 0.5))
    for i, (x, y, piel) in enumerate(P2):
        x += 9 * s
        P.monigote(tp, x, y, 1.12, (128, 44, 130) if i % 2 == 0 else (226, 96, 22), pelo=(28, 20, 20), piel=piel, brazos=(118 + 34 * pal, 118 + 34 * pal), boca=0.45 + 0.45 * math.sin(t * 8 + i), pant=(70, 24, 74) if i % 2 == 0 else (150, 60, 12))
        tp.poly([(x - 24, y - 52), (x + 24, y - 52), (x + 31, y - 12), (x - 31, y - 12)], fill=(128, 44, 130) if i % 2 == 0 else (226, 96, 22), outline=TINTA, w=4)
        tp.line([(x - 12, y - 104), (x, y - 72), (x + 12, y - 104)], 6, (255, 222, 120))


SPEC = P.spec(
    306, "naranja", "pop", ['LO GRABARON EN', 'SU IGLESIA Y FUE', 'ÉXITO MUNDIAL'], 'Edwin', 'iglesia', '¡EN LA IGLESIA!',
    fondos=[(None, 81), ('Una radio', 117), ('Hasta', 91)],
    poses=[(None, 'señala'), ('iglesia', 'susto'), ('Edwin', 'explica'), ('Una radio', 'explica'), ('exploto', 'festeja'), ('La cantaron', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Edwin', 'Una radio', 'UN HIMNO VIEJO', 'CON RITMO NUEVO'), ('Una radio', 'Hasta', 'OH HAPPY DAY', 'EXPLOTÓ'), ('Hasta', 'La cantaron', 'GANÓ UN GRAMMY', 'EN 1970')],
    preg=('La cantaron', '¿La cantaron', 'en tu iglesia?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
