"""521 El director de coro de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=521, nombre='El director de coro de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 68),
           texto='¡La Biblia dice quién dirigía el coro, y por qué lo eligieron! Se llamaba Quenanías, y era el jefe de los levitas en la música. Cuando David llevó el arca a Jerusalén, él estuvo a cargo del canto. ¿El motivo? ¡Porque entendía de eso! Está en Primero de Crónicas quince. ¿Cuánto practicás vos por semana?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.4)
    B = (22, 12, 40)
    P.tit(tp, w, "¡PORQUE SABÍA!" if c > 0.5 else "EL DIRECTOR", COLOR, m=42)
    tp.rect(34, 82, 446, 360, fill=(50, 32, 88))
    for i in range(5):
        x = 74 + i * 84
        tp.poly([(x - 8, 82), (x + 8, 82), (x + 40, 262), (x - 40, 262)], fill=(60, 40, 102))
    tp.rect(34, 258, 446, 360, fill=(84, 56, 118))
    # patrón de cuatro tiempos
    cx, cy = 322, 176
    pt = [(0, -70), (0, 58), (-78, 6), (78, 6), (0, -70)]
    cu = [26, -30, 34, 26]

    def pos(u):
        s = min(3, int(u))
        f = u - s
        (x0, y0), (x1, y1) = pt[s], pt[s + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        b = cu[s] * math.sin(math.pi * f)
        return cx + x0 + (x1 - x0) * f + b * (y1 - y0) / L, cy + y0 + (y1 - y0) * f - b * (x1 - x0) / L
    for s in range(4):
        pts = [pos(s + q / 14 * 0.999) for q in range(15)]
        tp.line(pts, 6, (120, 92, 170))
    u = (t * 2.0) % 4
    s = int(u)
    f = u - s
    uu = s + smooth(f) * 0.999
    cola = [pos(max(s, uu - q * 0.03)) for q in range(10)]
    tp.line(cola, 9, COLOR)
    for i in range(4):
        x, y = cx + pt[i + 1][0], cy + pt[i + 1][1]
        on = (s == i and f > 0.75) or (s == (i + 1) % 4 and f < 0.25)
        tp.circle(x, y, 21 if on else 17, fill=COLOR if on else (74, 50, 120), outline=COLOR, w=4)
        tp.text(x, y, str(i + 1), "arialblack", 22 if on else 18, B if on else WHITE)
    dx, dy = pos(uu)
    tp.circle(dx, dy, 9, fill=(255, 236, 120), outline=B, w=3)
    # Quenanías
    x, y = 126, 322
    hx, hy = x + 62 + (dx - cx) * 0.34, y - 122 + (dy - cy) * 0.42
    tp.poly(P.suave([(x - 38, y), (x - 30, y - 92), (x - 12, y - 120), (x + 14, y - 120), (x + 31, y - 92), (x + 40, y)]), fill=(236, 232, 244), outline=B, w=5)
    tp.poly([(x - 8, y - 116), (x + 10, y - 116), (x + 14, y - 2), (x - 12, y - 2)], fill=(110, 70, 190), outline=B, w=3)
    tp.poly([(x - 32, y - 66), (x + 33, y - 66), (x + 34, y - 54), (x - 33, y - 54)], fill=(240, 190, 80), outline=B, w=3)
    hx2, hy2 = x - 60 - (dx - cx) * 0.26, y - 116 + (dy - cy) * 0.36
    for (a, b, d) in ((hx, hy, 1), (hx2, hy2, -1)):
        m_ = ((x + d * 26 + a) / 2 + d * 8, (y - 96 + b) / 2 + 14)
        tp.line([(x + d * 24, y - 98), m_, (a, b)], 21, B)
        tp.line([(x + d * 24, y - 98), m_, (a, b)], 13, (236, 232, 244))
        tp.circle(a, b, 9, fill=(214, 160, 118), outline=B, w=3)
    tp.line([(hx, hy), (hx + 20, hy - 30)], 5, (255, 236, 120))
    tp.circle(x, y - 146, 27, fill=(214, 160, 118), outline=B, w=4)
    tp.poly(P.suave([(x - 27, y - 146), (x - 20, y - 118), (x, y - 104), (x + 20, y - 118), (x + 27, y - 146), (x + 10, y - 134), (x - 10, y - 134)]), fill=(70, 48, 40), outline=B, w=3)
    tp.poly(P.suave([(x - 30, y - 150), (x - 26, y - 176), (x, y - 184), (x + 26, y - 176), (x + 30, y - 150), (x, y - 160)]), fill=(240, 190, 80), outline=B, w=4)
    for d in (-1, 1):
        tp.circle(x + d * 9 + 2, y - 145, 3, fill=B)
    # el coro, abajo
    g = abs(math.sin(math.pi * t * 2.0))
    for i in range(9):
        xx = 60 + i * 45
        yy = 326 + (5 if i % 2 else 0) - 3 * g
        tp.poly([(xx - 24, 360), (xx - 19, yy + 18), (xx + 19, yy + 18), (xx + 24, 360)], fill=(236, 232, 244), outline=B, w=3)
        tp.circle(xx, yy, 17, fill=((214, 160, 118), (180, 122, 84), (236, 190, 150))[i % 3], outline=B, w=3)
        tp.poly(P.suave([(xx - 18, yy - 2), (xx - 15, yy - 18), (xx, yy - 22), (xx + 15, yy - 18), (xx + 18, yy - 2), (xx, yy - 8)]), fill=((110, 70, 190), (240, 190, 80))[i % 2], outline=B, w=2)
        tp.ellipse(xx - 5, yy + 7 - 5 * g, xx + 5, yy + 7 + 4 * g + 1, fill=(120, 24, 50))


SPEC = P.spec(
    521, "violeta", "epica", ['EL DIRECTOR DE', 'CORO QUE ESTÁ', 'EN LA BIBLIA'], 'Quenanias', 'coro', '¡A CANTAR!',
    fondos=[(None, 164), ('David', 153), ('motivo', 91)],
    poses=[(None, 'señala'), ('coro', 'susto'), ('Quenanias', 'explica'), ('David', 'explica'), ('entendia', 'festeja'), ('practicas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Quenanias', 'Cuando', 'QUENANÍAS,', 'JEFE DE LEVITAS'), ('Cuando', 'motivo', 'CON EL ARCA,', 'A JERUSALÉN'), ('motivo', 'practicas', '1 CRÓNICAS 15:22,', 'PORQUE SABÍA')],
    preg=('practicas', '¿Cuánto practicás', 'por semana?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'motivo'})
