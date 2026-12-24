"""378 Por qué dice PIMA."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=378, nombre='Por qué dice PIMA', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 70),
           texto='¿Por qué las partituras de guitarra dicen pima? Pulgar, índice, medio, anular: ¡P, I, M, A! El pulgar se ocupa de las tres cuerdas graves. Los otros tres, cada uno con la suya: tercera, segunda y primera. Repetí pima, pima, pima, ¡y ya tenés tu primer arpegio! ¿Te obedece el anular?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "P · I · M · A", AC, m=44)
    n = int(t * 3) % 4 if not TT or t >= TT["r"] or TT["a"] + 0.55 <= t < TT["g"] else 0 if t < TT["i"] or TT["g"] <= t < TT["o"] else 1 + int((t - TT["o"]) * 1.1) % 3 if t >= TT["o"] else 1 + (t >= TT["m"]) + (t >= TT["a"])
    f = (t * 3) % 1
    piel, som = (240, 196, 160), (206, 150, 116)
    for s in range(6):
        y = 104 + (5 - s) * 21
        toca = (3, 2, 1, 0)[n]
        on = (s == 4 and n == 0) or (s == 2 and n == 1) or (s == 1 and n == 2) or (s == 0 and n == 3)
        a = 5 * (1 - f) if on else 0
        tp.line([(306 + k * 9.4, 104 + s * 21 + a * math.sin(math.pi * k / 15) * math.sin(t * 50 + k)) for k in range(16)], 2 + s * 0.8, AC if on else (170, 176, 184))
    for i, (k, x, y, ang, L) in enumerate(((1, 194, 224, 8, 104), (2, 152, 216, 0, 120), (3, 111, 226, -9, 104), (0, 236, 268, 48, 86))):
        on = k == n
        b = 9 * math.sin(math.pi * f) if on else 0
        g = P.giro(x, y, 1, ang)
        tp.line([g(0, 8), g(0, -L + b)], 44, TINTA)
        tp.line([g(0, 10), g(0, -L + b)], 35, piel if not on else (255, 214, 150))
        px, py = g(0, -L + b + 2)
        tp.circle(px, py, 17, fill=((60, 130, 220), (236, 90, 70), (250, 170, 50), (150, 90, 200))[k] if on else som)
        tp.text(px, py, "PIMA"[k], "arialblack", 22, WHITE)
    tp.poly(P.suave([(92, 350), (84, 286), (90, 226), (140, 208), (206, 212), (244, 240), (250, 300), (236, 350)]), fill=piel, outline=TINTA, w=5)
    for i, l in enumerate("PIMA"):
        on = i == n
        tp.rect(300 + i * 38, 262, 334 + i * 38, 306, fill=((60, 130, 220), (236, 90, 70), (250, 170, 50), (150, 90, 200))[i] if on else (226, 230, 232), outline=TINTA, w=3, r=6)
        tp.text(317 + i * 38, 284, l, "arialblack", 26 if on else 21, WHITE if on else TINTA)
    tp.text(376, 334, ("PULGAR", "ÍNDICE", "MEDIO", "ANULAR")[n], "arialblack", 24, TINTA)


SPEC = P.spec(
    378, "turquesa", "vals", ['¿POR QUÉ LAS', 'PARTITURAS', 'DICEN PIMA?'], 'Pulgar', 'pima', '¿PIMA?',
    fondos=[(None, 107), ('El pulgar', 80), ('Repeti', 156)],
    poses=[(None, 'señala'), ('pima', 'susto'), ('Pulgar', 'explica'), ('El pulgar', 'explica'), ('Repeti', 'festeja'), ('Te obedece', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pulgar', 'El pulgar', 'PULGAR, ÍNDICE,', 'MEDIO, ANULAR'), ('El pulgar', 'Repeti', 'CADA DEDO CON', 'SU CUERDA'), ('Repeti', 'Te obedece', 'PIMA, PIMA, PIMA:', 'TU PRIMER ARPEGIO')],
    preg=('Te obedece', '¿Te obedece', 'el anular?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'i': 'indice', 'm': 'medio', 'a': 'anular', 'g': 'El pulgar', 'o': 'Los otros', 'r': 'Repeti'})
