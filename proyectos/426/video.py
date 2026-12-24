"""426 El órgano que toca el mar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=426, nombre='El órgano que toca el mar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡En esta ciudad, el que toca el órgano es el mar! En Zadar, Croacia, el arquitecto Nikola Bašić escondió treinta y cinco tubos debajo de una escalera. Las olas empujan el aire, y cada una hace sonar un acorde distinto. ¡Nunca se repite! ¿Te quedarías a escucharlo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TOCA EL MAR", AC)
    B = (24, 34, 60)
    tp.rect(28, 80, 452, 362, fill=(255, 196, 150))
    tp.rect(28, 80, 452, 130, fill=(250, 160, 140))
    tp.circle(384, 164, 34, fill=(255, 240, 190))
    ola = 0.5 + 0.5 * math.sin(t * 1.9)
    tp.poly([(262, 362)] + [(262 + i * 9.6, 214 + 4 * math.sin(i * 0.6 + t * 2)) for i in range(21)] + [(452, 362)], fill=(90, 170, 220))
    for j in range(3):
        y = 230 + j * 14
        tp.line([(344 + 14 * math.sin(t + j), y), (420 + 14 * math.sin(t * 1.2 + j), y)], 4, (255, 226, 180))
    esc = [(28, 190), (112, 190), (112, 214), (166, 214), (166, 238), (220, 238), (220, 262), (274, 262), (274, 286), (328, 286), (328, 362), (28, 362)]
    tp.poly(esc, fill=(232, 226, 214), outline=B, w=5)
    tubos = ((112, 330, 60), (166, 340, 100), (220, 346, 150))
    for k, (x, yb, x0) in enumerate(tubos):
        y0 = 226 + k * 24
        tp.line([(x - 26, y0), (x - 26, yb - 8 * k), (334, yb - 8 * k)], 21, B)
        tp.line([(x - 26, y0), (x - 26, yb - 8 * k), (334, yb - 8 * k)], 13, (150, 214, 226))
        tp.rect(x - 36, y0 - 10, x - 16, y0 + 2, fill=B, r=3)
        for j in range(3):
            u = (t * 0.7 + j / 3 + k * 0.17) % 1
            L1, L2 = 334 - (x - 26), yb - 8 * k - y0
            s = u * (L1 + L2)
            px, py = (334 - s, yb - 8 * k) if s < L1 else (x - 26, yb - 8 * k - (s - L1))
            tp.circle(px, py, 4.4, fill=WHITE)
        u = (t * 0.7 + k * 0.33) % 1
        e = min(1, u * 5, (1 - u) * 4) * 0.8
        if e > 0.1:
            P.nota(tp, x - 30 + 12 * math.sin(u * 6 + k), y0 - 22 - 84 * u, e, ((30, 100, 220), (222, 70, 80), (250, 250, 250))[k])
    lv = 300 - 34 * ola
    tp.poly([(334, 362)] + [(334 + i * 5.9, lv + 5 * math.sin(i * 0.7 + t * 3) - (10 * ola if i < 4 else 0)) for i in range(21)] + [(452, 362)], fill=(40, 120, 200))
    tp.line([(334 + i * 5.9, lv + 5 * math.sin(i * 0.7 + t * 3) - (10 * ola if i < 4 else 0)) for i in range(21)], 5, WHITE)
    for j in range(5):
        a = math.radians(200 + j * 28)
        r = 30 * ola
        if ola > 0.5:
            tp.circle(338 + r * math.cos(a) * 0.8, lv - 8 + r * math.sin(a), 4, fill=WHITE)
    x, y = 66, 190
    tp.line([(x - 4, y - 10), (x + 26, y - 8), (x + 30, y + 0)], 13, B)
    tp.rect(x - 19, y - 58, x + 15, y - 4, fill=(236, 90, 70), outline=B, w=4, r=9)
    tp.circle(x - 1, y - 76, 18, fill=(240, 194, 156), outline=B, w=4)
    tp.poly([(x - 20 + 0, y - 74), (x - 18, y - 92), (x + 2, y - 98), (x + 16, y - 88), (x + 4, y - 86), (x - 10, y - 80)], fill=(60, 40, 32))
    tp.line([(x + 1, y - 78), (x + 9, y - 78)], 3, B)


SPEC = P.spec(
    426, "azul", "bossa", ['ESTE ÓRGANO', 'LO TOCA', '¡EL MAR!'], 'Zadar', 'mar', '¡EL MAR!',
    fondos=[(None, 163), ('olas', 105), ('Nunca', 92)],
    poses=[(None, 'señala'), ('mar', 'susto'), ('Zadar', 'explica'), ('olas', 'explica'), ('Nunca', 'festeja'), ('Te quedarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Zadar', 'olas', '35 TUBOS BAJO', 'UNA ESCALERA'), ('olas', 'Nunca', 'LAS OLAS EMPUJAN', 'EL AIRE'), ('Nunca', 'Te quedarias', 'NUNCA SUENA DOS', 'VECES IGUAL')],
    preg=('Te quedarias', '¿Te quedarías', 'a escucharlo?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
