"""450 El guitarrista que tocó con los pies para el Papa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=450, nombre='El guitarrista que tocó con los pies para el Papa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Nació sin brazos, y tocó la guitarra para el Papa… con los pies! Tony Meléndez, de Nicaragua, cantó en Los Ángeles en mil novecientos ochenta y siete. Cuando terminó, Juan Pablo Segundo bajó del escenario para abrazarlo… ¡y darle un beso! ¿A vos qué te cuesta más?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DEDOS DE LOS PIES", AC, m=39)
    B, piel = (30, 36, 60), (214, 160, 118)
    tp.rect(28, 80, 452, 362, fill=(255, 238, 200))
    P.rayos(tp, 150, 168, 74, 130 if False else 96, 14, (255, 250, 230), t * 0.3, 14)
    tp.rect(28, 312, 452, 362, fill=(206, 160, 110))
    tp.line([(28, 312), (452, 312)], 4, B)
    x, y = 120, 148 + 1.6 * math.sin(t * 3)
    tp.rect(x - 34, 276, x + 30, 292, fill=(120, 76, 44), outline=B, w=4, r=4)
    for d in (-28, 24):
        tp.line([(x + d, 292), (x + d * 1.15, 344)], 7, B)
    tp.line([(x - 34, 278), (x - 40, 208)], 7, B)
    m = [6 * math.sin(t * 9 + k * 1.6) for k in (0, 1)]
    guitar(tp, 236, 322, 0.36, 90, "acustica")
    for k, (hx, tono) in enumerate(((286 + m[0], (46, 60, 110)), (228 + m[1] * 0.6, (58, 74, 130)))):
        L = [(x + 4, 262), (x + 76, 232 + 10 * k), (hx - 20, 296)]
        tp.line(L, 31, B)
        tp.line(L, 23, tono)
        z = P.giro(hx - 18, 298, 1, 22)
        tp.poly(P.suave([z(-10, -10), z(20, -9), z(42, 2), z(40, 13), z(-8, 13)], 4), fill=piel, outline=B, w=3)
        for j in range(4):
            tp.circle(*z(38 - j * 3 + 2, 14 - j * 6), 4.4, fill=piel, outline=B, w=2)
    tp.poly(P.suave([(x - 31, 200), (x - 26, 178), (x, 170), (x + 26, 178), (x + 31, 200), (x + 26, 276), (x - 28, 276)], 6), fill=(60, 140, 200), outline=B, w=4)
    tp.poly([(x - 10, 172), (x + 10, 172), (x, 192)], fill=piel)
    tp.circle(x, y, 27, fill=piel, outline=B, w=4)
    tp.poly(P.suave([(x - 28, y + 2), (x - 26, y - 22), (x, y - 32), (x + 27, y - 20), (x + 28, y + 2), (x + 18, y - 12), (x - 16, y - 12)]), fill=(40, 30, 28), outline=B, w=2)
    tp.line([(x - 9, y + 11), (x + 9, y + 11)], 5, (40, 30, 28))
    for d in (-9, 9):
        tp.arc(x + d, y + 2, 5, 200, 340, 3, B)
    tp.ellipse(x - 7, y + 14, x + 7, y + 17 + 6 * abs(math.sin(t * 6)), fill=(150, 40, 50))
    P.notas(tp, t, 200, 300, 236, 104, 4, (30, 100, 210), 0.8)
    q = P.ida_vuelta(t + 0.8, 0.9, 0.8)
    xp = 424 - 12 * smooth(q)
    yb = 352 - 3 * abs(math.sin(t * 5))
    B2 = (120, 124, 146)
    tp.poly(P.suave([(xp - 16, yb - 96), (xp + 16, yb - 96), (xp + 27, yb), (xp - 27, yb)], 3), fill=WHITE, outline=B, w=4)
    for d in (-1, 1):
        L = [(xp + d * 13, yb - 88), (xp + d * 34, yb - 92 - 10 * q), (xp + d * 40 - (6 if d > 0 else 0), yb - 120 - 8 * q)]
        L = [(min(446, a), b) for a, b in L]
        tp.line(L, 17, B)
        tp.line(L, 11, WHITE)
        tp.circle(min(442, L[2][0]), L[2][1], 7, fill=(244, 208, 180), outline=B, w=2)
    tp.circle(xp, yb - 114, 18, fill=(244, 208, 180), outline=B, w=3)
    tp.poly([(xp - 17, yb - 119)] + [(xp + 17 * math.cos(math.radians(a)), yb - 120 + 13 * math.sin(math.radians(a))) for a in range(190, 351, 16)] + [(xp + 17, yb - 119)], fill=WHITE, outline=B, w=3)
    for d in (-6, 6):
        tp.circle(xp + d, yb - 112, 2.2, fill=B)
    tp.arc(xp, yb - 108, 6, 15, 165, 3, B)
    tp.line([(xp, yb - 92), (xp, yb - 66)], 3, (230, 180, 60))
    tp.line([(xp - 6, yb - 74), (xp + 6, yb - 74)], 3, (230, 180, 60))


SPEC = P.spec(
    450, "azul", "folk", ['TOCÓ PARA', 'EL PAPA…', '¡CON LOS PIES!'], 'Tony', 'pies', '¡CON LOS PIES!',
    fondos=[(None, 81), ('Angeles', 103), ('bajo', 84)],
    poses=[(None, 'señala'), ('pies', 'susto'), ('Tony', 'explica'), ('Angeles', 'explica'), ('abrazarlo', 'festeja'), ('A vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tony', 'Angeles', 'TONY MELÉNDEZ,', 'DE NICARAGUA'), ('Angeles', 'Cuando', '15 DE SEPTIEMBRE', 'DE 1987'), ('Cuando', 'A vos', 'EL PAPA BAJÓ', 'A ABRAZARLO')],
    preg=('A vos', '¿A vos qué te', 'cuesta más?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
