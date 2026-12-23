"""215 La guitarra del fabricante de helicópteros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=215, nombre='La guitarra del fabricante de helicópteros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 64),
           texto='Esta guitarra la inventó… ¡un fabricante de helicópteros! Charles Kaman sabía controlar las vibraciones de una hélice, y además tocaba la guitarra. Entonces hizo una con la espalda redonda, de fibra, sin esquinas. ¡Nació la Ovation! ¿Alguna vez viste una de atrás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ESPALDA REDONDA", AC)
    y = 150 + 6 * math.sin(t * 2.4)
    tp.line([(150, y - 2), (288, y - 16)], 13, TINTA)
    tp.line([(150, y - 2), (288, y - 16)], 7, AC)
    tp.poly([(276, y - 16), (300, y - 48), (306, y - 12)], fill=AC, outline=TINTA, w=4)
    tp.ellipse(64, y - 36, 184, y + 40, fill=AC, outline=TINTA, w=5)
    tp.poly([(72, y + 8), (76, y - 14), (98, y - 28), (124, y - 30), (124, y + 8)], fill=(170, 225, 250), outline=TINTA, w=4)
    tp.line([(84, y + 62), (176, y + 62)], 7, TINTA)
    for x in (108, 152):
        tp.line([(x, y + 38), (x, y + 60)], 5, TINTA)
    tp.line([(130, y - 36), (130, y - 56)], 7, TINTA)
    c = abs(math.cos(t * 17))
    tp.line([(130 - 112 * c, y - 57), (130 + 112 * c, y - 57)], 7, TINTA)
    c = abs(math.sin(t * 23))
    tp.line([(300, y - 30 - 24 * c), (300, y - 30 + 24 * c)], 5, TINTA)
    a = 3 * math.sin(t * 30)
    tp.line([(40, 284), (262, 284)], 18, TINTA)
    tp.line([(42, 284), (262, 284)], 10, (120, 74, 40))
    tp.poly([(20, 272), (48, 276), (48, 294), (16, 300)], fill=(80, 46, 26), outline=TINTA, w=4)
    pts = [(250 + 196 * i / 20, 276 + 82 * math.sin(math.pi * i / 20) ** 0.62) for i in range(21)]
    tp.poly(pts, fill=(38, 34, 40), outline=TINTA, w=5)
    tp.line([(250, 276), (446, 276)], 11, (232, 180, 100))
    tp.line([(60, 270 + a * 0.4), (150, 268 + a), (404, 266)], 3, (120, 120, 130))
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1
        tp.arc(348, 268, 26 + 62 * u, 212, 328, 5 * (1 - u) + 1, COLOR)


SPEC = P.spec(
    215, "naranja", "rock", ['LA INVENTÓ UN', 'FABRICANTE DE', 'HELICÓPTEROS'], 'Charles', 'helicopteros', '¡HELICÓPTEROS!',
    fondos=[(None, 109), ('Entonces', 80), ('Nacio', 103)],
    poses=[(None, 'señala'), ('helicopteros', 'susto'), ('Charles', 'explica'), ('Entonces', 'explica'), ('Nacio', 'festeja'), ('Alguna', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Charles', 'Entonces', 'SABÍA CONTROLAR', 'VIBRACIONES'), ('Entonces', 'Nacio', 'ESPALDA REDONDA', 'SIN ESQUINAS'), ('Nacio', 'Alguna', 'OVATION', 'DESDE 1966')],
    preg=('Alguna', '¿Viste una', 'de atrás?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
