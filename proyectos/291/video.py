"""291 El luthier de los camarines."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=291, nombre='El luthier de los camarines', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 64),
           texto='¡Este luthier vendía sus guitarras colándose en los camarines! Paul Reed Smith iba a los recitales, y les mostraba su trabajo a las estrellas. El trato era simple: si no te enamorás, te devuelvo la plata. Así llegó a Carlos Santana, ¡y después nació PRS! ¿Vos te hubieras animado?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CAMARÍN", AC)
    u = P.ida_vuelta(t, 0.9, 0.6)
    tp.rect(150, 90, 330, 356, fill=(60, 48, 30), outline=AC, w=5)
    tp.rect(162, 102, 318, 356, fill=(255, 224, 140) if u > 0.1 else (90, 70, 40))
    if u > 0.1:
        for i in range(5):
            tp.circle(180 + i * 30, 120, 8, fill=WHITE)
        x = 380 - 150 * u
        P.monigote(tp, 214, 354, 1.2, (150, 60, 160), pelo=(30, 22, 20), brazos=(100, 100), boca=0.8 * u)
        guitar(tp, x + 40, 268, 0.34, 24, "electrica")
    k = 1 - 0.78 * u
    x1 = 162 + 156 * k
    tp.poly([(162, 102), (x1, 102 - 16 * u), (x1, 356 + 14 * u), (162, 356)], fill=(150, 34, 44), outline=WHITE, w=4)
    cx = (162 + x1) / 2
    e = []
    for i in range(10):
        r = 34 if i % 2 == 0 else 14
        q = -math.pi / 2 + i * math.pi / 5
        e.append((cx + r * k * math.cos(q), 186 + r * math.sin(q)))
    tp.poly(e, fill=AC)
    tp.circle(x1 - 14 * k, 240, 7, fill=AC)
    for s in (-1, 1):
        P.nota(tp, 240 + s * 178, 230 + 12 * math.sin(t * 3 + s), 1.1, AC)


SPEC = P.spec(
    291, "oro", "rock", ['VENDÍA SUS', 'GUITARRAS EN', 'LOS CAMARINES'], 'Paul', 'camarines', '¡SE COLABA!',
    fondos=[(None, 103), ('Paul', 91), ('Santana', 88)],
    poses=[(None, 'señala'), ('camarines', 'susto'), ('Paul', 'explica'), ('trato', 'explica'), ('Santana', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paul', 'trato', 'LES MOSTRABA', 'SU TRABAJO'), ('trato', 'Asi llego', '¿NO TE GUSTA?', 'TE DEVUELVO LA PLATA'), ('Asi llego', 'Vos', 'SANTANA SE SUMÓ', 'Y NACIÓ PRS')],
    preg=('Vos', '¿Vos te', 'hubieras animado?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
