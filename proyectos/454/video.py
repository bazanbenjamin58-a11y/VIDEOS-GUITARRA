"""454 Las mujeres que hacían las Gibson."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=454, nombre='Las mujeres que hacían las Gibson', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡Estas guitarras famosas las hicieron mujeres, y casi nadie lo supo! En la Segunda Guerra Mundial, los hombres de Gibson fueron al frente. Más de doscientas mujeres tomaron su lugar, en Kalamazoo. La historia se conoció recién en dos mil trece, ¡gracias a un libro! ¿Te gustaría tener una?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TALLER EN MARCHA", AC, m=39)
    B = (54, 32, 22)
    tp.rect(28, 80, 452, 362, fill=(246, 222, 184))
    for i in range(3):
        x = 48 + i * 138
        tp.rect(x, 90, x + 108, 156, fill=(190, 226, 240), outline=B, w=5)
        tp.line([(x + 54, 90), (x + 54, 156)], 4, B)
        tp.line([(x, 123), (x + 108, 123)], 4, B)
    tp.rect(28, 306, 452, 324, fill=(120, 124, 140), outline=B, w=4)
    s = (t * 46) % 150
    for i in range(12):
        x = 28 + (i * 38 + t * 46) % 456 - 14
        if 40 < x < 440:
            tp.circle(x, 336, 9, fill=(170, 176, 190), outline=B, w=3)
            tp.line([(x, 336), (x + 7 * math.cos(t * 5), 336 + 7 * math.sin(t * 5))], 3, B)
    tp.rect(28, 346, 452, 362, fill=(176, 130, 90))
    for k, (x, ro, pa, pl) in enumerate(((94, (60, 110, 190), (220, 50, 60), (90, 50, 30)), (240, (90, 150, 100), (250, 190, 60), (40, 28, 26)), (386, (200, 90, 70), (70, 130, 210), (190, 130, 60)))):
        y = 182 + 2 * math.sin(t * 5 + k)
        tp.rect(x - 30, y + 24, x + 30, 306, fill=ro, outline=B, w=4, r=12)
        tp.rect(x - 18, y + 46, x + 18, 306, fill=(250, 244, 230), outline=B, w=3)
        tp.poly(P.suave([(x - 24, y + 12), (x - 28, y - 14), (x, y - 28), (x + 28, y - 14), (x + 24, y + 12)]), fill=pl, outline=B, w=3)
        tp.circle(x, y, 22, fill=((246, 212, 184), (130, 86, 60), (240, 200, 168))[k], outline=B, w=3)
        tp.poly(P.suave([(x - 24, y - 4), (x - 14, y - 26), (x + 14, y - 26), (x + 24, y - 4), (x, y - 13)]), fill=pa, outline=B, w=3)
        for d in (-1, 1):
            tp.poly([(x, y - 26), (x + d * 13, y - 36), (x + d * 11, y - 22)], fill=pa, outline=B, w=2)
        for d in (-7, 7):
            tp.circle(x + d, y + 3, 2.6, fill=B)
        tp.arc(x, y + 8, 6, 15, 165, 3, (190, 50, 60))
        m = 9 * math.sin(t * 12 + k * 2)
        for d in (-1, 1):
            L = [(x + d * 25, y + 36), (x + d * 36, y + 62), (x + d * 15 + (m if d > 0 else 0), y + 84)]
            tp.line(L, 13, B)
            tp.line(L, 8, ((246, 212, 184), (130, 86, 60), (240, 200, 168))[k])
    for i in range(-1, 4):
        x = i * 150 + s - 30
        if not 66 < x < 414:
            continue
        et = 0 if x < 170 else 1 if x < 316 else 2
        y = 284
        z = lambda a, b: (x + a, y + b)
        col = ((230, 190, 130), (222, 160, 90), (196, 100, 40))[et]
        cuerpo = P.suave([z(-44, 0), z(-34, -19), z(-14, -16), z(2, -15), z(16, 0), z(2, 15), z(-14, 16), z(-34, 19)])
        if et:
            tp.line([z(10, 0), z(62 if x + 62 < 446 else 446 - x, 0)], 9, B)
            tp.line([z(10, 0), z(60 if x + 60 < 446 else 444 - x, 0)], 5, (120, 72, 40))
        tp.poly(cuerpo, fill=col, outline=B, w=4)
        tp.circle(*z(-8, 0), 6, fill=B)
        if et == 2:
            tp.line([z(-30, 0), z(56 if x + 56 < 446 else 444 - x, 0)], 2, WHITE)
            P.rayos(tp, x - 26, y - 14, 5, 13, 6, WHITE, t * 3, 3)


SPEC = P.spec(
    454, "naranja", "lofi", ['GUITARRAS QUE', 'HICIERON MUJERES', 'EN PLENA GUERRA'], 'Segunda', 'mujeres', '¡MUJERES!',
    fondos=[(None, 158), ('doscientas', 80), ('libro', 88)],
    poses=[(None, 'señala'), ('mujeres', 'susto'), ('Segunda', 'explica'), ('doscientas', 'festeja'), ('libro', 'explica'), ('Te gustaria', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Segunda', 'doscientas', 'LOS HOMBRES SE', 'FUERON AL FRENTE'), ('doscientas', 'historia se', 'MÁS DE 200 MUJERES,', 'EN KALAMAZOO'), ('historia se', 'Te gustaria', 'SE SUPO EN 2013,', 'POR UN LIBRO')],
    preg=('Te gustaria', '¿Te gustaría', 'tener una?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
