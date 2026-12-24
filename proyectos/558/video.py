"""558 El himno de las mujeres que escribió un hombre."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=558, nombre='El himno de las mujeres que escribió un hombre', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡El himno de las mujeres lo escribió un hombre! Otis Redding grabó Respect en mil novecientos sesenta y cinco: un marido que pedía respeto al volver a casa. Dos años después, Aretha Franklin la dio vuelta: le sumó el deletreo, el coro de sus hermanas, y la hizo suya para siempre. ¿Con cuál te quedás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (30, 22, 20)
    P.tit(tp, w, "VERSIÓN DE ARETHA" if k else "VERSIÓN DE OTIS", AC, m=38)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(226, 150, 86))
        for i in range(9):
            for j in range(5):
                tp.circle(56 + i * 46 + (23 if j % 2 else 0) if 56 + i * 46 + (23 if j % 2 else 0) < 436 else 56, 100 + j * 48, 7, fill=(236, 170, 106))
        tp.rect(34, 318, 446, 360, fill=(130, 78, 50))
        tp.rect(52, 142, 146, 320, fill=(104, 60, 40), outline=B, w=5)
        a = 0.5 + 0.5 * math.sin(t * 1.4)
        tp.rect(60, 150, 138, 318, fill=(150, 200, 226))
        tp.poly([(60, 150), (60 + 62 - 20 * a, 140 + 22), (60 + 62 - 20 * a, 330), (60, 318)], fill=(180, 100, 60), outline=B, w=4)
        tp.circle(110 - 18 * a, 244, 6, fill=(250, 210, 90), outline=B, w=2)
        s = math.sin(t * 5)
        P.figura(tp, 232, 350, 1.12, (60, 74, 120), pelo=(30, 24, 26), piel=(112, 72, 50), brazos=(24, 52 + 8 * s), codos=(-30, 74), boca=0.3 + 0.6 * abs(s), falda=None, largo=False, pant=(48, 56, 90), borde=B)
        tp.rect(170, 278, 214, 318, fill=(120, 74, 44), outline=B, w=4, r=6)
        tp.arc(192, 279, 11, 180, 360, 4, B)
        tp.poly([(224, 196), (240, 196), (236, 236), (232, 244), (228, 236)], fill=(214, 70, 60), outline=B, w=2)
        tp.rect(300, 104, 436, 204, fill=WHITE, outline=B, w=4, r=16)
        tp.poly([(304, 160), (276, 178), (312, 186)], fill=WHITE)
        for i, l in enumerate(("LLEGO DE", "TRABAJAR:", "¡RESPETO!")):
            tp.text(368, 128 + i * 27, l, "arialblack", 18, (206, 60, 44) if i == 2 else B)
    else:
        tp.rect(34, 82, 446, 360, fill=(86, 30, 74))
        P.rayos(tp, 240, 230, 96, 122, 22, (150, 60, 110), t * 0.4, 12)
        q = (t - TT["d"]) / 0.16 if TT else (t * 5) % 12
        for i, l in enumerate("RESPECT"):
            x = 70 + i * 56.6
            on = i <= q
            tp.circle(x, 122 - (6 * abs(math.sin(t * 5 + i * 0.6)) if on else 0), 26, fill=(255, 214, 90) if on else (66, 24, 58), outline=B, w=4)
            tp.text(x, 122 - (6 * abs(math.sin(t * 5 + i * 0.6)) if on else 0), l, "arialblack", 31, (190, 40, 60) if on else (120, 60, 104))
        tp.rect(34, 330, 446, 360, fill=(56, 22, 52), outline=B, w=3)
        s = math.sin(t * 5)
        h = smooth(min(1, max(0, (t - TT["h"]) / 0.5))) if TT else 1
        for d in (-1, 1):
            if h > 0:
                x = 240 + d * (128 + 90 * (1 - h))
                if 70 < x < 410:
                    P.figura(tp, x, 346, 0.84, (250, 150, 90), pelo=(36, 26, 28), piel=(124, 80, 56), brazos=(40 + 30 * s, 100 + 20 * s) if d < 0 else (100 + 20 * s, 40 + 30 * s), boca=0.3 + 0.6 * abs(math.sin(t * 5 + 1)), falda="larga", largo=False, borde=B)
        P.figura(tp, 240, 352, 1.02, (250, 236, 214), pelo=(36, 26, 28), piel=(124, 80, 56), brazos=(110 + 14 * s, 44), codos=(20, 96), boca=0.4 + 0.6 * abs(math.sin(t * 6)), falda="larga", largo=False, borde=B)
        tp.line([(276, 230), (258, 206)], 7, (190, 196, 206))
        tp.circle(255, 202, 8, fill=(60, 60, 70), outline=B, w=2)


SPEC = P.spec(
    558, "oro", "pop", ['ESTE HIMNO DE', 'LAS MUJERES LO', 'HIZO UN HOMBRE'], 'Otis', 'hombre', '¿¡UN HOMBRE!?',
    fondos=[(None, 86), ('Otis', 120), ('Aretha', 91)],
    poses=[(None, 'señala'), ('hombre', 'susto'), ('Otis', 'explica'), ('marido', 'explica'), ('Aretha', 'festeja'), ('te quedas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Otis', 'Dos años', 'OTIS REDDING,', 'AÑO 1965'), ('Dos años', 'hermanas', 'ARETHA FRANKLIN,', 'AÑO 1967'), ('hermanas', 'Con cual', 'CON EL CORO DE', 'SUS HERMANAS')],
    preg=('Con cual', '¿Con cuál', 'te quedás?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Aretha', 'd': 'deletreo', 'h': 'hermanas'})
