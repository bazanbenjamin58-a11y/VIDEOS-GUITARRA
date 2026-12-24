"""448 El baterista de un solo brazo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=448, nombre='El baterista de un solo brazo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto='¡Perdió un brazo, y siguió siendo baterista! Rick Allen, de Def Leppard, tuvo un accidente en mil novecientos ochenta y cuatro. Armó una batería con pedales: su pie hace lo que hacía el brazo. Volvió… ¡y grabaron su disco más vendido! ¿Cuál es tu excusa para no practicar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BATERÍA CON PEDALES", AC, m=33)
    B, piel = (40, 20, 26), (240, 200, 168)
    tp.rect(44, 82, 450, 362, fill=(66, 38, 72))
    for i, a in enumerate((92, 196, 300, 404)):
        k = 0.4 + 0.4 * math.sin(t * 4 + i * 1.7)
        tp.poly([(a - 10, 82), (a + 10, 82), (a + 44, 250), (a - 44, 250)], fill=P.lerp3((66, 38, 72), ((250, 120, 90), (120, 140, 250))[i % 2], 0.25 + 0.3 * k))
    tp.rect(44, 274, 450, 362, fill=(250, 236, 214))
    tp.line([(44, 274), (450, 274)], 4, B)
    b = t * 3.2
    f = b % 1
    sel = (0, 2, 1, 2)[int(b) % 4]
    g = max(0, 1 - f * 1.8)
    x, y = 247, 150
    tp.rect(x - 27, y + 18, x + 27, y + 84, fill=(36, 36, 48), outline=B, w=4, r=12)
    tp.poly(P.suave([(x - 27, y + 8), (x - 30, y - 20), (x, y - 34), (x + 30, y - 20), (x + 27, y + 10), (x + 16, y - 6), (x - 16, y - 6)]), fill=(120, 74, 40), outline=B, w=3)
    tp.circle(x, y + 1, 20, fill=piel, outline=B, w=3)
    tp.poly([(x - 21, y - 5), (x - 8, y - 20), (x + 14, y - 20), (x + 21, y - 4), (x, y - 9)], fill=(120, 74, 40))
    for d in (-7, 7):
        tp.circle(x + d, y + 2, 2.6, fill=B)
    tp.arc(x, y + 7, 7, 10, 170, 3, B)
    tp.poly([(x + 20, y + 22), (x + 36, y + 28), (x + 34, y + 44), (x + 24, y + 42)], fill=(36, 36, 48), outline=B, w=3)
    for cx, cy, r, an in ((128, 130, 42, -8), (366, 130, 42, 8)):
        z = P.giro(cx, cy, 1, an + 5 * math.sin(t * 9))
        tp.line([(cx, cy), (cx, 270)], 4, (190, 196, 210))
        tp.poly([z(r * math.cos(math.radians(a)), 9 * math.sin(math.radians(a))) for a in range(0, 360, 15)], fill=(250, 206, 90), outline=B, w=3)
    piezas = (("TOM", 180, 196, 30, 24), ("REDOBLANTE", 326, 208, 36, 22), ("PLATO", 366, 130, 0, 0))
    for k, (n, cx, cy, r, h) in enumerate(piezas[:2]):
        e = g if sel == k else 0
        tp.poly([(cx - r, cy), (cx + r, cy), (cx + r - 2, cy + h + 14), (cx - r + 2, cy + h + 14)], fill=(214, 50, 60), outline=B, w=4)
        tp.ellipse(cx - r, cy - 10, cx + r, cy + 10, fill=P.lerp3((244, 240, 232), (255, 226, 90), e), outline=B, w=4)
        if e > 0.1:
            P.rayos(tp, cx, cy, r * 0.6 + 14 * f, r * 0.9 + 22 * f, 9, (255, 226, 90), 0, 4)
    if sel == 2 and g > 0.1:
        P.rayos(tp, 366, 130, 20, 34 + 18 * f, 10, (255, 250, 220), 0, 4)
    tp.circle(247, 236, 43, fill=(214, 50, 60), outline=B, w=5)
    tp.circle(247, 236, 34, fill=(250, 246, 240), outline=B, w=3)
    tp.poly(P.rayo_pts(247, 236, 1.0) if hasattr(P, "rayo_pts") else [(252, 212), (232, 240), (246, 240), (240, 262), (262, 232), (248, 232)], fill=(250, 180, 40), outline=B, w=3)
    m = abs(math.sin(b * math.pi))
    hx, hy = x - 62, 186 - 34 * m
    tp.line([(x - 20, y + 30), (x - 50, y + 44 - 14 * m), (hx + 10, hy - 6)], 15, B)
    tp.line([(x - 20, y + 30), (x - 50, y + 44 - 14 * m), (hx + 10, hy - 6)], 10, piel)
    tp.line([(hx + 14, hy - 10), (hx - 24, hy + 8)], 6, B)
    tp.line([(hx + 14, hy - 10), (hx - 24, hy + 8)], 3, (230, 190, 130))
    for k, px in enumerate((118, 206, 294)):
        an = 6 if sel == k and f < 0.5 else 18
        z = P.giro(px - 26, 346, 1, -an)
        tp.poly([(px - 32, 344), (px + 32, 344), (px + 32, 354), (px - 32, 354)], fill=(70, 70, 86), outline=B, w=3)
        tp.poly([z(0, -12), z(56, -12), z(56, -1), z(0, -1)], fill=(250, 180, 40) if sel == k else (180, 186, 200), outline=B, w=3)
        if sel == k:
            q = P.giro(px - 30, 334, 1, -an)
            tp.poly(P.suave([q(-4, -2), q(-6, -34), q(16, -36), q(30, -20), q(58, -14), q(62, -2)], 4), fill=(230, 60, 70), outline=B, w=4)
            tp.line([q(0, -3), q(60, -3)], 6, WHITE)
            for d in (18, 28):
                tp.line([q(d, -30 + (d - 18)), q(d + 10, -24 + (d - 18))], 3, WHITE)
    tp.rect(344, 296, 440, 350, fill=(36, 36, 48), outline=B, w=4, r=8)
    tp.text(392, 312, "SUENA", "arialblack", 14, (200, 206, 220))
    tp.text(392, 334, ("TOM", "CAJA", "PLATO")[sel], "arialblack", 19, (255, 206, 80))


SPEC = P.spec(
    448, "rojo", "rock", ['PERDIÓ UN BRAZO', 'Y SIGUIÓ SIENDO', 'BATERISTA'], 'Rick', 'brazo', '¡Y SIGUIÓ!',
    fondos=[(None, 109), ('pedales', 96), ('Volvio', 103)],
    poses=[(None, 'señala'), ('brazo', 'susto'), ('Rick', 'explica'), ('pedales', 'explica'), ('Volvio', 'festeja'), ('excusa', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Rick', 'pedales', 'RICK ALLEN,', 'DE DEF LEPPARD'), ('pedales', 'Volvio', 'EL PIE HACE LO QUE', 'HACÍA EL BRAZO'), ('Volvio', 'excusa', 'HYSTERIA: MÁS DE', '20 MILLONES')],
    preg=('excusa', '¿Cuál es tu', 'excusa?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
