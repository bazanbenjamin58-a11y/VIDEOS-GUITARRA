"""481 El pedal verde que está en todos lados."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=481, nombre='El pedal verde que está en todos lados', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Este pedal verde hace gritar a las válvulas! El Tube Screamer nació en Japón, en mil novecientos setenta y nueve. Lo diseñó Susumu Tamura. No rompe el sonido: lo empuja, y levanta los medios. ¡Por eso tu solo se escucha arriba de la banda! ¿Cuál es tu pedal preferido?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡LOS MEDIOS ARRIBA!", AC, m=36)
    B = (22, 40, 30)
    tp.rect(28, 80, 452, 362, fill=(226, 240, 220))
    c = (t % 4) / 4
    on = c > 0.22
    pis = max(0, 1 - abs(c - 0.2) / 0.09)
    x, y = 124, 228
    tp.poly([(x - 74, y - 128), (x + 74, y - 128), (x + 80, y + 122), (x - 80, y + 122)], fill=(70, 160, 90), outline=B, w=6)
    tp.line([(x - 64, y - 118), (x - 69, y + 112)], 5, (130, 206, 140))
    for d, a in ((-44, 40), (0, 120), (44, 80)):
        cy = y - 96 + (14 if d == 0 else 0)
        r = 17 if d else 14
        tp.circle(x + d, cy, r, fill=(34, 34, 40), outline=B, w=3)
        q = math.radians(-220 + a + (8 * math.sin(t * 2) if on else 0))
        tp.line([(x + d, cy), (x + d + (r - 3) * math.cos(q), cy + (r - 3) * math.sin(q))], 4, WHITE)
    tp.circle(x, y - 118 + 4, 6, fill=(255, 60, 50) if on else (110, 40, 40), outline=B, w=2)
    if on:
        P.rayos(tp, x, y - 114, 9, 16, 8, (255, 120, 90), t, 3)
    tp.text(x, y - 40, "TUBE", "arialblack", 25, WHITE)
    tp.text(x, y - 15, "SCREAMER", "arialblack", 20, WHITE)
    tp.rect(x - 60, y + 12 + 5 * pis, x + 60, y + 104, fill=(44, 60, 50), outline=B, w=5, r=9)
    for i in range(5):
        tp.line([(x - 46, y + 28 + i * 15 + 5 * pis), (x + 46, y + 28 + i * 15 + 5 * pis)], 5, (74, 96, 80))
    if c < 0.4:
        sy = y + 4 - 60 * (1 - pis) * (1 if c < 0.2 else smooth(min(1, (c - 0.2) / 0.15)))
        if sy > 130 or c < 0.4:
            P.zapatilla(tp, x + 6, sy, 0.82, -8, (230, 80, 70), B)
    for d in (-1, 1):
        x2 = x + d * 80
        tp.line([(x2, y - 74), (x2 + d * 12, y - 74)], 13, (60, 64, 74))
    tp.line(P.suave([(216, 154), (232, 160), (238, 178), (252, 190)])[:19], 6, (40, 44, 54))
    gx0, gx1, gy = 258, 440, 306
    tp.rect(246, 172, 444, 326, fill=(24, 36, 30), outline=B, w=5, r=10)
    for i in range(1, 4):
        tp.line([(256, 178 + i * 32), (434, 178 + i * 32)], 1.5, (54, 80, 64))
    e = smooth(min(1, max(0, (c - 0.22) / 0.14))) * (1 - smooth(min(1, max(0, (c - 0.94) / 0.06))))
    n = 11
    for i in range(n):
        q = i / (n - 1)
        base = 30 + 10 * math.sin(i * 1.7) + 6 * math.sin(t * 9 + i * 2.1)
        h = base * (1 - 0.35 * e * (abs(q - 0.5) * 2) ** 1.3) + 78 * e * math.exp(-((q - 0.5) / 0.17) ** 2)
        col = P.lerp3((110, 170, 120), (255, 200, 60), e * math.exp(-((q - 0.5) / 0.2) ** 2))
        xx = gx0 + i * 16.4
        tp.rect(xx, gy - h, xx + 11, gy, fill=col, r=2)
    for s, xx in (("GRAVES", 276), ("MEDIOS", 346), ("AGUDOS", 414)):
        tp.text(xx, 316, s, "arialblack", 10.5, (255, 214, 90) if (s == "MEDIOS" and e > 0.5) else (150, 190, 160))
    tp.rect(300, 92, 388, 162, fill=(250, 250, 244), outline=B, w=4, r=22)
    tp.poly([(312, 156), (300, 176), (330, 160)], fill=(250, 250, 244))
    g = 0.5 + 0.5 * math.sin(t * 24)
    tp.circle(344, 118, 21, fill=(255, 190, 80) if on else (220, 214, 200), outline=B, w=3)
    for d in (-8, 8):
        tp.circle(344 + d, 112, 3, fill=B)
    tp.ellipse(337, 119, 351, 122 + (13 + 2 * g if on else 3), fill=(150, 40, 40), outline=B, w=2)
    tp.rect(332, 140, 356, 154, fill=(150, 156, 170), outline=B, w=3)
    if on:
        P.rayos(tp, 344, 118, 26, 34, 10, (255, 150, 40), t * 2, 4)


SPEC = P.spec(
    481, "verde", "blues", ['EL PEDAL VERDE', 'QUE HACE GRITAR', 'A TU AMPLI'], 'Tube', 'gritar', '¡AAAAH!',
    fondos=[(None, 87), ('Japon', 119), ('banda', 103)],
    poses=[(None, 'señala'), ('gritar', 'susto'), ('Tube', 'explica'), ('rompe', 'explica'), ('banda', 'festeja'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tube', 'rompe', 'TUBE SCREAMER,', 'JAPÓN, 1979'), ('rompe', 'Por eso', 'EMPUJA EL SONIDO Y', 'LEVANTA LOS MEDIOS'), ('Por eso', 'Cual', 'TU SOLO, ARRIBA', 'DE LA BANDA')],
    preg=('Cual', '¿Cuál es tu', 'pedal preferido?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
