"""493 El corazón de Chopin viajó escondido."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=493, nombre='El corazón de Chopin viajó escondido', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡El corazón de Chopin viajó escondido en un frasco! El músico murió en París, pero quería volver a Polonia. Su hermana Ludwika cumplió: guardó el corazón en alcohol, y cruzó la frontera con el frasco escondido. Hoy está adentro de una columna, en una iglesia de Varsovia. ¿Dónde quedaría el tuyo?')


def dibujo(tp, w, h, t, ki):
    B = (50, 34, 40)
    q = P.fase(t, TT, ("viaje", "igle"), 2.2)
    P.tit(tp, w, ("PARÍS", "EL VIAJE", "VARSOVIA")[q], AC, m=44)
    u = min(1, max(0, (t - TT["viaje"]) / (TT["igle"] - TT["viaje"]))) if TT else (t % 6.6) / 6.6
    if q == 2:
        u = 1
    tp.poly(P.suave([(62, 304), (110, 266), (200, 286), (290, 252), (380, 272), (430, 266), (430, 344), (250, 354), (70, 346)]), fill=(214, 226, 206), outline=(170, 190, 160), w=3)
    tp.rect(56, 238, 122, 300, fill=(236, 220, 190), outline=B, w=4)
    tp.rect(50, 228, 128, 242, fill=(246, 234, 210), outline=B, w=4)
    tp.poly([(76, 300), (76, 268), (89, 256), (102, 268), (102, 300)], fill=(120, 100, 96))
    tp.rect(382, 214, 442, 290, fill=(236, 206, 170), outline=B, w=4)
    for sx in (384, 428):
        tp.rect(sx, 176, sx + 14, 220, fill=(236, 206, 170), outline=B, w=3)
        tp.poly([(sx - 4, 178), (sx + 7, 152), (sx + 18, 178)], fill=(110, 160, 130), outline=B, w=3)
    tp.poly([(402, 290), (402, 258), (412, 248), (422, 258), (422, 290)], fill=(120, 80, 60))
    pts = [(124 + 250 * k / 20, 276 - 26 * math.sin(math.pi * k / 20) + 5 * math.sin(k)) for k in range(21)]
    for k in range(0, 20, 2):
        tp.line([pts[k], pts[k + 1]], 4, AC if k / 20 < u else (200, 180, 176))
    # la hermana con la capa y el frasco
    k = u * 20
    i = min(19, int(k))
    px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * (k - i)
    py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (k - i)
    if q < 2:
        b = 4 * abs(math.sin(t * 7)) if q == 1 else 0
        tp.poly(P.suave([(px - 26, py + 8), (px - 18, py - 52 - b), (px, py - 66 - b), (px + 18, py - 52 - b), (px + 26, py + 8)]), fill=(96, 60, 110), outline=B, w=4)
        tp.circle(px, py - 72 - b, 17, fill=(240, 200, 170), outline=B, w=3)
        tp.poly(P.suave([(px - 19, py - 66 - b), (px - 14, py - 90 - b), (px + 8, py - 94 - b), (px + 20, py - 76 - b), (px + 10, py - 82 - b), (px - 8, py - 80 - b)]), fill=(120, 74, 46))
    # el frasco grande
    fx, fy = 240, 132
    late = 1 + 0.12 * max(0, math.sin(t * 6)) ** 3
    P.rayos(tp, fx, fy + 4, 66, 84, 14, (250, 200, 190), t, 5)
    tp.rect(fx - 40, fy - 32, fx + 40, fy + 52, fill=(250, 232, 200), outline=B, w=5, r=14)
    tp.rect(fx - 36, fy - 12, fx + 36, fy + 48, fill=(240, 190, 120), r=11)
    tp.rect(fx - 30, fy - 48, fx + 30, fy - 30, fill=(150, 100, 60), outline=B, w=4, r=5)
    P.corazon(tp, fx, fy + 14, 23 * late, (214, 50, 66))
    tp.line([(fx - 28, fy - 18), (fx - 28, fy + 34)], 5, WHITE)


SPEC = P.spec(
    493, "rojo", "vals", ['EL CORAZÓN DE', 'CHOPIN VIAJÓ', 'ESCONDIDO'], 'murio', 'frasco', '¡SHHH!',
    fondos=[(None, 142), ('Ludwika', 97), ('columna', 157)],
    poses=[(None, 'señala'), ('frasco', 'susto'), ('murio', 'explica'), ('Ludwika', 'explica'), ('columna', 'explica'), ('quedaria', 'señala')],
    dibujo=dibujo,
    tarjetas=[('murio', 'Ludwika', 'MURIÓ EN PARÍS,', 'EN 1849'), ('Ludwika', 'columna', 'SU HERMANA CRUZÓ', 'LA FRONTERA'), ('columna', 'quedaria', 'EN UNA COLUMNA,', 'EN VARSOVIA')],
    preg=('quedaria', '¿Dónde quedaría', 'tu corazón?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'viaje': 'Ludwika', 'igle': 'adentro de'})
