"""523 El sonido que hizo temblar un campamento."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=523, nombre='El sonido que hizo temblar un campamento', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 68),
           texto='¡Este sonido hizo temblar a un pueblo entero! Al pie del monte Sinaí hubo truenos, relámpagos, humo, y el toque de una bocina fortísima. Y en vez de ir apagándose, ¡iba aumentando cada vez más! Moisés hablaba, y Dios le respondía. Está en Éxodo diecinueve. ¿Qué sonido te pone la piel de gallina?')


def dibujo(tp, w, h, t, ki):
    B = (30, 18, 12)
    if TT:
        k = 0.18 * max(0, min(1, (t - TT["b"]) / 0.6)) + 0.82 * max(0, min(1, (t - TT["x"] + 0.2) / 2.6))
    else:
        k = (t % 4.5) / 4.5
    P.tit(tp, w, "¡MÁS FUERTE!" if k > 0.45 else "EL MONTE SINAÍ", AC, m=44)
    tp.rect(34, 82, 446, 360, fill=(46, 34, 62))
    tre = 3.2 * k
    ox, oy = tre * math.sin(t * 41), tre * math.sin(t * 53)
    # el sonido, en anillos
    for i in range(6):
        u = (t * (0.5 + 0.5 * k) + i / 6) % 1
        r = 40 + 200 * u
        g = (3 + 9 * k) * (1 - u)
        if g > 1.4:
            pts = [(236 + r * math.cos(a), 150 + r * 0.72 * math.sin(a)) for a in [math.pi * (0.02 + 0.96 * q / 26) + math.pi for q in range(27)]]
            for d in (-1, 1):
                q = [(a, b) for a, b in pts if b > 86 and 38 < a < 442 and (a - 236) * d >= 0]
                if len(q) > 1:
                    tp.line(q, g, P.lerp3((120, 84, 70), (255, 206, 90), min(1, 0.25 + k) * (1 - u * 0.6)))
    # montaña
    mo = [(60, 330), (104, 262), (142, 238), (176, 178), (206, 150), (262, 146), (292, 184), (330, 222), (366, 268), (424, 330)]
    tp.poly([(a + ox, b + oy) for a, b in mo], fill=(116, 76, 62), outline=B, w=5)
    tp.poly([(206 + ox, 150 + oy), (262 + ox, 146 + oy), (254 + ox, 206 + oy), (272 + ox, 262 + oy), (232 + ox, 226 + oy), (214 + ox, 270 + oy), (212 + ox, 196 + oy)], fill=(150, 98, 74))
    for i in range(5):
        a = 13 + 9 * abs(math.sin(t * 7 + i * 1.7)) + 12 * k
        x = 206 + i * 14 + ox
        tp.poly([(x - 9, 152 + oy), (x + 3 * math.sin(t * 9 + i), 152 - a + oy), (x + 9, 152 + oy)], fill=((255, 170, 60), (255, 214, 90))[i % 2])
    # humo
    for i in range(9):
        u = (t * 0.22 + i / 9) % 1
        x = 234 + (i % 3 - 1) * 26 + 90 * u * math.sin(i * 2.1 + 0.6)
        y = 142 - 34 * u
        r = 15 + 23 * u
        tp.circle(max(34 + r, min(446 - r, x)), max(84 + r, y), r, fill=P.lerp3((132, 118, 132), (74, 60, 88), u))
    # relámpagos
    z = (t * 1.7) % 1
    if z < 0.2:
        d = -1 if int(t * 1.7) % 2 else 1
        x = 240 + d * 142
        tp.poly([(x, 92), (x - 20, 150), (x - 4, 150), (x - 22, 208), (x + 22, 138), (x + 4, 138), (x + 18, 92)], fill=(255, 244, 170), outline=B, w=3)
    # campamento
    tp.rect(34, 322, 446, 360, fill=(170, 122, 78))
    for i, x in enumerate((74, 142, 338, 406)):
        q = tre * 1.4 * math.sin(t * 47 + i)
        tp.poly([(x - 31, 344), (x + q, 298 + (4 if i % 2 else 0)), (x + 31, 344)], fill=((206, 176, 130), (188, 150, 108))[i % 2], outline=B, w=4)
        tp.poly([(x - 8, 344), (x + q * 0.6, 318), (x + 8, 344)], fill=(70, 46, 34))
    for i in range(5):
        x = 188 + i * 26 + tre * 1.5 * math.sin(t * 44 + i * 2)
        y = 346 - (4 * k * abs(math.sin(t * 13 + i)))
        tp.rect(x - 8, y - 20, x + 8, y, fill=((90, 130, 180), (200, 90, 70), (230, 200, 150))[i % 3], outline=B, w=2, r=4)
        tp.circle(x, y - 27, 7, fill=(214, 160, 118), outline=B, w=2)
    # volumen
    for i in range(8):
        on = i < 1 + 7.2 * k
        tp.rect(418 - 0, 306 - i * 24, 438, 322 - i * 24, fill=((110, 210, 120) if i < 4 else (250, 200, 70) if i < 6 else (240, 80, 60)) if on else (72, 56, 84), outline=B, w=2)


SPEC = P.spec(
    523, "oro", "epica", ['EL SONIDO QUE', 'HIZO TEMBLAR', 'A UN PUEBLO'], 'Sinai', 'temblar', '¡TEMBLÓ!',
    fondos=[(None, 94), ('humo', 124), ('Moises', 155)],
    poses=[(None, 'señala'), ('temblar', 'susto'), ('Sinai', 'explica'), ('bocina', 'explica'), ('aumentando', 'festeja'), ('gallina', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Sinai', 'en vez', 'EL MONTE SINAÍ,', 'HUMO Y TRUENOS'), ('en vez', 'Moises', 'EL TOQUE CRECÍA', 'CADA VEZ MÁS'), ('Moises', 'gallina', 'ÉXODO 19,', 'VERSÍCULOS 16 A 19')],
    preg=('gallina', '¿Qué sonido te', 'pone la piel así?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'bocina', 'x': 'aumentando'})
