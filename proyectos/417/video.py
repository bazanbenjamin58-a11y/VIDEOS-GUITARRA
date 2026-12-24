"""417 El hit que fracasó dos veces."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=417, nombre='El hit que fracasó dos veces', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Take On Me fracasó dos veces antes de ser número uno! La primera versión de a-ha vendió apenas trescientos discos. La regrabaron, y nada. La tercera vez hicieron un video que mezclaba dibujos y actores… ¡y llegó a la cima! ¿Vos cuántas veces intentás antes de rendirte?')


def dibujo(tp, w, h, t, ki):
    c = t % 4.8
    if TT:
        c = min(t % 2.4, 1.19) if t < TT["b"] - 0.1 else min(1.3 + t - TT["b"], 2.09) if t < TT["c"] - 0.1 else min(2.2 + t - TT["c"], 4.7)
    n = 0 if c < 1.2 else 1 if c < 2.1 else 2
    P.tit(tp, w, "INTENTO %d" % (n + 1), AC)
    B, gr = (30, 28, 40), (120, 120, 128)
    tp.rect(30, 80, 450, 362, fill=(246, 244, 238))
    tp.rect(46, 96, 290, 346, outline=B, w=6)
    d = int(t * 8) % 3
    for i in range(13):
        x = 58 + i * 18 + d
        tp.line([(x, 104 + (i * 13) % 20), (max(54, x - 26), 150 + (i * 17) % 26)], 2, (196, 196, 202))
    for i in range(9):
        tp.line([(58 + i * 25 + d, 336), (76 + i * 25 + d, 322)], 2, (196, 196, 202))
    m = 0
    if n == 2:
        m = smooth(min(1, (c - 2.1) / 0.5))
    P.monigote(tp, 150 + d, 340, 1.5, (222, 222, 226), pelo=(110, 110, 118), piel=(244, 244, 244), brazos=(16, 88) if n == 2 else (14, 14), borde=(60, 60, 70), pant=(170, 170, 178))
    y0 = 340 - 82 * 1.5
    if n < 2:
        tp.text(372, 150, ("300", "NADA")[n], "arialblack", (56, 44)[n], B)
        tp.text(372, 194, ("DISCOS", "DE NADA")[n], "arialblack", (28, 25)[n], gr)
        k = min(1, (c - (0.35, 1.45)[n]) / 0.12)
        if k > 0:
            s = 44 * k
            for a in (-1, 1):
                tp.line([(372 - s, 278 - a * s), (372 + s, 278 + a * s)], 20, (222, 40, 60))
    else:
        x1 = 200 + 150 * m
        tp.line([(180, y0), (min(290, x1), y0 + 4)], 23, (60, 60, 70))
        tp.line([(180, y0), (min(290, x1), y0 + 4)], 16, (222, 222, 226))
        if x1 > 290:
            tp.line([(290, y0 + 4), (x1, y0 + 2)], 23, B)
            tp.line([(290, y0 + 4), (x1, y0 + 2)], 16, (60, 120, 220))
            tp.circle(x1 + 8, y0 + 2, 13, fill=(240, 194, 156), outline=B, w=4)
            for a, b in ((-60, -40), (-20, -44), (20, 44), (60, 40)):
                tp.line([(290 + a * 0.12, y0 + b * 0.5), (290 + a * 0.4, y0 + b * 1.1)], 5, AC)
        P.monigote(tp, 404, 346, 1.18, (236, 80, 130), pelo=(120, 70, 40), brazos=(82 * m + 10, 14), boca=0.5 * m)
        if c > 2.7:
            q = 1 + 0.08 * math.sin(t * 8)
            P.rayos(tp, 372, 140, 44 * q, 58 * q, 12, (255, 196, 60), t, 6)
            tp.circle(372, 140, 40 * q, fill=(255, 206, 70), outline=B, w=4)
            tp.text(372, 142, "N° 1", "arialblack", 27, B)


SPEC = P.spec(
    417, "violeta", "pop", ['ESTE HIT FRACASÓ', 'DOS VECES ANTES', 'DE EXPLOTAR'], 'primera', 'fracaso', '¡FRACASÓ!',
    fondos=[(None, 86), ('regrabaron', 141), ('tercera', 104)],
    poses=[(None, 'señala'), ('fracaso', 'susto'), ('primera', 'explica'), ('regrabaron', 'explica'), ('tercera', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('primera', 'regrabaron', 'PRIMER INTENTO:', '300 DISCOS'), ('regrabaron', 'tercera', 'SEGUNDO INTENTO:', 'NADA'), ('tercera', 'Vos', 'EL VIDEO DIBUJADO:', '¡NÚMERO 1!')],
    preg=('Vos', '¿Cuántas veces', 'lo intentás?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'regrabaron', 'c': 'tercera'})
