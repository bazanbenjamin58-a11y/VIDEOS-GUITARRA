"""457 El repuesto que terminó de cenicero."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=457, nombre='El repuesto que terminó de cenicero', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Este repuesto de Fender terminó lleno de cenizas! La Telecaster venía con una tapa cromada sobre el puente. Pero molestaba para apoyar la mano, y casi todos la sacaban… ¡y la usaban de cenicero! Por eso se llama ashtray: cenicero, en inglés. ¿Vos se la dejarías puesta?')


def dibujo(tp, w, h, t, ki):
    c = P.tramo(t, TT, "x", 1.3, 5)
    a = smooth(min(1, max(0, (c - 1.3) / 0.9)))
    P.tit(tp, w, "ASÍ VENÍA" if c < 1.7 else "¡Y ASÍ TERMINÓ!", AC, m=40)
    B = (32, 40, 34)
    tp.rect(28, 80, 452, 362, fill=(240, 246, 232))
    tp.poly([(29, 81)] + [(196 + 92 * math.sin(math.pi * k / 16) ** 0.7, 81 + 17.5 * k) for k in range(17)] + [(29, 361)], fill=(236, 190, 90), outline=B, w=5)
    tp.poly(P.suave([(28, 92), (120, 92), (170, 120), (182, 178), (30, 178)], 2), fill=(40, 40, 46), outline=B, w=3) if False else None
    tp.rect(66, 142, 238, 300, fill=(206, 212, 220), outline=B, w=4, r=6)
    z = P.giro(152, 176, 1, -14)
    tp.poly([z(-62, -13), z(62, -13), z(62, 13), z(-62, 13)], fill=(40, 40, 46), outline=B, w=3)
    for i in range(6):
        tp.circle(*z(-48 + i * 19, 0), 5, fill=(214, 220, 228))
    for i in range(3):
        tp.rect(84 + i * 47, 226, 122 + i * 47, 248, fill=(240, 200, 90), outline=B, w=3, r=5)
    for i in range(6):
        x = 92 + i * 24
        v_ = 2 * math.sin(t * 60 + i) if c > 2.6 and int(t * 4) % 6 == i else 0
        tp.line([(x, 82), (x + v_, 160), (x, 226), (x, 284)], 2 + i * 0.3, (110, 114, 124))
        tp.circle(x, 286, 5, fill=(90, 94, 104))
    x, y = 152 + 206 * a, 214 + 66 * a - 90 * math.sin(math.pi * a)
    g = P.giro(x, y, 1 - 0.12 * a, 180 * a)
    if a < 0.5:
        pts = [g(-96, 84), g(-96, -56), g(-84, -76), g(84, -76), g(96, -56), g(96, 84)]
        tp.poly(pts, fill=(222, 228, 236), outline=B, w=5)
        tp.poly([g(-84, 76), g(-84, -50), g(-60, -50), g(-60, 76)], fill=(250, 252, 255))
        tp.poly([g(40, 76), g(40, -50), g(52, -50), g(52, 76)], fill=(196, 204, 216))
        tp.line([g(-84, -48), g(84, -48)], 4, (176, 184, 196))
        tp.text(g(0, 14)[0], g(0, 14)[1], "F", "arialblack", 44 * (1 - a), (176, 184, 196))
    else:
        s = 1 - 0.12 * a
        X, Y = x, y
        tp.poly([(X - 84 * s, Y - 34 * s), (X + 84 * s, Y - 34 * s), (X + 70 * s, Y + 44 * s), (X - 70 * s, Y + 44 * s)], fill=(222, 228, 236), outline=B, w=5)
        tp.poly([(X - 74 * s, Y - 24 * s), (X - 56 * s, Y - 24 * s), (X - 48 * s, Y + 36 * s), (X - 62 * s, Y + 36 * s)], fill=(250, 252, 255))
        tp.poly([(X + 30 * s, Y - 24 * s), (X + 42 * s, Y - 24 * s), (X + 36 * s, Y + 36 * s), (X + 26 * s, Y + 36 * s)], fill=(196, 204, 216))
        tp.ellipse(X - 84 * s, Y - 48 * s, X + 84 * s, Y - 22 * s, fill=(150, 154, 164), outline=B, w=5)
        tp.ellipse(X - 58 * s, Y - 46 * s, X + 52 * s, Y - 27 * s, fill=(96, 94, 98))
        for i in range(7):
            tp.circle(X - 42 * s + i * 13 * s, Y - 38 * s + 4 * math.sin(i * 2.2), 4, fill=(176, 172, 172))
        if a > 0.98:
            for j in range(2):
                pts = [(X - 14 + j * 30 + 9 * math.sin(k * 0.6 + t * 3 + j * 2) * k / 12, Y - 44 * s - k * 7) for k in range(15)]
                tp.line(pts, 5, (186, 194, 190))
    if c > 2.4:
        tp.rect(284, 334, 432, 358, fill=(255, 226, 120), outline=B, w=3, r=6)
        tp.text(358, 346, "DECÍA FENDER" if False else "ASHTRAY COVER", "arialblack", 14, B)


SPEC = P.spec(
    457, "verde", "blues", ['ESTA PIEZA DE', 'TU GUITARRA ERA', 'UN CENICERO'], 'Telecaster', 'cenizas', '¡CENIZAS!',
    fondos=[(None, 88), ('molestaba', 80), ('ashtray', 102)],
    poses=[(None, 'señala'), ('cenizas', 'susto'), ('Telecaster', 'explica'), ('molestaba', 'explica'), ('ashtray', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Telecaster', 'molestaba', 'TAPA CROMADA', 'SOBRE EL PUENTE'), ('molestaba', 'ashtray', 'NO DEJABA APOYAR', 'LA MANO'), ('ashtray', 'Vos', 'ASHTRAY =', 'CENICERO')],
    preg=('Vos', '¿Se la dejarías', 'puesta?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'la usaban'})
