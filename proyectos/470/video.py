"""470 Los árboles que aplauden en la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=470, nombre='Los árboles que aplauden en la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¡En la Biblia, los árboles aplauden! Isaías cincuenta y cinco habla de un pueblo que vuelve a casa después de años. Los montes cantan de alegría a su paso, y todos los árboles del campo baten palmas. ¡La naturaleza entera hace de banda! ¿Qué sonido tiene tu lugar favorito?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BANDA DEL BOSQUE", AC, m=38)
    B = (30, 50, 36)
    tp.rect(28, 80, 452, 362, fill=(170, 220, 246))
    tp.circle(80, 124, 25, fill=(255, 236, 150))
    P.rayos(tp, 80, 124, 31, 42, 12, (255, 236, 150), t * 0.6, 5)
    for k, (x, y, h, col) in enumerate(((150, 262, 128, (130, 160, 190)), (330, 262, 146, (110, 146, 180)))):
        s = 4 * math.sin(t * 2.4 + k)
        tp.poly([(x - 104, y), (x - 40, y - h * 0.62 + s), (x, y - h + s), (x + 38, y - h * 0.66 + s), (x + 104, y)], fill=col, outline=B, w=4)
        tp.poly([(x - 21, y - h * 0.82 + s), (x, y - h + s), (x + 21, y - h * 0.84 + s), (x + 8, y - h * 0.76 + s), (x, y - h * 0.84 + s), (x - 9, y - h * 0.74 + s)], fill=WHITE)
        for d in (-14, 14):
            tp.circle(x + d, y - h * 0.54 + s, 4.4, fill=B)
        o = 6 + 10 * abs(math.sin(t * 2.4 + k))
        tp.ellipse(x - 12, y - h * 0.44 + s, x + 12, y - h * 0.44 + s + o, fill=(120, 40, 60), outline=B, w=3)
    tp.poly([(28, 262), (130, 244), (250, 262), (360, 246), (452, 260), (452, 362), (28, 362)], fill=(150, 206, 110))
    tp.poly([(214, 362), (266, 362), (252, 262), (240, 262)], fill=(236, 206, 150))
    ap = abs(math.sin(t * 5))
    for k, (x, y, e) in enumerate(((84, 352, 1.0), (176, 338, 0.8), (312, 338, 0.8), (400, 352, 1.0))):
        q = 1 - ap if k % 2 else ap
        b = 4 * math.sin(t * 5 + k)
        tp.line([(x, y), (x + b * 0.4, y - 62 * e)], 25 * e, B)
        tp.line([(x, y), (x + b * 0.4, y - 62 * e)], 17 * e, (150, 98, 60))
        for a, c_, r in ((-26, -84, 26), (26, -84, 26), (0, -108, 30), (-14, -70, 22), (14, -70, 22)):
            tp.circle(x + (a + b * 0.5) * e, y + c_ * e, r * e + 3, fill=B)
        for a, c_, r in ((-26, -84, 26), (26, -84, 26), (0, -108, 30), (-14, -70, 22), (14, -70, 22)):
            tp.circle(x + (a + b * 0.5) * e, y + c_ * e, r * e, fill=((80, 170, 80), (110, 190, 80), (60, 150, 90), (130, 190, 70))[k])
        yc = y - 88 * e
        for d in (-9, 9):
            tp.arc(x + (d + b * 0.5) * e, yc - 2, 5 * e, 200, 340, 3, B)
        tp.arc(x + b * 0.5 * e, yc + 4, 8 * e, 10, 170, 4, B)
        for d in (-1, 1):
            hx = x + d * (4 + 25 * q) * e
            hy = y - 44 * e
            L = [(x + d * 11 * e, y - 58 * e), (x + d * 38 * e, y - 40 * e - 8 * q), (hx, hy)]
            tp.line(L, 12 * e, B)
            tp.line(L, 7 * e, (150, 98, 60))
            for f in (-1, 0, 1):
                tp.ellipse(hx - 5 * e + f * 3, hy - (12 + 3 * (f == 0)) * e, hx + 5 * e + f * 3, hy + 2, fill=(140, 210, 90), outline=B, w=2)
        if q < 0.18:
            P.rayos(tp, x, y - 50 * e, 13 * e, 24 * e, 7, (255, 250, 210), 0, 4)
    P.monigote(tp, 240, 352 - 3 * abs(math.sin(t * 5)), 0.6, (230, 90, 70), pelo=(60, 40, 32), brazos=(120, 120), boca=1)
    P.notas(tp, t, 214, 270, 220, 100, 3, (30, 110, 60), 0.75)


SPEC = P.spec(
    470, "verde", "bossa", ['LA BIBLIA DICE', 'QUE LOS ÁRBOLES', 'APLAUDEN'], 'Isaias', 'aplauden', '¡CLAP, CLAP!',
    fondos=[(None, 85), ('montes', 160), ('palmas', 121)],
    poses=[(None, 'señala'), ('aplauden', 'festeja'), ('Isaias', 'explica'), ('montes', 'explica'), ('palmas', 'festeja'), ('Que sonido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Isaias', 'montes', 'ISAÍAS 55:12:', 'VOLVER A CASA'), ('montes', 'arboles del', 'LOS MONTES', 'CANTAN'), ('arboles del', 'Que sonido', 'Y LOS ÁRBOLES', 'BATEN PALMAS')],
    preg=('Que sonido', '¿Qué sonido tiene', 'tu lugar?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
