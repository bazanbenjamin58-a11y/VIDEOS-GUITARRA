"""334 El cuatro que tiene diez cuerdas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=334, nombre='El cuatro que tiene diez cuerdas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Se llama cuatro, y tiene diez cuerdas! Es el cuatro puertorriqueño. El más antiguo tenía cuatro cuerdas, pero le fueron sumando, hasta llegar a cinco pares, y el nombre quedó. Lo escuchaste mil veces: es el que suena en Despacito. ¿Cuántas cuerdas tiene tu guitarra?')


def dibujo(tp, w, h, t, ki):
    n = [4, 4, 6, 8, 10, 10, 10][int(t * 1.6) % 7]
    P.tit(tp, w, "CUATRO CON %d" % n, AC, m=40)
    cx, cy = 224, 216
    cuerpo = P.suave([(cx + 26 + a, cy + b) for a, b in ((-120, 0), (-108, -56), (-66, -80), (-26, -58), (4, -44), (30, -60), (64, -70), (96, -44), (106, 0), (96, 44), (64, 70), (30, 60), (4, 44), (-26, 58), (-66, 80), (-108, 56))])
    tp.poly(cuerpo, fill=(196, 116, 52), outline=TINTA, w=6)
    tp.poly([(250 + (x - 250) * 0.86, cy + (y - cy) * 0.84) for x, y in cuerpo], fill=(226, 156, 84))
    tp.circle(270, cy, 27, fill=(60, 34, 20), outline=(255, 226, 160), w=5)
    tp.rect(296, cy - 25, 452, cy + 25, fill=(74, 46, 30), outline=TINTA, w=4)
    for i in range(6):
        tp.line([(318 + i * 23, cy - 23), (318 + i * 23, cy + 23)], 3, (206, 206, 214))
    tp.rect(166, cy - 34, 180, cy + 34, fill=(60, 34, 20), outline=TINTA, w=3, r=3)
    pares = 5 if n > 4 else 4
    for p in range(pares):
        y0 = cy + (p - (pares - 1) / 2) * 11
        doble = n > 4 and p < n - 5 if n < 10 else True
        for d in ((-2, 2) if doble and n > 4 else (0,)):
            a = 3 * math.sin(t * 40 + p * 2) * (1 if (int(t * 5) % pares) == p else 0.2)
            tp.line([(174 + k * 27.8, y0 + d + a * math.sin(math.pi * k / 10)) for k in range(11)], 2.4, WHITE)
    k = 1 + 0.14 * max(0, 1 - ((t * 1.6) % 1) * 4)
    tp.circle(92, 318, 34 * k, fill=(255, 92, 60), outline=TINTA, w=5)
    tp.text(92, 318, str(n), "arialblack", 38 * k, WHITE)
    tp.text(286, 324, "CUERDAS", "arialblack", 34, TINTA)


SPEC = P.spec(
    334, "turquesa", "reggae", ['SE LLAMA CUATRO', 'Y TIENE DIEZ', 'CUERDAS'], 'Es el cuatro', 'diez', '¡DIEZ!',
    fondos=[(None, 138), ('pero le', 80), ('Lo escuchaste', 92)],
    poses=[(None, 'señala'), ('diez', 'susto'), ('Es el cuatro', 'explica'), ('pero le', 'explica'), ('Lo escuchaste', 'festeja'), ('Cuantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es el cuatro', 'pero le', 'EL MÁS ANTIGUO', 'TENÍA CUATRO'), ('pero le', 'Lo escuchaste', 'HOY: CINCO PARES', '= DIEZ'), ('Lo escuchaste', 'Cuantas', 'SUENA EN', 'DESPACITO')],
    preg=('Cuantas', '¿Cuántas cuerdas', 'tiene la tuya?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
