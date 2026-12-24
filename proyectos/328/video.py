"""328 Dos cerebros en la misma onda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=328, nombre='Dos cerebros en la misma onda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 58),
           texto='¡Cuando dos guitarristas tocan juntos, sus cerebros se sincronizan! Lo midieron en Alemania, con cascos de electrodos, mientras tocaban a dúo la misma melodía. Las ondas cerebrales se alineaban, sobre todo al arrancar y en las partes más difíciles. ¡Eso es estar en la misma onda! ¿Con quién tocás vos?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡EN LA MISMA ONDA!" if u > 0.9 else "CADA UNO POR SU LADO", AC, m=36)
    for s, x, piel, pelo in ((-1, 112, (236, 188, 150), (60, 38, 28)), (1, 368, (176, 124, 90), (30, 22, 20))):
        y = 160 + 3 * math.sin(t * 6)
        tp.circle(x, y, 54, fill=piel, outline=(12, 18, 14), w=5)
        tp.poly([(x + 55 * math.cos(q), y + 55 * math.sin(q)) for q in [math.pi * 1.02 + i * math.pi * 0.96 / 14 for i in range(15)]] + [(x + 40, y - 14), (x - 40, y - 14)], fill=(60, 74, 66), outline=(12, 18, 14), w=4)
        for i in range(6):
            q = math.pi * (1.12 + i * 0.152)
            on = math.sin(t * 10 + i * 1.3 + (0 if u > 0.9 else x)) > 0.2
            tp.circle(x + 49 * math.cos(q), y + 49 * math.sin(q), 8, fill=AC if on else (110, 130, 116), outline=(12, 18, 14), w=3)
        for d in (-1, 1):
            tp.circle(x + d * 18, y + 8, 5, fill=(12, 18, 14))
        tp.line([(x - 13, y + 26), (x, y + 31), (x + 13, y + 26)], 5, (12, 18, 14))
        guitar(tp, x + s * -52, 178, 0.17, s * -24, "acustica" if s < 0 else "electrica")
    F = 0.052
    for k, c, f0 in ((0, (255, 170, 70), 0), (1, (90, 210, 255), 2.6)):
        y = 262 + 46 * k * (1 - u * 0.62)
        pts = [(50 + i * 5, y + 24 * math.sin(i * 5 * F * (1 + (0.5 * k + 0.12) * (1 - u)) - t * 7 + f0 * (1 - u))) for i in range(77)]
        tp.line(pts, 8, c)


SPEC = P.spec(
    328, "lima", "lofi", ['DOS GUITARRAS', 'JUNTAS: DOS', 'CEREBROS IGUALES'], 'Lo midieron', 'cerebros', '¡EN SERIO!',
    fondos=[(None, 111), ('Las ondas', 113), ('Eso es', 93)],
    poses=[(None, 'señala'), ('cerebros', 'susto'), ('Lo midieron', 'explica'), ('Las ondas', 'explica'), ('Eso es', 'festeja'), ('Con quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lo midieron', 'Las ondas', 'CASCOS CON', 'ELECTRODOS'), ('Las ondas', 'Eso es', 'LAS ONDAS', 'SE ALINEAN'), ('Eso es', 'Con quien', 'EN LA MISMA ONDA,', 'DE VERDAD')],
    preg=('Con quien', '¿Con quién', 'tocás vos?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'alineaban'})
