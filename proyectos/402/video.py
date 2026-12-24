"""402 Veintitrés veces le dijeron que no."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=402, nombre='Veintitrés veces le dijeron que no', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡Veintitrés discográficas le dijeron que no a Joan Jett! Nadie quería publicar su disco. ¿Y qué hizo? ¡Fundó su propio sello! Lo llamó Blackheart, corazón negro. Un tiempo después, I Love Rock and Roll estuvo siete semanas en el número uno. ¿A vos alguna vez te dijeron que no?')


def dibujo(tp, w, h, t, ki):
    c = P.tramo(t, TT, "x", 2.3, 4.4)
    n = min(23, int(c / 1.9 * 23) + 1)
    B = (50, 20, 26)
    P.tit(tp, w, "%d VECES NO" % n if c < 2.3 else "¡NÚMERO 1!", AC, m=40)
    if c < 2.3:
        for i in range(n):
            a, b = i % 6, i // 6
            s = min(1, (n - i) * 0.34 + 0.2)
            x, y = 78 + a * 66 + (8 if b % 2 else 0), 116 + b * 66
            q = P.giro(x, y, s, (i * 37) % 13 - 6)
            tp.poly([q(-30, -21), q(30, -21), q(30, 21), q(-30, 21)], fill=(255, 248, 230), outline=B, w=3)
            tp.line([q(-30, -21), q(0, 3), q(30, -21)], 3, (206, 186, 160))
            tp.text(x, y + 3, "NO", "arialblack", 24 * s, (222, 36, 44))
        if n == 23:
            tp.text(434, 314, "✗", "arialblack", 1, B)
    else:
        k = smooth(min(1, (c - 2.3) / 0.35))
        P.rayos(tp, 244, 222, 118 * k, 140 * k, 18, (255, 170, 80), t, 7)
        P.disco(tp, 244, 222, 114 * k, (222, 40, 48), t, 0.6)
        P.corazon(tp, 244, 222, 30 * k, (24, 18, 24))
        for d in (-1, 1):
            P.nota(tp, 244 + d * 168, 200 + 12 * math.sin(t * 5 + d), 1.0 * k, (222, 40, 48))
            tp.text(244 + d * 168, 300 + 8 * math.sin(t * 5 + d), "1", "arialblack", 62 * k, B)


SPEC = P.spec(
    402, "rojo", "rock", ['23 DISCOGRÁFICAS', 'LE DIJERON QUE', '¡NO!'], 'Nadie', 'no', '¡23 VECES!',
    fondos=[(None, 83), ('Fundo', 87), ('tiempo', 91)],
    poses=[(None, 'señala'), ('no', 'susto'), ('Nadie', 'explica'), ('Fundo', 'festeja'), ('tiempo', 'explica'), ('A vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Nadie', 'Fundo', 'NADIE QUERÍA', 'PUBLICAR SU DISCO'), ('Fundo', 'tiempo', 'FUNDÓ SU SELLO:', 'BLACKHEART'), ('tiempo', 'A vos', '7 SEMANAS EN EL', 'NÚMERO 1')],
    preg=('A vos', '¿Y a vos te', 'dijeron que no?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'siete semanas'})
