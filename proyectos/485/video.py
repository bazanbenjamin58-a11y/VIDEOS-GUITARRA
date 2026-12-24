"""485 La correa que te arruina el Fa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=485, nombre='La correa que te arruina el Fa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡Tu Fa suena mal por culpa de la correa! Si la guitarra cuelga muy abajo, la muñeca se dobla de más, y los dedos no llegan. Hacé esto: sentate, mirá a qué altura queda, y ajustá la correa para que parado quede igual. ¡Notás la diferencia hoy mismo! ¿Vos dónde la usás?')


def dibujo(tp, w, h, t, ki):
    c = P.tramo(t, TT, "x", 2, 4.65) / 5
    e = smooth(min(1, max(0, (c - 0.4) / 0.14))) * (1 - smooth(min(1, max(0, (c - 0.94) / 0.06))))
    P.tit(tp, w, "FACHERO… E INCÓMODO" if e < 0.5 else "¡AHORA SÍ LLEGÁS!", AC if e < 0.5 else (30, 140, 80), m=31 if e < 0.5 else 36)
    B = (50, 24, 28)
    tp.rect(44, 82, 450, 362, fill=(255, 232, 214))
    tp.rect(44, 336, 450, 362, fill=(214, 170, 140))
    x, y = 170, 148
    for d in (-17, 17):
        tp.line([(x + d, 254), (x + d * 1.3, 344)], 27, B)
        tp.line([(x + d, 254), (x + d * 1.3, 342)], 19, (60, 70, 110))
        tp.ellipse(x + d * 1.3 - 19, 334, x + d * 1.3 + 17, 352, fill=WHITE, outline=B, w=4)
    tp.poly(P.suave([(x - 42, y + 38), (x + 42, y + 38), (x + 36, 262), (x - 36, 262)], 4), fill=(40, 40, 50), outline=B, w=5)
    gy = 292 - 76 * e
    tp.line([(x - 34, y + 38), (x + 40, gy - 6)], 13, B)
    tp.line([(x - 34, y + 38), (x + 40, gy - 6)], 8, AC)
    tp.circle(x, y, 34, fill=(240, 196, 160), outline=B, w=5)
    tp.poly(P.suave([(x - 36, y + 2), (x - 36, y - 20), (x - 14, y - 42), (x + 18, y - 40), (x + 36, y - 16), (x + 34, y + 2), (x + 16, y - 16), (x - 16, y - 14)]), fill=(52, 34, 26), outline=B, w=3)
    for d in (-12, 12):
        tp.circle(x + d, y - 1, 4, fill=B)
        tp.line([(x + d - 7, y - 12 + (4 if d < 0 else 0) * (1 - e)), (x + d + 7, y - 12 + (0 if d < 0 else 4) * (1 - e))], 3, B)
    if e < 0.5:
        tp.line([(x - 9 + i * 4.5, y + 15 + (3 if i % 2 else -2)) for i in range(5)], 3, B)
        u = (t * 0.9) % 1
        tp.poly(P.suave([(x + 38, y - 16 + 18 * u), (x + 33, y - 6 + 18 * u), (x + 38, y - 1 + 18 * u), (x + 43, y - 6 + 18 * u)]), fill=(90, 170, 230), outline=B, w=2)
    else:
        tp.arc(x, y + 9, 10, 15, 165, 4, B)
    guitar(tp, x - 6, gy, 0.37, 72 - 14 * e, "electrica")
    ang = math.radians(72 - 14 * e)
    hx, hy = x - 6 + 116 * math.sin(ang), gy - 116 * math.cos(ang)
    cod = (x + 74 - 10 * e, y + 104 - 8 * e)
    tp.line([(x + 36, y + 50), cod, (hx, hy)], 21, B)
    tp.line([(x + 36, y + 50), cod], 14, (40, 40, 50))
    tp.line([cod, (hx, hy)], 14, (240, 196, 160))
    tp.circle(hx, hy, 12, fill=(240, 196, 160), outline=B, w=4)
    tp.line([(x - 38, y + 50), (x - 52, y + 96), (x - 4, gy + 3 + 4 * math.sin(t * 9))], 21, B)
    tp.line([(x - 38, y + 50), (x - 52, y + 96)], 14, (40, 40, 50))
    tp.line([(x - 52, y + 96), (x - 4, gy + 3 + 4 * math.sin(t * 9))], 14, (240, 196, 160))
    cx, cy = 372, 186
    tp.circle(cx, cy, 68, fill=WHITE, outline=(220, 50, 60) if e < 0.5 else (40, 160, 90), w=8)
    an = 74 * (1 - e) + 8 * e
    p0 = (cx - 46, cy + 34)
    p1 = (cx - 4, cy + 12)
    q = math.radians(-24 - an * 0.95)
    p2 = (p1[0] + 34 * math.cos(q), p1[1] + 34 * math.sin(q))
    tp.line([p0, p1], 25, B)
    tp.line([p0, p1], 17, (240, 196, 160))
    tp.line([p1, p2], 23, B)
    tp.line([p1, p2], 15, (240, 196, 160))
    for j in range(3):
        r = q + math.radians(30 + j * 14) * (1 if e < 0.5 else 0.5)
        tp.line([p2, (p2[0] + 17 * math.cos(r), p2[1] + 17 * math.sin(r))], 9, B)
        tp.line([p2, (p2[0] + 17 * math.cos(r), p2[1] + 17 * math.sin(r))], 5, (240, 196, 160))
    if e < 0.5:
        P.rayos(tp, p1[0], p1[1], 17, 27, 8, (230, 50, 50), t * 2, 4)
    tp.text(cx, 278, "MUÑECA", "arialblack", 19, B)
    tp.text(cx, 302, "DOBLADA" if e < 0.5 else "RECTA", "arialblack", 21, (210, 40, 50) if e < 0.5 else (30, 140, 80))


SPEC = P.spec(
    485, "rojo", "rock", ['TU ACORDE SUENA', 'MAL POR CULPA', 'DE LA CORREA'], 'cuelga', 'culpa', '¡MUY ABAJO!',
    fondos=[(None, 96), ('sentate', 120), ('diferencia', 103)],
    poses=[(None, 'señala'), ('culpa', 'susto'), ('cuelga', 'explica'), ('Hace esto', 'explica'), ('diferencia', 'festeja'), ('Vos donde', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cuelga', 'Hace esto', 'MUY ABAJO: LA', 'MUÑECA SE DOBLA'), ('Hace esto', 'diferencia', 'SENTADO Y PARADO,', 'LA MISMA ALTURA'), ('diferencia', 'Vos donde', 'LOS DEDOS', 'LLEGAN SOLOS')],
    preg=('Vos donde', '¿Vos dónde', 'la usás?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'ajusta'})
