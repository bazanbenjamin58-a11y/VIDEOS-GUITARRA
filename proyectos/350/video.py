"""350 La primera canción vuelve al final."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=350, nombre='La primera canción vuelve al final', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 62),
           texto='¡La primera canción de la Biblia vuelve a sonar en el último libro! En Éxodo quince, Moisés canta a la orilla del mar. Y en Apocalipsis quince cantan el cántico de Moisés, con arpas, ¡y al lado de otro mar! Mismo capítulo, misma canción. ¿Qué tema vas a cantar toda la vida?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CAPÍTULO 15", AC)
    tp.poly([(30, 118), (228, 106), (240, 116), (252, 106), (450, 118), (450, 340), (252, 330), (240, 342), (228, 330), (30, 340)], fill=(120, 64, 34), outline=AC, w=4)
    tp.poly([(42, 126), (228, 114), (238, 122), (238, 330), (228, 322), (42, 330)], fill=(250, 240, 214))
    tp.poly([(438, 126), (252, 114), (242, 122), (242, 330), (252, 322), (438, 330)], fill=(250, 240, 214))
    n = P.fase(t, TT, ("x",), 1.2)
    tp.text(138, 150, "ÉXODO", "arialblack", 25, (190, 70, 30) if n == 0 else (120, 90, 60))
    tp.text(342, 150, "APOCALIPSIS", "arialblack", 22, (190, 70, 30) if n else (120, 90, 60))
    for lado, x0, cols in ((0, 54, ((50, 130, 190), (90, 170, 220))), (1, 254, ((230, 130, 60), (110, 200, 220)))):
        for j, c in enumerate(cols):
            y = 262 + j * 22
            tp.poly([(x0, 316)] + [(x0 + i * 8.6, y + 7 * math.sin(i * 0.8 + t * (2.6 + j) + lado)) for i in range(21)] + [(x0 + 172, 316)], fill=c)
    P.monigote(tp, 138, 266, 0.66, (150, 80, 60), pelo=(230, 230, 230), brazos=(150 + 10 * math.sin(t * 5), 150 - 10 * math.sin(t * 5)), boca=0.6, pant=(150, 80, 60), borde=TINTA)
    for i in range(3):
        x, y = 294 + i * 48, 244 + 3 * math.sin(t * 3 + i)
        tp.line([(x - 13, y - 48), (x - 13, y), (x + 15, y), (x - 13, y - 48)], 6, (200, 140, 40))
        for k in range(3):
            tp.line([(x - 6 + k * 6, y - 34 + k * 10), (x - 6 + k * 6, y - 2)], 2, (110, 60, 30))
    P.notas(tp, t, 96, 390, 116, 84, 3, AC, 0.45)


SPEC = P.spec(
    350, "oro", "epica", ['LA MISMA CANCIÓN', 'AL PRINCIPIO Y', 'AL FINAL'], 'En Exodo', 'ultimo', '¡OTRA VEZ!',
    fondos=[(None, 107), ('En Exodo', 163), ('Y en', 132)],
    poses=[(None, 'señala'), ('ultimo', 'susto'), ('En Exodo', 'explica'), ('Y en', 'explica'), ('Mismo', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En Exodo', 'Y en', 'ÉXODO 15: A LA', 'ORILLA DEL MAR'), ('Y en', 'Mismo', 'APOCALIPSIS 15:', 'OTRO MAR, Y ARPAS'), ('Mismo', 'Que tema', 'MISMO CAPÍTULO,', 'MISMA CANCIÓN')],
    preg=('Que tema', '¿Qué tema vas a', 'cantar siempre?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Apocalipsis'})
