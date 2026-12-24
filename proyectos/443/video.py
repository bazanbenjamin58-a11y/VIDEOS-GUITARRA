"""443 El grito del chamamé tiene nombre."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=443, nombre='El grito del chamamé tiene nombre', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Ese grito del chamamé no es un grito cualquiera! Se llama sapucay, viene del guaraní, y puede ser de alegría, de tristeza o de coraje. En dos mil veinte, la Unesco declaró al chamamé Patrimonio Cultural de la Humanidad. ¡Con acordeón, guitarra y grito! ¿Te sale el sapucay?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡PIIIU… JU JUUU!", AC, m=40)
    B = (30, 44, 30)
    tp.rect(28, 80, 452, 362, fill=(255, 206, 140))
    tp.circle(352, 214, 56, fill=(255, 240, 190))
    for i in range(6):
        x = 58 + i * 71
        h = 44 + (i * 17) % 30
        tp.line([(x, 262), (x + 4, 262 - h)], 7, (90, 110, 60))
        for a in range(200, 345, 28):
            q = math.radians(a)
            tp.line([(x + 4, 262 - h), (x + 4 + 24 * math.cos(q), 262 - h + 20 * math.sin(q) + 3)], 6, (100, 140, 70))
    tp.rect(28, 258, 452, 300, fill=(120, 180, 190))
    for i in range(6):
        x = 40 + (i * 76 + t * 14) % 400
        tp.line([(x, 270 + (i % 3) * 9), (min(450, x + 28), 270 + (i % 3) * 9)], 3, (200, 230, 226))
    tp.rect(28, 294, 452, 362, fill=(140, 180, 90))
    b = 5 * abs(math.sin(t * 5))
    x = 118
    P.monigote(tp, x, 356 - b * 0.4, 1.12, (200, 60, 50), pelo=(40, 30, 28), brazos=(26, 26), pant=(110, 90, 70))
    y = 356 - b * 0.4 - 116 * 1.12
    tp.poly([(x - 42, y - 10), (x + 42, y - 10), (x + 32, y - 21), (x - 32, y - 21)], fill=(70, 50, 40), outline=B, w=3)
    tp.poly([(x - 20, y - 18), (x - 14, y - 40), (x + 14, y - 40), (x + 20, y - 18)], fill=(70, 50, 40), outline=B, w=3)
    k = 1 + 0.32 * math.sin(t * 5)
    x0, x1 = x - 26 - 14 * k, x + 26 + 14 * k
    y0 = y + 34
    n = 9
    pts = [(x0 + (x1 - x0) * i / n, y0 + (0 if i % 2 else 6)) for i in range(n + 1)]
    tp.poly(pts + [(px, 2 * y0 + 56 - py) for px, py in pts[::-1]], fill=(230, 60, 60), outline=B, w=3)
    for i in range(1, n):
        px = x0 + (x1 - x0) * i / n
        tp.line([(px, y0 + 4), (px, y0 + 52)], 3, (150, 30, 40))
    for d, xx in ((-1, x0), (1, x1)):
        tp.rect(xx - 11, y0 - 6, xx + 11, y0 + 62, fill=(250, 246, 236), outline=B, w=4, r=5)
        for i in range(5):
            tp.circle(xx, y0 + 5 + i * 12, 3.4, fill=B)
        tp.circle(xx + d * 6, y0 + 28, 9, fill=(240, 194, 156), outline=B, w=3)
    x = 336
    g = (t * 0.55) % 1
    a = 1 if g < 0.62 else 0
    y = 356 - (13 * math.sin(math.pi * g / 0.62) if a else 0)
    P.monigote(tp, x, y, 1.22, (40, 110, 80), pelo=(40, 30, 28), brazos=(150, 26) if a else (60, 26), boca=1 if a else 0, pant=(110, 90, 70))
    yh = y - 116 * 1.22
    hx, hy = (x - 60, yh - 34) if a else (x - 2, yh - 14)
    if a:
        f = P.giro(hx, hy, 1, -24 + 12 * math.sin(t * 9))
        tp.poly([f(-40, 4), f(40, 4), f(30, -8), f(-30, -8)], fill=(90, 64, 44), outline=B, w=3)
        tp.poly([f(-19, -6), f(-13, -28), f(13, -28), f(19, -6)], fill=(90, 64, 44), outline=B, w=3)
        for j in range(3):
            u = (g / 0.62 + j / 3) % 1
            tp.arc(x + 10, yh + 8, 28 + 56 * u, -58, 8, 6 * (1 - u) + 2, P.lerp3((210, 50, 40), (255, 206, 140), u))
        tp.text(402, 112, "¡IUJUUU!", "arialblack", 17, (200, 40, 40))
    else:
        tp.poly([(x - 44, yh - 10), (x + 44, yh - 10), (x + 34, yh - 22), (x - 34, yh - 22)], fill=(90, 64, 44), outline=B, w=3)
        tp.poly([(x - 21, yh - 19), (x - 14, yh - 42), (x + 14, yh - 42), (x + 21, yh - 19)], fill=(90, 64, 44), outline=B, w=3)
    P.notas(tp, t, 160, 250, 236, 100, 4, (30, 120, 60), 0.7)


SPEC = P.spec(
    443, "verde", "milonga", ['ESTE GRITO ES', 'PATRIMONIO DE', 'LA HUMANIDAD'], 'sapucay', 'grito', '¡SAPUCAY!',
    fondos=[(None, 133), ('Unesco', 142), ('acordeon', 143)],
    poses=[(None, 'señala'), ('grito', 'festeja'), ('sapucay', 'explica'), ('Unesco', 'explica'), ('acordeon', 'festeja'), ('Te sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sapucay', 'Unesco', 'VIENE DEL', 'GUARANÍ'), ('Unesco', 'acordeon', 'PATRIMONIO DE LA', 'HUMANIDAD, 2020'), ('acordeon', 'Te sale', 'ACORDEÓN, GUITARRA', 'Y SAPUCAY')],
    preg=('Te sale', '¿Te sale', 'el sapucay?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
