"""534 Una persona que canta dos notas a la vez."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=534, nombre='Una persona que canta dos notas a la vez', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 68),
           texto='¡Una sola persona, y dos notas a la vez! No es un truco de grabación: es el canto de Tuvá, una región de Siberia. Sostienen un sonido grave, y con la lengua y los labios hacen resaltar otro muy agudo, como un silbido que flota arriba. Hasta lo estudiaron con resonancia magnética. ¿Te animás a probarlo?')


def dibujo(tp, w, h, t, ki):
    a1 = P.paso(t, TT, "gr", dur=0.4)
    a2 = P.paso(t, TT, "si", dur=0.4) if TT else (1 if (t % 4) > 2 else 0)
    B = (24, 46, 52)
    P.tit(tp, w, "¡Y LAS DOS JUNTAS!" if a2 > 0.5 else "UNA NOTA GRAVE…", AC, m=36)
    tp.rect(42, 84, 446, 352, fill=(196, 230, 240))
    tp.poly([(42, 262), (92, 176), (136, 226), (196, 136), (262, 236), (326, 166), (392, 240), (446, 190), (446, 300), (42, 300)], fill=(150, 184, 200))
    for a, b in ((196, 136), (326, 166), (92, 176)):
        tp.poly([(a, b), (a - 17, b + 26), (a - 6, b + 20), (a + 4, b + 30), (a + 18, b + 26)], fill=WHITE)
    tp.poly([(42, 300)] + [(42 + i * 10.1, 282 - 10 * math.sin(i * 0.32)) for i in range(41)] + [(446, 300), (446, 352), (42, 352)], fill=(150, 184, 110))
    # yurta
    tp.poly([(356, 300), (362, 262), (400, 240), (434, 262), (440, 300)], fill=(250, 244, 230), outline=B, w=4)
    tp.rect(388, 268, 410, 300, fill=(200, 90, 60), outline=B, w=3)
    tp.line([(362, 264), (434, 264)], 4, (200, 90, 60))
    # cantor de perfil
    x, y = 132, 250
    q = 1.6 * math.sin(t * 3)
    tp.poly(P.suave([(x - 74, 350), (x - 62, 300), (x - 22, 282), (x + 26, 284), (x + 60, 304), (x + 70, 350)]), fill=(60, 90, 170), outline=B, w=5)
    tp.line([(x + 8, 286), (x - 6, 318), (x + 10, 350)], 8, (240, 190, 80))
    tp.poly(P.suave([(x - 40, y + 30), (x - 50, y - 16 + q), (x - 36, y - 60 + q), (x + 6, y - 74 + q), (x + 38, y - 54 + q), (x + 44, y - 26 + q), (x + 60, y - 6 + q), (x + 48, y + 4 + q), (x + 50, y + 14 + q), (x + 46, y + 30 + q), (x + 24, y + 42), (x + 12, y + 54), (x - 30, y + 54)]), fill=(222, 170, 122), outline=B, w=5)
    m_ = 5 + 2 * math.sin(t * 6)
    tp.ellipse(x + 34, y + 12 - m_ + q, x + 56, y + 12 + m_ + q, fill=(120, 40, 44), outline=B, w=3)
    tp.line([(x + 14, y - 24 + q), (x + 32, y - 22 + q)], 5, B)
    tp.line([(x + 10, y - 36 + q), (x + 34, y - 37 + q)], 6, (40, 30, 30))
    tp.arc(x - 14, y - 6 + q, 11, 60, 300, 5, B)
    tp.poly(P.suave([(x - 56, y - 30 + q), (x - 50, y - 74 + q), (x, y - 104 + q), (x + 46, y - 72 + q), (x + 48, y - 42 + q), (x, y - 50 + q)]), fill=(180, 50, 50), outline=B, w=5)
    tp.poly(P.suave([(x - 60, y - 24 + q), (x - 56, y - 46 + q), (x, y - 60 + q), (x + 52, y - 44 + q), (x + 54, y - 28 + q), (x, y - 38 + q)]), fill=(120, 80, 54), outline=B, w=4)
    tp.circle(x - 2, y - 106 + q, 9, fill=(240, 190, 80), outline=B, w=3)
    # onda grave
    bx = x + 62
    L = 238
    if a1 > 0.05 or not TT:
        A = 26 * (a1 if TT else 1)
        pts = [(bx + i * 5, 262 + q + A * min(1, i / 6) * math.sin(i * 0.36 - t * 7)) for i in range(int(L / 5 * (a1 if TT else 1)) + 2)]
        tp.line(pts, 15, B)
        tp.line(pts, 9, (230, 120, 50))
    if a2 > 0.05:
        n = int(L / 3 * a2) + 2
        pts = [(bx + i * 3, 180 + q - 26 * math.sin(i / 80 * math.pi) + 12 * min(1, i / 10) * math.sin(i * 0.85 - t * 16)) for i in range(n)]
        pts = [(a, b) for a, b in pts if a < 440]
        tp.line(pts, 9, B)
        tp.line(pts, 4.6, (250, 210, 60))
        tp.rect(286, 96, 440, 132, fill=(250, 210, 60), outline=B, w=4, r=10)
        tp.text(363, 114, "AGUDA", "arialblack", 23, B)
    if a1 > 0.5 or not TT:
        tp.rect(236, 312, 372, 346, fill=(230, 120, 50), outline=B, w=4, r=10)
        tp.text(304, 329, "GRAVE", "arialblack", 23, WHITE)


SPEC = P.spec(
    534, "turquesa", "folk", ['UNA PERSONA,', 'DOS NOTAS', 'A LA VEZ'], 'Tuva', 'dos', '¡DOS NOTAS!',
    fondos=[(None, 79), ('grave', 101), ('resonancia', 111)],
    poses=[(None, 'señala'), ('dos', 'susto'), ('Tuva', 'explica'), ('grave', 'explica'), ('silbido', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tuva', 'Sostienen', 'EL CANTO DE TUVÁ,', 'EN SIBERIA'), ('Sostienen', 'Hasta', 'UN GRAVE LARGO', 'Y UN SILBIDO'), ('Hasta', 'animas', 'LO VIERON CON', 'RESONANCIA')],
    preg=('animas', '¿Te animás', 'a probarlo?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'gr': 'grave', 'si': 'silbido'})
