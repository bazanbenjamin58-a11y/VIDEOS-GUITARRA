"""326 Las ballenas tienen hits."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=326, nombre='Las ballenas tienen hits', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡Las ballenas también tienen temas de moda! Unos científicos las escucharon once años en el Pacífico. Una canción nueva aparecía en Australia, y en un par de años ya la cantaban a miles de kilómetros, en la Polinesia. ¡Y la vieja pasaba de moda! ¿Qué tema tenés pegado vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL TEMA DEL AÑO", AC)
    for j in range(5):
        tp.rect(24, 84 + j * 56, 456, 140 + j * 56, fill=P.lerp3((150, 214, 246), (24, 74, 150), j / 4))
    c = (t * 0.42) % 1
    hit = (255, 120, 60)

    def ballena(x, y, s, col, f):
        b = 5 * math.sin(t * 2 + f)
        y += b
        tp.poly([(x + 78 * s, y - 2 * s), (x + 112 * s, y - 30 * s - 2 * b), (x + 134 * s, y - 36 * s - 2 * b), (x + 122 * s, y - 14 * s - b), (x + 138 * s, y + 6 * s - b), (x + 112 * s, y + 2 * s), (x + 74 * s, y + 20 * s)], fill=col)
        tp.poly([(x + 92 * s * math.cos(q), y + (34 if math.sin(q) < 0 else 30) * s * math.sin(q)) for q in [i * math.pi / 20 for i in range(41)]], fill=col)
        tp.poly([(x - 88 * s, y + 6 * s)] + [(x + (-86 + i * 13) * s, y + (12 + 18 * math.sin(math.pi * i / 11)) * s) for i in range(12)] + [(x + 58 * s, y + 6 * s)], fill=(230, 240, 250))
        for k in range(4):
            tp.line([(x + (-66 + k * 24) * s, y + 12 * s), (x + (-58 + k * 24) * s, y + 26 * s)], 2.4, (150, 176, 204))
        tp.poly([(x - 8 * s, y + 14 * s), (x + 22 * s, y + 44 * s + b), (x + 34 * s, y + 40 * s + b), (x + 20 * s, y + 12 * s)], fill=P.lerp3(col, (0, 0, 0), 0.25))
        tp.circle(x - 58 * s, y - 2 * s, 4.4 * s, fill=(16, 24, 44))
    B = ((108, 156, 0.62), (214, 238, 0.74), (318, 316, 0.62))
    for i, (x, y, s) in enumerate(B):
        k = max(0, min(1, (c - 0.28 * i) * 9))
        if c > 0.93:
            k *= 1 - (c - 0.93) / 0.07
        ballena(x, y, s, P.lerp3((58, 84, 130), hit, k), i * 1.7)
        if k > 0.5:
            P.nota(tp, x - 84 * s, y - 46 * s + 4 * math.sin(t * 6 + i), 0.62, WHITE)
            P.nota(tp, x - 40 * s, y - 56 * s + 4 * math.sin(t * 6 + i + 2), 0.5, WHITE)


SPEC = P.spec(
    326, "azul", "lofi", ['LAS BALLENAS', 'TAMBIÉN TIENEN', 'HITS DE MODA'], 'Unos', 'moda', '¡DE MODA!',
    fondos=[(None, 127), ('Una cancion', 131), ('Y la vieja', 100)],
    poses=[(None, 'señala'), ('moda', 'susto'), ('Unos', 'explica'), ('Una cancion', 'explica'), ('Y la vieja', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Unos', 'Una cancion', 'ONCE AÑOS', 'ESCUCHÁNDOLAS'), ('Una cancion', 'Y la vieja', 'DE AUSTRALIA', 'A LA POLINESIA'), ('Y la vieja', 'Que tema', 'LA CANCIÓN VIEJA', 'PASABA DE MODA')],
    preg=('Que tema', '¿Qué tema', 'tenés pegado?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
