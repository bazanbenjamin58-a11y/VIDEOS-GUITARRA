"""320 Un violín millonario en el taxi."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=320, nombre='Un violín millonario en el taxi', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡Se olvidó un violín de cuatro millones de dólares en un taxi! Pasó en Estados Unidos, en dos mil ocho. El chofer, Mohamed Khalil, lo encontró y lo devolvió. Para agradecerle, Philippe Quint les tocó media hora a los taxistas, ¡en plena parada! ¿Vos qué te olvidaste en un viaje?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "US$ 4 MILLONES", AC)
    for i in range(9):
        x = (i * 62 - t * 60) % 558 - 60
        a = 44 + (i * 37) % 3 * 5
        y = 118 + (i * 53) % 72
        x0, x1 = max(24, x), min(456, x + a)
        if x1 - x0 > 8:
            tp.rect(x0, y, x1, 300, fill=(206, 220, 242))
            for k in range(3):
                for j in range(2):
                    vx = x + 9 + j * 20
                    if 28 < vx < 440:
                        tp.rect(vx, y + 14 + k * 26, vx + 11, y + 28 + k * 26, fill=(255, 226, 130))
    tp.rect(24, 312, 456, 360, fill=(70, 78, 96))
    for i in range(8):
        x = (i * 62 - t * 260) % 496 - 30
        if 28 < x < 420:
            tp.rect(x, 333, x + 32, 340, fill=(255, 226, 130))
    b = 2.5 * math.sin(t * 17)
    amar = (255, 200, 40)
    tp.poly([(146, 236 + b), (184, 172 + b), (314, 172 + b), (352, 236 + b)], fill=amar, outline=TINTA, w=5)
    tp.poly([(166, 232 + b), (194, 184 + b), (242, 184 + b), (242, 232 + b)], fill=(190, 226, 246), outline=TINTA, w=4)
    tp.poly([(254, 232 + b), (254, 184 + b), (306, 184 + b), (332, 232 + b)], fill=(190, 226, 246), outline=TINTA, w=4)
    f = P.giro(212, 214 + b, 0.62, 62)
    tp.line([f(0, -20), f(0, -78)], 6, (70, 40, 24))
    for a, y, r in ((0, -8, 19), (0, 24, 24)):
        tp.circle(*f(a, y), r * 0.62 + 2, fill=TINTA)
    for a, y, r in ((0, -8, 19), (0, 24, 24)):
        tp.circle(*f(a, y), r * 0.62, fill=(200, 92, 34))
    tp.line([f(0, 34), f(0, -60)], 3, (250, 240, 214))
    tp.rect(100, 234 + b, 400, 304 + b, fill=amar, outline=TINTA, w=5, r=18)
    for i in range(17):
        for k in range(2):
            if (i + k) % 2 == 0:
                tp.rect(108 + i * 17, 256 + k * 9 + b, 125 + i * 17, 265 + k * 9 + b, fill=(30, 32, 40))
    tp.rect(214, 150 + b, 286, 174 + b, fill=WHITE, outline=TINTA, w=4, r=5)
    tp.text(250, 162 + b, "TAXI", "arialblack", 19, TINTA)
    tp.circle(394, 262 + b, 9, fill=(255, 250, 210), outline=TINTA, w=3)
    for x in (166, 334):
        tp.circle(x, 308, 31, fill=(34, 36, 46), outline=TINTA, w=4)
        tp.circle(x, 308, 15, fill=(206, 212, 224))
        for j in range(3):
            q = t * 9 + j * 2 * math.pi / 3
            tp.line([(x, 308), (x + 14 * math.cos(q), 308 + 14 * math.sin(q))], 4, (110, 118, 134))


SPEC = P.spec(
    320, "azul", "pop", ['SE OLVIDÓ EN UN', 'TAXI UN VIOLÍN', 'DE 4 MILLONES'], 'Paso', 'taxi', '¡EN UN TAXI!',
    fondos=[(None, 147), ('El chofer', 106), ('Para', 100)],
    poses=[(None, 'señala'), ('taxi', 'susto'), ('Paso', 'explica'), ('El chofer', 'festeja'), ('Para', 'explica'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paso', 'El chofer', 'UN STRADIVARIUS', 'PERDIDO EN 2008'), ('El chofer', 'Para', 'MOHAMED KHALIL', 'LO DEVOLVIÓ'), ('Para', 'Vos', 'UN CONCIERTO', 'PARA LOS TAXISTAS')],
    preg=('Vos', '¿Qué te olvidaste', 'en un viaje?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
