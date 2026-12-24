"""626 El lado B que sobrevivió."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=626, nombre='El lado B que sobrevivió', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 84),
           texto='¡Este himno era el relleno del disco! En mil novecientos setenta y ocho, la discográfica de Gloria Gaynor apostó a otra canción, y mandó I Will Survive al lado B. La grabaron en media hora. Pero un DJ de Nueva York dio vuelta el disco, la gente explotó, y llegó al número uno. Se llamaba Sobreviviré… ¡y sobrevivió! ¿Qué lado B amás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "s"), 2.3)
    P.tit(tp, w, ("LADO B: EL OLVIDADO", "¡DALE VUELTA!", "I WILL SURVIVE")[k], AC, m=44)
    s = math.sin(t * 2.6)
    B = (24, 14, 44)

    def vinilo(x, y, r, col, tx, ap=1.0):
        a = max(0.06, abs(ap))
        tp.ellipse(x - r * a, y - r, x + r * a, y + r, fill=(34, 30, 44), outline=(170, 160, 200), w=4)
        for q in (0.86, 0.72, 0.58):
            tp.ellipse(x - r * a * q, y - r * q, x + r * a * q, y + r * q, outline=(74, 68, 92), w=2)
        tp.ellipse(x - r * a * 0.42, y - r * 0.42, x + r * a * 0.42, y + r * 0.42, fill=col, outline=B, w=3)
        if a > 0.5:
            tp.text(x, y - r * 0.02, tx, "arialblack", r * 0.52, WHITE)
    if k == 0:
        vinilo(146, 196, 90, (120, 120, 140), "A")
        vinilo(344, 196, 90, (230, 70, 150), "B")
        tp.text(146, 312, "SUBSTITUTE", "arialblack", 20, (190, 190, 214))
        tp.text(146, 338, "LA ELEGIDA", "arialblack", 16, (150, 150, 180))
        tp.text(344, 312, "I WILL SURVIVE", "arialblack", 20, WHITE)
        tp.text(344, 338, "GRABADA EN 35 MINUTOS", "arialblack", 13.5, (255, 180, 220))
    elif k == 1:
        ap = math.cos(t * 3.2)
        vinilo(240, 190, 96, (230, 70, 150) if ap < 0 else (120, 120, 140), "B" if ap < 0 else "A", ap)
        for d in (-1, 1):
            q = P.suave([(240 + d * 116, 130), (240 + d * 146, 190), (240 + d * 116, 250)])[:-6]
            tp.line(q, 8, (255, 214, 90))
            x, y = (240 + d * 112, 254) if d > 0 else (240 - 112, 126)
            tp.poly([(x - 13, y - 5 * d), (x + 13, y - 5 * d), (x - 4 * d, y + 18 * d)], fill=(255, 214, 90))
        for i in range(8):
            P.monigote(tp, 64 + i * 50, 362 - 9 * abs(math.sin(t * 6 + i)), 0.6, ((255, 120, 120), (110, 200, 255), (255, 214, 90), (150, 230, 140))[i % 4], pelo=((60, 40, 40), (200, 150, 80))[i % 2], brazos=(150, 150), boca=0.9, borde=B)
    else:
        x, y = 240, 120
        tp.line([(x, 84), (x, y - 32)], 4, (170, 160, 200))
        tp.circle(x, y, 34, fill=(200, 210, 240), outline=WHITE, w=4)
        for i in range(-2, 3):
            h = math.sqrt(max(0, 34 ** 2 - (i * 12) ** 2))
            tp.line([(x - h, y + i * 12), (x + h, y + i * 12)], 2, (120, 120, 170))
            u = ((i + 2) / 5 + t * 0.15) % 1
            tp.line([(x + 34 * math.cos(math.pi * u), y - 10), (x + 34 * math.cos(math.pi * u), y + 10)], 2, (120, 120, 170))
        for i in range(12):
            a = i * 0.524 + t * 0.5
            r0, r1 = 62, 220
            c = ((255, 120, 200), (120, 210, 255), (255, 224, 120))[i % 3]
            for r in range(70, 200, 34):
                xx, yy = x + (r + 10 * s) * math.cos(a), y + (r + 10 * s) * math.sin(a) * 0.9
                if 40 < xx < 440 and 86 < yy < 350:
                    tp.ellipse(xx - 7, yy - 4, xx + 7, yy + 4, fill=c)
        P.figura(tp, 240, 356, 0.86, (250, 210, 90), pelo=(40, 28, 32), piel=(150, 98, 70), brazos=(116 + 10 * s, 116 - 10 * s), codos=(24, 24), boca=0.9 if s > -0.4 else 0.5, falda="larga", largo=True, borde=B)
        for d in (-1, 1):
            tp.text(240 + d * 134, 336, "Nº 1", "arialblack", 36, WHITE)


SPEC = P.spec(
    626, "violeta", "pop", ['ESTE HIMNO', 'ERA EL', 'RELLENO'], 'En mil', 'relleno', '¿¡RELLENO!?',
    fondos=[(None, 86), ('Pero un DJ', 99), ('Se llamaba', 103)],
    poses=[(None, 'señala'), ('relleno', 'susto'), ('En mil', 'explica'), ('lado B', 'explica'), ('Pero un DJ', 'festeja'), ('Se llamaba', 'festeja'), ('Que lado', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'Pero un DJ', 'I WILL SURVIVE', 'ERA EL LADO B'), ('Pero un DJ', 'Se llamaba', 'UN DJ DIO VUELTA', 'EL DISCO'), ('Se llamaba', 'Que lado', 'N.º 1 EN 1979', '¡Y SOBREVIVIÓ!')],
    preg=('Que lado', '¿Qué lado B', 'amás?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Pero un DJ', 's': 'Se llamaba'})
