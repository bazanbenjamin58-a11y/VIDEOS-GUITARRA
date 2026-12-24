"""351 La banda de las veinticuatro arpas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=351, nombre='La banda de las veinticuatro arpas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡En el Apocalipsis hay una banda con veinticuatro arpas! Juan ve a veinticuatro ancianos alrededor de un trono. Cada uno tiene un arpa, y una copa de oro llena de incienso. ¿Y qué es ese incienso? La Biblia lo dice: ¡son las oraciones de la gente! ¿Sabías que tu oración llega con música?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "APOCALIPSIS 5:8", AC, m=42)
    cx, cy = 240, 222
    oro = (255, 210, 110)
    for i in range(12):
        q = i * math.pi / 6 + t * 0.25
        tp.line([(cx + 26 * math.cos(q), cy + 22 * math.sin(q)), (cx + 72 * math.cos(q), cy + 56 * math.sin(q))], 5, P.lerp3((90, 60, 130), oro, 0.5 + 0.5 * math.sin(t * 3 + i)))
    tp.circle(cx, cy, 27, fill=(255, 244, 206))
    tp.circle(cx, cy, 18, fill=WHITE)
    act = int(t * 8) % 24
    for i in range(24):
        q = i * math.pi / 12 - math.pi / 2
        fuera = i % 2
        x, y = cx + (184 if fuera else 128) * math.cos(q), cy + (116 if fuera else 82) * math.sin(q)
        on = i == act or i == (act + 12) % 24
        c = (255, 246, 214) if on else oro
        s = 1.12 if on else 0.92
        tp.line([(x - 9 * s, y - 17 * s), (x - 9 * s, y + 15 * s), (x + 12 * s, y + 15 * s), (x - 9 * s, y - 17 * s)], 5, c)
        for k in range(2):
            tp.line([(x - 3 * s + k * 6 * s, y - (4 - k * 9) * s), (x - 3 * s + k * 6 * s, y + 14 * s)], 2, AC if on else (200, 160, 200))
    for j in range(4):
        u = (t * 0.4 + j / 4) % 1
        tp.circle(cx + 10 * math.sin(u * 9 + j), cy - 30 - 62 * u, 3 + 5 * u, fill=P.lerp3((230, 210, 250), CARD, u))


SPEC = P.spec(
    351, "violeta", "epica", ['UNA BANDA CON', 'VEINTICUATRO', 'ARPAS'], 'Juan', 'arpas', '¡24 ARPAS!',
    fondos=[(None, 153), ('Cada uno', 129), ('La Biblia', 94)],
    poses=[(None, 'señala'), ('arpas', 'susto'), ('Juan', 'explica'), ('Cada uno', 'explica'), ('son las', 'festeja'), ('Sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Juan', 'Cada uno', '24 ANCIANOS', 'Y UN TRONO'), ('Cada uno', 'La Biblia', 'UN ARPA Y UNA', 'COPA DE ORO'), ('La Biblia', 'Sabias', 'EL INCIENSO SON', 'LAS ORACIONES')],
    preg=('Sabias', '¿Sabías que', 'llega con música?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
