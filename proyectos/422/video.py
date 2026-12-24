"""422 El Walkman era para dos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=422, nombre='El Walkman era para dos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡El primer Walkman tenía dos entradas para auriculares! A Akio Morita, de Sony, le parecía de mala educación escuchar música solo. Por eso agregó un botón naranja: al apretarlo, bajaba la música y podían charlar. ¡Pero la gente prefirió escuchar sola! ¿Con quién compartías auriculares?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DOS ENTRADAS", AC, m=40)
    B, az = (18, 40, 48), (52, 92, 170)
    ch = t % 4 > 2.3
    for d, col, pel in ((-1, (236, 120, 90), (60, 40, 32)), (1, (120, 90, 190), (196, 130, 60))):
        x = 245 + d * 146
        m = 0 if ch else 3 * math.sin(t * 8)
        y = 356 - 116 * 1.2
        P.monigote(tp, x + m, 356, 1.2, col, pelo=pel, brazos=(18, 18), boca=(0.9 * abs(math.sin(t * 9 + d)) if ch and (int(t * 1.5) % 2 == (d > 0)) else 0))
        tp.arc(x + m, y - 2, 30, 190, 350, 7, B)
        for s in (-1, 1):
            tp.circle(x + m + s * 26, y + 4, 10, fill=(255, 140, 50), outline=B, w=3)
        tp.line([(x + m - d * 26, y + 14), (245 + d * 96, 262), (245 + d * 66, 176), (245 + d * 24, 92), (245 + d * 24, 108)], 4, B)
        if ch:
            tp.rect(x - 34, 94, x + 34, 140, fill=WHITE, outline=B, w=4, r=14)
            tp.poly([(x - 8, 138), (x + 10, 138), (x + 2, 160)], fill=WHITE)
            for k in range(3):
                tp.circle(x - 17 + k * 17, 117 - 4 * abs(math.sin(t * 7 + k)), 5, fill=B)
        else:
            P.nota(tp, x - 12 + 4 * math.sin(t * 5 + d), 140 - 6 * abs(math.sin(t * 4)), 0.8, AC)
    tp.rect(175, 104, 315, 352, fill=az, outline=B, w=5, r=12)
    tp.rect(175, 104, 315, 146, fill=(206, 214, 224), outline=B, w=5, r=12)
    for d in (-1, 1):
        tp.rect(245 + d * 24 - 8, 92, 245 + d * 24 + 8, 110, fill=(255, 206, 80), outline=B, w=3, r=3)
    k = 4 if ch else 0
    tp.rect(186, 116 + k, 210, 134 + k, fill=(255, 130, 30), outline=B, w=3, r=4)
    if ch:
        P.rayos(tp, 198, 128, 20, 32, 8, (255, 130, 30), t, 5)
    for j in range(3):
        tp.rect(228 + j * 27, 118, 248 + j * 27, 132, fill=(120, 130, 146), outline=B, w=3, r=3)
    tp.rect(188, 162, 302, 316, fill=(226, 234, 240), outline=B, w=4, r=8)
    tp.rect(198, 186, 292, 292, fill=(250, 244, 226), outline=B, w=3, r=5)
    tp.rect(204, 192, 286, 210, fill=(236, 110, 90))
    for x in (222, 268):
        tp.circle(x, 246, 15, fill=(40, 46, 60))
        for j in range(3):
            q = (0.6 if ch else 1) * t * 4 + j * 2.094
            tp.line([(x, 246), (x + 12 * math.cos(q), 246 + 12 * math.sin(q))], 4, WHITE)
    tp.rect(216, 272, 274, 288, fill=(170, 180, 190), outline=B, w=2)
    tp.text(245, 334, "1979", "arialblack", 22, WHITE)


SPEC = P.spec(
    422, "turquesa", "pop", ['EL WALKMAN ERA', 'PARA ESCUCHAR', '¡DE A DOS!'], 'Morita', 'dos', '¡PARA DOS!',
    fondos=[(None, 141), ('boton', 97), ('gente', 134)],
    poses=[(None, 'señala'), ('dos', 'susto'), ('Morita', 'explica'), ('boton', 'festeja'), ('gente', 'explica'), ('Con quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Morita', 'boton', 'ESCUCHAR SOLO ERA', 'MALA EDUCACIÓN'), ('boton', 'gente', 'BOTÓN NARANJA:', 'PARA CHARLAR'), ('gente', 'Con quien', 'LA GENTE PREFIRIÓ', 'ESCUCHAR SOLA')],
    preg=('Con quien', '¿Con quién los', 'compartías?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
