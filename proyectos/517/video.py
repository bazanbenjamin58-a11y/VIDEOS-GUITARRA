"""517 Tocó en dos continentes el mismo día."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=517, nombre='Tocó en dos continentes el mismo día', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 68),
           texto='¡Tocó en dos continentes el mismo día! Fue el trece de julio de mil novecientos ochenta y cinco, en Live Aid. Phil Collins cantó en Londres, se subió a un helicóptero y después al Concorde. Cruzó el Atlántico y llegó a Filadelfia: ¡tocó sus temas, y la batería con Led Zeppelin! ¿Qué concierto soñás ver?')


def dibujo(tp, w, h, t, ki):
    B = (8, 18, 34)
    if TT:
        u = max(0, min(1, (t - TT["con"]) / max(0.8, TT["fil"] - TT["con"])))
        h = max(0, min(1, (t - TT["hel"] + 0.1) / 0.4)) * (1 - max(0, min(1, (t - TT["con"] + 0.1) / 0.3)))
        lle = t >= TT["fil"]
    else:
        c = t % 6.0
        u = max(0, min(1, (c - 1.8) / 2.2))
        h = 1 if 0.8 < c < 1.7 else 0
        lle = c > 4.0
    u = smooth(u)
    P.tit(tp, w, "¡Y LLEGÓ!" if lle else "LONDRES → FILADELFIA" if u > 0.01 else "PRIMERO, LONDRES", AC, m=44 if lle else 34 if u > 0.01 else 40)
    tp.rect(34, 82, 446, 360, fill=(20, 62, 104))
    for i in range(12):
        x = 170 + (i * 61 + t * 8) % 150
        y = 150 + (i * 43) % 190
        tp.line([(x, y), (x + 9, y - 4), (x + 18, y)], 2, (54, 112, 160))
    tie = (58, 142, 110)
    tp.poly(P.suave([(40, 90), (128, 90), (148, 118), (116, 146), (132, 168), (112, 196), (98, 236), (108, 272), (86, 300), (62, 288), (44, 256), (40, 180)]), fill=tie, outline=(18, 40, 60), w=4)
    tp.poly(P.suave([(330, 124), (348, 112), (360, 130), (352, 150), (362, 168), (340, 176), (330, 156)]), fill=tie, outline=(18, 40, 60), w=4)
    tp.poly(P.suave([(382, 150), (418, 128), (440, 140), (440, 262), (412, 268), (392, 292), (360, 284), (352, 248), (374, 226), (366, 194)]), fill=tie, outline=(18, 40, 60), w=4)
    lon, fil = (348, 158), (108, 190)
    n = 30
    pts = [(lon[0] + (fil[0] - lon[0]) * q / n, lon[1] + (fil[1] - lon[1]) * q / n - 62 * math.sin(math.pi * q / n)) for q in range(n + 1)]
    for q in range(0, n, 2):
        tp.line([pts[q], pts[q + 1]], 4, AC if q / n < u else (110, 160, 190))
    for (x, y), s, on in ((lon, "LONDRES", True), (fil, "FILADELFIA", lle)):
        r = 9 + (3 * math.sin(t * 6) if on else 0)
        tp.circle(x, y, r, fill=(255, 90, 90) if on else (200, 210, 220), outline=B, w=3)
    tp.text(352, 200, "LONDRES", "arialblack", 17, WHITE)
    tp.text(104, 216, "FILADELFIA", "arialblack", 16, WHITE)
    if h > 0.05:
        x, y = 348, 128 - 10 * h + 2 * math.sin(t * 14)
        tp.line([(x + 14, y), (x + 40, y - 6)], 8, B)
        tp.line([(x + 14, y), (x + 39, y - 6)], 4, (240, 200, 80))
        tp.ellipse(x - 20, y - 13, x + 20, y + 13, fill=(240, 200, 80), outline=B, w=3)
        tp.ellipse(x - 17, y - 8, x - 2, y + 6, fill=(200, 236, 250), outline=B, w=2)
        L = 34 * abs(math.cos(t * 26)) + 6
        tp.line([(x - L, y - 19), (x + L, y - 19)], 4, WHITE)
        tp.line([(x, y - 19), (x, y - 12)], 4, B)
    if 0.01 < u < 0.995:
        q = u * n
        i = min(n - 1, int(q))
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * (q - i)
        y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (q - i)
        an = math.degrees(math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0]))
        f = P.giro(x, y, 0.78, an)
        tp.poly([f(8, 0), f(-46, -34), f(-50, -30), f(-40, 0), f(-50, 30), f(-46, 34)], fill=(230, 236, 244), outline=B, w=3)
        tp.poly([f(62, 0), f(40, -6), f(-48, -7), f(-60, 0), f(-48, 7), f(40, 6)], fill=WHITE, outline=B, w=3)
    # la batería
    x, y = 262, 296
    g = 1 if lle else 0
    s = math.sin(t * 13)
    for d, r0 in ((-1, 0), (1, 1.6)):
        tp.line([(x + d * 74, 344), (x + d * 66, y - 40)], 4, (190, 200, 214))
        a = (5 * math.sin(t * 13 + r0)) if g else 0
        tp.line([(x + d * 66 - 26, y - 40 - a), (x + d * 66 + 26, y - 40 + a)], 8, B)
        tp.line([(x + d * 66 - 24, y - 40 - a), (x + d * 66 + 24, y - 40 + a)], 5, (250, 206, 80))
    P.monigote(tp, x, 336, 0.78, (230, 230, 236), pelo=(120, 84, 50), brazos=((96 + 34 * s) if g else 24, (96 - 34 * s) if g else 24), boca=0.7 * abs(s) * g)
    for d in (-1, 1):
        tp.rect(x + d * 28 - 17, y - 20, x + d * 28 + 17, y + 4, fill=(230, 60, 70), outline=B, w=3, r=5)
    tp.circle(x, y + 26, 31 + (2 * abs(s) if g else 0), fill=(230, 60, 70), outline=B, w=4)
    tp.circle(x, y + 26, 23, fill=(250, 246, 236), outline=B, w=3)
    tp.text(x, y + 26, "1985", "arialblack", 15, B)
    if g:
        P.rayos(tp, x, y - 40, 78, 92, 14, AC, t, 5)


SPEC = P.spec(
    517, "cian", "rock", ['DOS CONTINENTES', 'EL MISMO DÍA:', '¿CÓMO HIZO?'], 'Collins', 'dos', '¡EL MISMO DÍA!',
    fondos=[(None, 103), ('helicoptero', 109), ('Filadelfia', 147)],
    poses=[(None, 'señala'), ('dos', 'susto'), ('Collins', 'explica'), ('Concorde', 'explica'), ('Filadelfia', 'festeja'), ('soñas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Collins', 'Concorde', 'PHIL COLLINS,', 'LONDRES, 1985'), ('Concorde', 'Filadelfia', 'CRUZÓ EL ATLÁNTICO', 'EN EL CONCORDE'), ('Filadelfia', 'concierto', 'TOCÓ CON', 'LED ZEPPELIN')],
    preg=('concierto', '¿Qué concierto', 'soñás ver?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'hel': 'helicoptero', 'con': 'Concorde', 'fil': 'Filadelfia'})
