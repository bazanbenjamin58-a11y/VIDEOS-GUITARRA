"""661 El cuerno más largo de la montaña."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=661, nombre='El cuerno más largo de la montaña', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 74),
           texto='¡Este instrumento mide más de tres metros, y no tiene teclas ni agujeros! Es el cuerno de los Alpes. Los pastores suizos lo tocaban para juntar a las vacas a la hora del ordeñe. ¿Y la curva de abajo? Buscaban un abeto que hubiera crecido torcido en la ladera, y lo ahuecaban. ¿Y las notas? ¡Salen solo con los labios! ¿Te animás a soplarlo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "n"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("¡A ORDEÑAR!", "NACIÓ TORCIDO", "¡PURO LABIO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cuerno(pts, r0, r1, col):
        L = []
        for (a, b), (c, d) in zip(pts, pts[1:]):
            for i in range(10):
                L.append((a + (c - a) * i / 10, b + (d - b) * i / 10))
        L.append(pts[-1])
        n = len(L)
        for q in (0, 1):
            for i, (x, y) in enumerate(L):
                r = r0 + (r1 - r0) * (i / n) ** 1.3
                tp.circle(x, y, r + (4 if q == 0 else 0), fill=B if q == 0 else col)

    def vaca(x, y, e, d=1):
        for i in (-26, -14, 14, 26):
            tp.line([(x + i * e, y - 20 * e), (x + i * e, y)], 8 * e, B)
        tp.ellipse(x - 36 * e, y - 48 * e, x + 36 * e, y - 12 * e, fill=(250, 246, 240), outline=B, w=4 * e)
        tp.ellipse(x - 16 * e, y - 44 * e, x + 6 * e, y - 26 * e, fill=(130, 84, 56))
        tp.ellipse(x + 14 * e, y - 32 * e, x + 28 * e, y - 18 * e, fill=(130, 84, 56))
        tp.ellipse(x + (36 * d - 14) * e, y - 66 * e, x + (36 * d + 14) * e, y - 36 * e, fill=(250, 246, 240), outline=B, w=4 * e)
        tp.ellipse(x + (40 * d - 11) * e, y - 50 * e, x + (40 * d + 11) * e, y - 36 * e, fill=(244, 180, 170), outline=B, w=3 * e)
        tp.circle(x + (36 * d - 5) * e, y - 57 * e, 2.6 * e, fill=B)
        tp.circle(x + (36 * d + 5) * e, y - 57 * e, 2.6 * e, fill=B)
        tp.circle(x + 26 * d * e, y - 28 * e, 7 * e, fill=(255, 206, 70), outline=B, w=3 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(160, 214, 246))
        for x, h, r in ((110, 150, 110), (250, 190, 140), (390, 140, 100)):
            x0, x1 = max(28, x - r), min(452, x + r)
            y0 = 290 - h * (1 - (x - x0) / r)
            y1 = 290 - h * (1 - (x1 - x) / r)
            tp.poly([(x0, 290), (x0, y0), (x, 290 - h), (x1, y1), (x1, 290)], fill=(120, 140, 180))
            tp.poly([(x, 290 - h), (x + r * 0.3, 290 - h * 0.7), (x + r * 0.1, 290 - h * 0.76), (x - r * 0.06, 290 - h * 0.66), (x - r * 0.3, 290 - h * 0.7)], fill=WHITE)
        tp.poly([(28, 270), (150, 250), (300, 262), (452, 236), (452, 360), (28, 360)], fill=(120, 190, 90))
        vaca(300, 262 + 2 * s, 0.62, -1)
        vaca(406, 250 - 2 * s, 0.7, -1)
        P.figura(tp, 92, 352, 1.02, (214, 60, 60), pelo=(214, 170, 90), barba=(214, 170, 90), brazos=(22, 62), codos=(24, 4), boca=0.3, falda=None, largo=False, pant=(80, 60, 50), sombrero=(70, 100, 70), borde=B)
        cuerno([(114, 190), (170, 216), (230, 246), (290, 276), (340, 300), (376, 312), (404, 308), (422, 290), (430, 268)], 5, 21, (214, 160, 96))
        tp.ellipse(410, 250, 452, 272, fill=(120, 76, 46), outline=B, w=5)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            P.nota(tp, 424 - 90 * u, 236 - 110 * u, 0.8 + 0.3 * u, (214, 50, 60))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 240))
        tp.poly([(28, 180), (452, 330), (452, 360), (28, 360)], fill=(120, 180, 96))
        for x, y, e in ((400, 314, 0.8), (60, 194, 0.7)):
            tp.rect(x - 6 * e, y - 40 * e, x + 6 * e, y, fill=(130, 84, 56), outline=B, w=3)
            for i in range(3):
                tp.poly([(x - (40 - i * 9) * e, y - (30 + i * 34) * e), (x + (40 - i * 9) * e, y - (30 + i * 34) * e), (x, y - (84 + i * 34) * e)], fill=(60, 130, 90), outline=B, w=3)
        cuerno([(176, 236), (206, 262), (236, 268), (262, 250), (274, 214), (280, 170)], 20, 12, (160, 104, 66))
        for i in range(3):
            w_ = 58 - i * 13
            tp.poly([(281 - w_, 176 - i * 30 + 2 * s), (281 + w_, 176 - i * 30 + 2 * s), (283, 128 - i * 24)], fill=((60, 130, 90), (72, 146, 100))[i % 2], outline=B, w=4)
        P.figura(tp, 120, 330, 0.86, (214, 60, 60), pelo=(214, 170, 90), barba=(214, 170, 90), brazos=(26, 84), codos=(20, 8), boca=0.8, falda=None, largo=False, pant=(80, 60, 50), sombrero=(70, 100, 70), borde=B)
        tp.text(378, 116 + 4 * s, "¡ESTE!", "arialblack", 29, (214, 50, 60))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 190))
        g = 5 * math.sin(t * 22)
        x, y = 116, 222
        tp.poly(P.suave([(x - 62, y), (x - 40, y - 34), (x - 14, y - 44), (x + 4, y - 36), (x + 22, y - 44), (x + 46, y - 34), (x + 66, y), (x + 40, y - 7 - g * 0.5), (x, y - 5 - g * 0.5), (x - 36, y - 7 - g * 0.5)]), fill=(226, 80, 90), outline=B, w=5)
        tp.poly(P.suave([(x - 62, y), (x - 36, y + 7 + g * 0.5), (x, y + 6 + g * 0.5), (x + 40, y + 7 + g * 0.5), (x + 66, y), (x + 44, y + 38), (x + 2, y + 50), (x - 40, y + 38)]), fill=(240, 104, 112), outline=B, w=5)
        tp.poly([(192, y - 26), (214, y - 15), (270, y - 13), (270, y + 13), (214, y + 15), (192, y + 26)], fill=(214, 160, 96), outline=B, w=5)
        N = ("DO", "SOL", "DO", "MI", "SOL")
        h = int(t * 2) % 5
        for i in range(5):
            yy = 330 - i * 50
            on = i == h
            P.onda(tp, 280, 372, yy, 13 if on else 5, t, (214, 50, 60) if on else (150, 130, 130), 6 if on else 4, 0.05 + i * 0.03, 0)
            tp.text(414, yy, N[i], "arialblack", 28 if on else 21, (214, 50, 60) if on else B)
        tp.text(116, 316, "¡BRRRR!", "arialblack", 25 + 2 * s, B)


SPEC = P.spec(
    661, "azul", "folk", ['MIDE MÁS DE', 'TRES METROS', 'Y SE SOPLA'], 'Es el cuerno', 'tres metros', '¿¡TRES METROS!?',
    fondos=[(None, 160), ('Y la curva', 85), ('Y las notas', 101)],
    poses=[(None, 'señala'), ('tres metros', 'susto'), ('Es el cuerno', 'explica'), ('las vacas', 'festeja'), ('Y la curva', 'explica'), ('torcido', 'susto'), ('Salen solo', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es el cuerno', 'Y la curva', 'EL CUERNO', 'DE LOS ALPES'), ('Y la curva', 'Y las notas', 'UN ABETO QUE', 'CRECIÓ TORCIDO'), ('Y las notas', 'Te animas', 'PURA FUERZA', 'DE LABIOS')],
    preg=('Te animas', '¿Te animás', 'a soplarlo?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Y la curva', 'n': 'Y las notas'})
