"""438 Las canciones que se bordaban."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=438, nombre='Las canciones que se bordaban', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡La autora de Gracias a la vida también expuso en el Louvre! Violeta Parra, chilena, llevó a París sus arpilleras: telas bordadas con historias. Ella decía que eran canciones que se pintan. ¡Y fue la primera latinoamericana con una muestra propia ahí! ¿Cantás y también dibujás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BORDAR UNA CANCIÓN", AC, m=36)
    B = (46, 30, 30)
    tp.rect(44, 82, 450, 362, fill=(246, 236, 224))
    tp.rect(44, 330, 450, 362, fill=(190, 140, 96))
    tp.rect(66, 92, 410, 316, fill=(222, 170, 70), outline=B, w=5, r=4)
    tp.rect(82, 108, 394, 300, fill=(206, 178, 140))
    for i in range(16):
        tp.line([(84 + i * 20, 110), (84 + i * 20, 298)], 1.4, (190, 160, 122))
    for i in range(10):
        tp.line([(84, 114 + i * 20), (392, 114 + i * 20)], 1.4, (190, 160, 122))
    c = t % 6
    k = min(1, 0.25 + 0.75 * t / TT["x"]) if TT else min(1, c / 4.2)
    def hilo(pts, a, b, col, g=6):
        q = min(1, max(0, (k - a) / (b - a)))
        n = max(2, int(len(pts) * q))
        if q <= 0:
            return None
        for i in range(0, n - 1):
            if i % 3 != 2:
                tp.line([pts[i], pts[i + 1]], g, col)
        return pts[n - 1] if q < 1 else None
    def R(pts, n=6):
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            m = max(2, int(math.hypot(x1 - x0, y1 - y0) / n))
            out += [(x0 + (x1 - x0) * i / m, y0 + (y1 - y0) * i / m) for i in range(m)]
        return out + [pts[-1]]
    def C(cx, cy, r, a0=0, a1=360):
        return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 8)]
    ag = None
    for pts, a, b, col, g in (
        (R(C(344, 150, 24)), 0.0, 0.10, (240, 170, 40), 8),
        (R([(344 + 34, 150), (344 + 46, 150)]) + R([(344 + 24, 174), (344 + 33, 183)]) + R([(344, 184), (344, 196)]) + R([(344 - 24, 174), (344 - 33, 183)]) + R([(344 - 34, 150), (344 - 46, 150)]), 0.10, 0.18, (240, 170, 40), 6),
        (R(C(172, 160, 24)), 0.18, 0.28, (90, 40, 60), 8),
        (R([(150, 188), (128, 282), (216, 282), (194, 188), (150, 188)]), 0.28, 0.46, (190, 40, 110), 8),
        (R(P.suave([(150, 200), (128, 226), (166, 246)])[:14]) + R([(166, 246), (196, 240)]), 0.46, 0.54, (90, 40, 60), 7),
        (R(C(212, 246, 21)) + R(C(236, 236, 15)), 0.54, 0.68, (170, 90, 30), 8),
        (R([(248, 230), (312, 202)]), 0.68, 0.76, (110, 60, 30), 9),
        (R([(296, 292), (296, 256)]) + R(C(296, 244, 11)) + R([(340, 292), (340, 252)]) + R(C(340, 240, 11)) + R([(376, 292), (376, 262)]) + R(C(376, 250, 11)), 0.76, 1.0, (40, 130, 130), 7)):
        p = hilo(pts, a, b, col, g)
        if p:
            ag = (p, col)
    if k > 0.3:
        for d in (-7, 7):
            tp.circle(172 + d, 158, 3, fill=B)
    if ag:
        (x, y), col = ag
        tp.line([(x, y), (x + 22, y - 12), (x + 46, y - 38)], 2.6, col)
        tp.line([(x - 2, y + 2), (x + 38, y - 34)], 5, (120, 130, 146))
        tp.line([(x - 2, y + 2), (x + 38, y - 34)], 2.4, WHITE)
    else:
        P.notas(tp, t, 236, 330, 200, 120, 3, (190, 40, 110), 0.7)
    tp.rect(150, 322, 330, 352, fill=(255, 252, 244), outline=B, w=4, r=5)
    tp.text(240, 337, "PARÍS, 1964", "arialblack", 20, B)


SPEC = P.spec(
    438, "turquesa", "folk", ['ESTA CANTORA', 'LLEGÓ AL LOUVRE', '¡BORDANDO!'], 'Violeta', 'Louvre', '¡EN EL LOUVRE!',
    fondos=[(None, 142), ('canciones', 79), ('primera', 107)],
    poses=[(None, 'señala'), ('Louvre', 'susto'), ('Violeta', 'explica'), ('canciones', 'explica'), ('primera', 'festeja'), ('Cantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Violeta', 'canciones', 'VIOLETA PARRA Y', 'SUS ARPILLERAS'), ('canciones', 'primera', '«CANCIONES QUE', 'SE PINTAN»'), ('primera', 'Cantas', 'PARÍS, 1964:', 'LA PRIMERA')],
    preg=('Cantas', '¿Cantás y', 'también dibujás?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'primera'})
