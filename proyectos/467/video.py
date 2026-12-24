"""467 Los músicos que Jesús mandó afuera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=467, nombre='Los músicos que Jesús mandó afuera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Jesús mandó afuera a los músicos de una casa! En Mateo nueve, una nena había muerto, y los flautistas tocaban para llorarla: era la costumbre. Jesús dijo que salieran, que ella dormía. Se rieron de él… ¡pero la tomó de la mano, y se levantó! ¿Lo sabías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡SE LEVANTÓ!" if TT and t > TT["b"] + 0.2 else "SHHH… ESTÁ DORMIDA", AC, m=30)
    B = (30, 34, 44)
    c = (t % 5) / 5
    tp.rect(44, 82, 450, 362, fill=(222, 190, 146))
    for r in range(5):
        for i in range(6):
            x = 44 + i * 74 - (37 if r % 2 else 0)
            tp.rect(max(44, x), 82 + r * 46, min(450, x + 74), 128 + r * 46, outline=(200, 166, 122), w=2)
    tp.rect(44, 310, 450, 362, fill=(176, 130, 86))
    tp.poly([(286, 310), (286, 150)] + [(286 + 71 * (1 - math.cos(math.pi * k / 10)), 150 - 46 * math.sin(math.pi * k / 10)) for k in range(11)] + [(428, 310)], fill=(255, 236, 180), outline=B, w=5)
    P.rayos(tp, 357, 206, 40, 62, 12, (255, 250, 226), t * 0.5, 9)
    tp.rect(304, 280, 412, 298, fill=(150, 100, 60), outline=B, w=4, r=4)
    for d in (314, 402):
        tp.line([(d, 298), (d, 310)], 6, B)
    le = smooth(min(1, max(0, (t - TT["b"]) / 0.7 if TT else (c - 0.55) / 0.2)))
    an = -90 + 74 * le
    z = P.giro(396 - 40 * le * 0.2, 276, 1, 0)
    q = P.giro(388, 276, 1, -(90 - 82 * le))
    tp.poly([q(-15, 4), q(15, 4), q(13, -34), q(-13, -34)], fill=(240, 130, 150), outline=B, w=3)
    tp.poly(P.suave([q(-18, -36), q(-19, -62), q(0, -72), q(19, -62), q(18, -36), q(0, -34)]), fill=(70, 44, 32), outline=B, w=3)
    tp.circle(*q(0, -50), 15, fill=(236, 196, 160), outline=B, w=3)
    for d in (-5, 5):
        if le < 0.6:
            tp.line([q(d - 3, -50), q(d + 3, -50)], 2.6, B)
        else:
            tp.circle(*q(d, -51), 2.2, fill=B)
    tp.arc(*q(0, -46), 5, 20, 160, 2.6, B)
    tp.poly(P.suave([(306, 280), (312, 268), (344, 264), (384, 266 - 4 * le), (400, 280)], 4), fill=(110, 170, 190), outline=B, w=3)
    if le < 0.1:
        for j in range(2):
            u = (t * 0.5 + j / 2) % 1
            tp.text(330 + 14 * u, 246 - 40 * u, "z", "arialblack", 12 + 9 * u, P.lerp3((90, 110, 150), (255, 236, 180), u))
    elif le > 0.9:
        P.rayos(tp, *q(0, -50), 24, 34, 10, (255, 200, 60), t, 4)
    s = min(1, max(0, (t - TT["a"]) / 1.8)) if TT else min(1, c / 0.55)
    for k in range(3):
        x = 246 - k * 58 - 34 * s
        pa = math.sin(t * 7 + k) * (1 if 0 < s < 1 else 0.1)
        y = 352 - 2 * abs(pa)
        for d in (-1, 1):
            tp.line([(x, y - 30), (x + d * 9 * pa, y)], 9, B)
        ro = ((90, 110, 160), (150, 90, 70), (100, 130, 90))[k]
        tp.poly(P.suave([(x - 16, y - 84), (x + 16, y - 84), (x + 22, y - 12), (x - 22, y - 12)], 4), fill=ro, outline=B, w=4)
        tp.circle(x - 3, y - 102, 19, fill=(214, 166, 126), outline=B, w=4)
        tp.poly(P.suave([(x - 21, y - 104), (x - 17, y - 122), (x + 10, y - 124), (x + 18, y - 104), (x + 13, y - 82), (x + 5, y - 104), (x - 4, y - 112)]), fill=((230, 220, 200), (120, 60, 50), (70, 80, 110))[k], outline=B, w=3)
        tp.circle(x - 11, y - 102, 2.8, fill=B)
        tp.line([(x - 13, y - 90), (x - 48, y - 74)], 8, B)
        tp.line([(x - 13, y - 90), (x - 47, y - 74)], 4, (240, 200, 130))
        tp.line([(x - 2, y - 74), (x - 28, y - 72), (x - 34, y - 80)], 7, ro)
        if s < 1:
            tp.text(x - 38, y - 118 - 6 * abs(math.sin(t * 6 + k)), "?", "arialblack", 21, AC)


SPEC = P.spec(
    467, "turquesa", "folk", ['JESÚS MANDÓ', 'AFUERA A LOS', 'MÚSICOS'], 'Mateo', 'musicos', '¡AFUERA!',
    fondos=[(None, 162), ('flautistas', 137), ('levanto', 159)],
    poses=[(None, 'señala'), ('musicos', 'susto'), ('Mateo', 'explica'), ('flautistas', 'explica'), ('levanto', 'festeja'), ('Lo sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Mateo', 'dijo', 'FLAUTAS PARA LLORAR:', 'ERA LA COSTUMBRE'), ('dijo', 'tomo', '«LA NENA NO ESTÁ', 'MUERTA: DUERME»'), ('tomo', 'Lo sabias', '¡Y SE LEVANTÓ!', 'MATEO 9:23-25')],
    preg=('Lo sabias', '¿Conocías', 'este detalle?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'salieran', 'b': 'levanto'})
