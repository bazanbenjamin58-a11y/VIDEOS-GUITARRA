"""538 El serrucho que canta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=538, nombre='El serrucho que canta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 72),
           texto='¡Este serrucho no corta: canta! Lo agarrás entre las rodillas, lo doblás como una ese, y pasás un arco de violín por el lado sin dientes. Cuanto más lo doblás, más aguda sale la nota. ¡Parece un fantasma cantando! Marlene Dietrich se lo tocaba a los soldados, en la Segunda Guerra. ¿Te animás con el de tu casa?')


def dibujo(tp, w, h, t, ki):
    k = 1 if TT and t >= TT["x"] else 0
    B = (24, 40, 34)
    b = 0.5 - 0.5 * math.cos(t * 1.7)
    P.tit(tp, w, "PARA LOS SOLDADOS" if k else "MÁS DOBLADO, MÁS AGUDO" if TT and t >= TT["m"] or not TT else "¡CON UN ARCO!", AC, m=36 if k else 29 if TT and t >= TT["m"] or not TT else 44)

    def sierra(x0, y0, e, d=1, mano=None):
        tx, ty = x0 + d * e * (18 + 104 * b), y0 - e * (190 - 34 * b)
        pts = []
        for i in range(25):
            u = i / 24
            pts.append((x0 + (tx - x0) * u ** 1.4 + d * e * 24 * b * math.sin(2 * math.pi * u) + 1.4 * math.sin(t * 50 + i) * b, y0 + (ty - y0) * u))
        L, R_ = [], []
        for i, (a, c) in enumerate(pts):
            p0, p1 = pts[max(0, i - 1)], pts[min(24, i + 1)]
            n = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) or 1
            nx, ny = -(p1[1] - p0[1]) / n, (p1[0] - p0[0]) / n
            wd = e * (36 - 24 * i / 24)
            L.append((a + d * nx * -wd * 0.5, c + d * ny * -wd * 0.5))
            q = wd * 0.5 + (6 * e if i % 2 else 0)
            R_.append((a + d * nx * q, c + d * ny * q))
        tp.poly(L + R_[::-1], fill=(206, 214, 222), outline=B, w=4)
        tp.line([(a + 5 * d * e, c) for a, c in L[2:-2]], 3, (244, 248, 252))
        tp.poly(P.suave([(x0 - 26 * e, y0 - 4), (x0 + 26 * e, y0 - 4), (x0 + 30 * e, y0 + 46 * e), (x0 - 22 * e, y0 + 50 * e)]), fill=(196, 126, 66), outline=B, w=4)
        tp.ellipse(x0 - 8 * e, y0 + 12 * e, x0 + 12 * e, y0 + 34 * e, fill=(228, 244, 234), outline=B, w=3)
        return tx, ty, L[11]
    if not k:
        tp.rect(28, 82, 452, 362, fill=(228, 244, 234))
        tx, ty, me = sierra(176, 292, 1.0)
        # rodillas
        for d in (-1, 1):
            tp.poly(P.suave([(176 + d * 28, 362), (176 + d * 24, 316), (176 + d * 40, 298), (176 + d * 84, 304), (176 + d * 118, 340), (176 + d * 122, 362)]), fill=(70, 96, 150), outline=B, w=5)
        # mano en la punta
        tp.line([(438, 100), (tx + 10, ty - 4)], 30, B)
        tp.line([(438, 100), (tx + 10, ty - 4)], 21, (214, 80, 70))
        tp.line([(tx + 44, ty - 4 + (104 - ty) * 34 / max(60, 428 - tx)), (tx + 10, ty - 4)], 21, (238, 194, 158))
        tp.circle(tx + 6, ty - 2, 16, fill=(238, 194, 158), outline=B, w=4)
        # arco
        o = 26 * math.sin(t * 4.2)
        x1 = me[0] + 4
        tp.line([(x1 - 106 + o, me[1] - 14), (x1 + 6 + o, me[1] - 18)], 9, B)
        tp.line([(x1 - 106 + o, me[1] - 14), (x1 + 6 + o, me[1] - 18)], 4, (196, 126, 66))
        tp.line([(x1 - 104 + o, me[1] - 2), (x1 + 6 + o, me[1] - 6)], 4, (120, 110, 100))
        tp.line([(44, me[1] + 60), (x1 - 104 + o, me[1] - 6)], 28, B)
        tp.line([(44, me[1] + 60), (x1 - 104 + o, me[1] - 6)], 19, (214, 80, 70))
        tp.circle(x1 - 104 + o, me[1] - 7, 15, fill=(238, 194, 158), outline=B, w=4)
        tp.rect(24, me[1] + 20, 28, me[1] + 90, fill=WHITE)
        # fantasmita que sube con la nota
        gx, gy = 392, 306 - 128 * b + 4 * math.sin(t * 5)
        tp.poly(P.suave([(gx - 30, gy + 32), (gx - 32, gy - 6), (gx - 18, gy - 32), (gx + 18, gy - 32), (gx + 32, gy - 6), (gx + 30, gy + 32), (gx + 16, gy + 22 + 3 * math.sin(t * 9)), (gx, gy + 34), (gx - 16, gy + 22 - 3 * math.sin(t * 9))]), fill=WHITE, outline=B, w=4)
        for d in (-1, 1):
            tp.circle(gx + d * 10, gy - 9, 4.4, fill=B)
        tp.ellipse(gx - 6 - 2 * b, gy + 2, gx + 6 + 2 * b, gy + 12 + 7 * b, fill=B)
        tp.text(gx, gy - 50 if gy > 214 else gy + 54, "¡UUUH!", "arialblack", 20 + 6 * b, AC)
    else:
        tp.rect(28, 82, 452, 362, fill=(92, 120, 96))
        for i in range(3):
            tp.poly([(70 + i * 150, 82), (130 + i * 150, 82), (240 + (i - 1) * 30 + 60, 320), (240 + (i - 1) * 30 - 60, 320)], fill=(112, 142, 112))
        tp.rect(28, 300, 452, 362, fill=(150, 104, 70), outline=B, w=4)
        s = math.sin(t * 4)
        P.figura(tp, 214, 318, 1.0, (240, 220, 160), pelo=(250, 220, 130), brazos=(34, 62 - 20 * b), codos=(-30 + 12 * s, 40), falda="larga", largo=True, borde=B, boca=0.3)
        tx, ty, me = sierra(258, 262, 0.62)
        o = 14 * math.sin(t * 4.2)
        tp.line([(me[0] - 74 + o, me[1] - 6), (me[0] + 12 + o, me[1] - 8)], 7, B)
        tp.line([(me[0] - 74 + o, me[1] - 6), (me[0] + 12 + o, me[1] - 8)], 3, (196, 126, 66))
        for i in range(7):
            x = 58 + i * 60
            y = 352 - 4 * abs(math.sin(t * 3 + i))
            tp.circle(x, y, 20, fill=((238, 194, 158), (200, 146, 106), (120, 78, 52))[i % 3], outline=B, w=3)
            tp.poly(P.suave([(x - 27, y - 2), (x - 22, y - 23), (x, y - 31), (x + 22, y - 23), (x + 27, y - 2), (x, y - 8)]), fill=(84, 100, 62), outline=B, w=4)
        tp.rect(28, 356, 452, 376, fill=CARD)
        P.notas(tp, t, 330, 420, 230, 120, 4, (255, 226, 130), 1.0)


SPEC = P.spec(
    538, "verde", "lofi", ['ESTE SERRUCHO', 'NO CORTA:', 'CANTA'], 'agarras', 'serrucho', '¿UN SERRUCHO?',
    fondos=[(None, 80), ('fantasma', 122), ('Marlene', 109)],
    poses=[(None, 'señala'), ('serrucho', 'susto'), ('agarras', 'explica'), ('fantasma', 'festeja'), ('Marlene', 'explica'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('agarras', 'Cuanto', 'RODILLAS, UNA ESE', 'Y UN ARCO'), ('Cuanto', 'Marlene', 'MÁS DOBLADO,', 'MÁS AGUDO'), ('Marlene', 'animas', 'MARLENE DIETRICH,', '1944')],
    preg=('animas', '¿Te animás con', 'el de tu casa?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Cuanto mas', 'x': 'Marlene'})
