"""446 La Macarena en realidad era Diana."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=446, nombre='La Macarena en realidad era Diana', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡La Macarena en realidad se llamaba Diana! Los del Río, un dúo español, estaban en una fiesta en Caracas. Vieron bailar a Diana Patricia Cubillán, y uno le improvisó un piropo. Después le cambiaron el nombre… ¡y fue catorce semanas número uno! ¿Te acordás los pasos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡EEEH… DIANA!", AC)
    B = (56, 22, 28)
    tp.rect(44, 82, 450, 362, fill=(255, 214, 190))
    n = int(t * 2.2)
    for r in range(3):
        for i in range(8):
            c = ((250, 120, 90), (255, 190, 70), (240, 90, 130), (120, 200, 190))[(i + r * 3 + n) % 4]
            tp.poly([(44 + i * 50.75, 300 + r * 21), (44 + (i + 1) * 50.75, 300 + r * 21), (44 + (i + 1) * 50.75, 321 + r * 21), (44 + i * 50.75, 321 + r * 21)], fill=c, outline=(255, 236, 220), w=2)
    tp.line([(247, 82), (247, 98)], 3, B)
    tp.circle(247, 118, 21, fill=(206, 214, 232), outline=B, w=3)
    for a in range(3):
        tp.line([(228, 110 + a * 9), (266, 110 + a * 9)], 2, (150, 160, 190))
        tp.line([(238 + a * 9, 99), (238 + a * 9, 138)], 2, (150, 160, 190))
    P.rayos(tp, 247, 118, 27, 40, 10, (255, 250, 230), t * 2, 5)
    pasos = ((90, 24), (90, 90), (128, 90), (128, 128), (164, 128), (164, 164), (30, 164), (30, 30))
    p = int(t * 2.6) % 8
    for i, (x, col, pl, e) in enumerate(((112, (250, 170, 40), (60, 36, 28), 1.0), (247, (220, 40, 70), (40, 26, 26), 1.22), (382, (90, 120, 210), (170, 100, 40), 1.0))):
        q = pasos[(p + (0 if i == 1 else 0)) % 8]
        b = 4 * abs(math.sin(t * 8.2))
        mv = 5 * math.sin(t * 8.2)
        yb = 354 - b
        P.monigote(tp, x + mv * 0.4, yb, e, col, pelo=pl, brazos=q, boca=0.6 * abs(math.sin(t * 8.2)), pant=(240, 196, 160))
        xx = x + mv * 0.4
        tp.poly(P.suave([(xx - 21 * e, yb - 48 * e), (xx + 21 * e, yb - 48 * e), (xx + (34 + mv) * e, yb - 20 * e), (xx + (12 + mv) * e, yb - 14 * e), (xx - (12 - mv) * e, yb - 18 * e), (xx - (34 - mv) * e, yb - 20 * e)], 5), fill=col, outline=B, w=3)
        yh = yb - 116 * e
        for d in (-1, 1):
            tp.poly(P.suave([(xx + d * 19 * e, yh - 8 * e), (xx + d * 29 * e, yh + 8 * e), (xx + d * 26 * e, yh + 27 * e), (xx + d * 17 * e, yh + 14 * e)]), fill=pl, outline=B, w=2)
        if i == 1:
            tp.circle(xx + 18 * e, yh - 16 * e, 9 * e, fill=(255, 206, 70), outline=B, w=2)
    P.notas(tp, t, 160, 210, 190, 100, 2, AC, 0.7)
    P.notas(tp, t + 0.4, 300, 344, 190, 100, 2, AC, 0.7)


SPEC = P.spec(
    446, "rojo", "pop", ['LA MACARENA NO', 'SE LLAMABA', 'MACARENA'], 'Caracas', 'Diana', '¡ERA DIANA!',
    fondos=[(None, 144), ('improviso', 156), ('catorce', 103)],
    poses=[(None, 'señala'), ('Diana', 'susto'), ('Caracas', 'explica'), ('improviso', 'explica'), ('catorce', 'festeja'), ('Te acordas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Caracas', 'improviso', 'UNA FIESTA EN', 'CARACAS, 1992'), ('improviso', 'catorce', 'LE IMPROVISARON', 'EL ESTRIBILLO'), ('catorce', 'Te acordas', '14 SEMANAS', 'NÚMERO UNO')],
    preg=('Te acordas', '¿Te acordás', 'los pasos?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
