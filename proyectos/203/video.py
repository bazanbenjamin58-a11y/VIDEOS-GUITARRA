"""203 Si te cansás es por el brazo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=203, nombre='Si te cansás es por el brazo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='Si te cansás al rasguear… ¡estás usando el brazo! El movimiento sale de la muñeca, como cuando te sacudís agua de la mano. Y que nunca se frene: baja y sube siempre, aunque a veces no toques las cuerdas. Ese vaivén es tu reloj. ¿Se te cansa a vos también?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA MUÑECA", AC)
    a = 0.75 * math.sin(t * 7)
    pal = (236, 188, 150)
    tp.line([(44, 156), (190, 190)], 54, (60, 120, 190))
    tp.line([(180, 188), (232, 200)], 36, pal)
    cx, cy = 236, 201

    def R(px, py):
        q = a + 0.5
        return (cx + px * math.cos(q) - py * math.sin(q), cy + px * math.sin(q) + py * math.cos(q))
    tp.poly([R(-8, -22), R(50, -30), R(78, -18), R(80, 18), R(48, 28), R(-8, 20)], fill=pal, outline=TINTA, w=4)
    for i in range(4):
        tp.line([R(72, -14 + i * 10), R(104 - i * 5, -10 + i * 10)], 11, pal)
    P.pua(tp, *R(112, 8), 0.75, ROJO, WHITE, math.degrees(a) - 60)
    for i in range(6):
        P.vibra(tp, 330, 460, 120 + i * 38, 5 if abs(a) < 0.5 else 1, t, 3 + i * 0.6, (150, 120, 80))
    tp.arc(cx, cy, 142, -26, 78, 5, AC)
    if int(t * 7 / math.pi) % 2:
        tp.text(110, 300, "SUBE", "arialblack", 40, AC)
    else:
        tp.text(110, 300, "BAJA", "arialblack", 40, ROJO)


SPEC = P.spec(
    203, "verde", "folk", ['¿TE CANSÁS', 'AL RASGUEAR?', 'ES POR ESTO'], 'movimiento', 'brazo', '¡EL BRAZO!',
    fondos=[(None, 93), ('movimiento', 133), ('reloj', 97)],
    poses=[(None, 'señala'), ('brazo', 'susto'), ('movimiento', 'explica'), ('frene', 'explica'), ('reloj', 'festeja'), ('vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('movimiento', 'frene', 'SALE DE LA MUÑECA,', 'NO DEL BRAZO'), ('frene', 'reloj', 'NO LA FRENES', 'NUNCA'), ('reloj', 'vos', 'EL VAIVÉN ES', 'TU RELOJ')],
    preg=('vos', '¿Se te cansa', 'a vos también?'),
    lado='der', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
