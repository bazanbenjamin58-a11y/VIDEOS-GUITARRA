"""392 La radio nació cantando en Nochebuena."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=392, nombre='La radio nació cantando en Nochebuena', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡En Nochebuena de mil novecientos seis, la radio habría tocado música por primera vez! Reginald Fessenden contó que los barcos esperaban puntos y rayas… ¡y de golpe escucharon un violín! Tocó Oh santa noche, y leyó la Biblia: gloria a Dios en las alturas. ¿Vos qué escuchás esta noche?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NOCHEBUENA DE 1906", AC, m=38)
    B, cielo = (18, 22, 44), (22, 32, 78)
    tp.rect(28, 78, 452, 362, fill=cielo)
    for i in range(15):
        tp.circle(46 + (i * 151) % 388, 92 + (i * 67) % 94, 2 + 1.5 * abs(math.sin(t * 2 + i)), fill=(255, 244, 206))
    ax, ay = 392, 112
    for j in range(4):
        u = (t * 0.42 + j / 4) % 1
        r = 20 + 230 * u
        tp.arc(ax, ay, r, 134, 180 + min(16, math.degrees(math.asin(min(1, 26 / r)))), 5, P.lerp3((255, 214, 96), cielo, u))
    tp.poly([(28, 362)] + [(28 + i * 21.2, 316 + 5 * math.sin(i * 0.9 + t * 2.4)) for i in range(21)] + [(452, 362)], fill=(34, 92, 160))
    tp.poly([(300, 362), (326, 316), (376, 300), (452, 296), (452, 362)], fill=(70, 84, 74))
    tp.line([(364, 306), (ax, ay), (420, 304)], 6, (228, 234, 246))
    for k in range(1, 6):
        y = ay + k * 32
        a = (y - ay) * 0.15
        tp.line([(ax - a, y), (ax + a, y)], 4, (228, 234, 246))
    tp.circle(ax, ay, 9, fill=(255, 90, 70) if t % 0.7 < 0.35 else (255, 214, 96))
    b = 4 * math.sin(t * 2.4)
    tp.rect(108, 236 + b, 130, 268 + b, fill=(66, 72, 98), outline=B, w=4)
    tp.rect(80, 262 + b, 156, 296 + b, fill=(242, 238, 226), outline=B, w=4)
    for i in range(3):
        tp.circle(96 + i * 22, 279 + b, 7, fill=(255, 206, 80), outline=B, w=2)
    tp.poly([(48, 294 + b), (204, 294 + b), (184, 338 + b), (68, 338 + b)], fill=(200, 62, 54), outline=B, w=5)
    tp.poly([(28, 362)] + [(28 + i * 13, 340 + 4 * math.sin(i * 0.8 + t * 3)) for i in range(20)] + [(275, 362)], fill=(24, 72, 134))
    tp.poly([(106, 196), (136, 196), (120, 226)], fill=WHITE)
    tp.rect(44, 126, 216, 200, fill=WHITE, r=16)
    if P.paso(t, TT, "x") > 0.5:
        for j in range(3):
            P.nota(tp, 78 + j * 50, 180 + 7 * math.sin(t * 6 + j * 2), 0.74, (214, 60, 50))
    else:
        x = 60
        for j, c in enumerate("..-.-."):
            L = 9 if c == "." else 28
            tp.rect(x, 158, x + L, 170, fill=(30, 60, 150) if (t * 6) % 7 > j else (204, 212, 230), r=5)
            x += L + 11


SPEC = P.spec(
    392, "azul", "epica", ['LA PRIMERA', 'MÚSICA EN RADIO,', '¡EN NOCHEBUENA!'], 'Reginald', 'seis', '¡EN 1906!',
    fondos=[(None, 105), ('golpe', 136), ('leyo', 101)],
    poses=[(None, 'señala'), ('seis', 'susto'), ('Reginald', 'explica'), ('golpe', 'festeja'), ('leyo', 'explica'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Reginald', 'golpe', 'LOS BARCOS ESPERABAN', 'PUNTOS Y RAYAS'), ('golpe', 'leyo', '¡UN VIOLÍN!', 'OH SANTA NOCHE'), ('leyo', 'Vos', 'Y LEYÓ LA BIBLIA:', 'LUCAS 2:14')],
    preg=('Vos', '¿Qué escuchás', 'esta noche?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'de golpe'})
