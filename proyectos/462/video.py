"""462 El que leía la música con los dedos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=462, nombre='El que leía la música con los dedos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡Ray Charles leía la música con los dedos! Quedó ciego a los siete años, y aprendió piano en braille: leía con una mano, mientras tocaba con la otra. Después las cambiaba. Tenía que memorizar cada compás… ¡y recién ahí juntaba las dos! ¿Vos tocás de memoria, o leyendo?')


def dibujo(tp, w, h, t, ki):
    c = (t % 6) / 6
    cam = 1 if c >= 0.5 else 0
    P.tit(tp, w, "LEE LA IZQUIERDA" if not cam else "LEE LA DERECHA", AC, m=38)
    B = (20, 16, 12)
    piel = (124, 80, 54)
    tp.rect(34, 82, 446, 360, fill=(92, 58, 40))
    for i in range(5):
        tp.line([(34, 112 + i * 14), (446, 114 + i * 14)], 2, (78, 48, 32))
    x0 = 52 if not cam else 250
    X = 145 if not cam else 343
    tp.poly([(x0, 100), (x0 + 186, 100), (x0 + 178, 232), (x0 + 8, 232)], fill=(252, 246, 228), outline=B, w=4)
    pat = (0b101101, 0b110100, 0b100110, 0b111010, 0b010110, 0b101010, 0b110010, 0b011011, 0b100101, 0b111100)
    u = (t * 0.45) % 1
    lin = int(t * 0.45) % 3
    for r in range(3):
        for k in range(6):
            cx, cy = x0 + 26 + k * 27, 118 + r * 38
            leido = r < lin or (r == lin and k / 6 < u)
            for d in range(6):
                px, py = cx + (d // 3) * 9, cy + (d % 3) * 9
                on = pat[(r * 6 + k) % 10] >> d & 1
                tp.circle(px, py, 3.6 if on else 1.6, fill=((214, 130, 30) if leido else B) if on else (206, 196, 170))
    kx = lambda i: 44 + i * 28.2
    act = (int(t * 3.3) * 3) % 7 + (0 if cam else 7)
    ac2 = (act + 2) if act + 2 < 14 else act - 2
    f = (t * 3.3) % 1
    for i in range(14):
        on = i in (act, ac2) and f < 0.7
        tp.rect(kx(i), 262 + (4 if on else 0), kx(i) + 28.2, 350 + (3 if on else 0), fill=(255, 226, 140) if on else (252, 250, 244), outline=B, w=3, r=4)
    for i in range(13):
        if i % 7 not in (2, 6):
            tp.rect(kx(i) + 19, 262, kx(i) + 37, 314, fill=B, r=3)
    tp.rect(38, 246, 442, 264, fill=(60, 36, 24), outline=B, w=4)
    hx, hy = x0 + 18 + 158 * u, 128 + lin * 38
    d = -1 if not cam else 1
    def mano(px, py, dd, ap):
        tp.line([(px + dd * 6, py + 44), (px + dd * 30, py + 96)], 33, B)
        tp.line([(px + dd * 6, py + 44), (px + dd * 30, py + 96)], 25, (40, 60, 120))
        tp.ellipse(px - 23, py + 10, px + 25, py + 56, fill=piel, outline=B, w=4)
        for j in range(4):
            q = -18 + j * 12
            L = (4 if ap[j] else 13)
            tp.line([(px + q, py + 26), (px + q * 1.12, py - L + 4)], 15, B)
            tp.line([(px + q, py + 26), (px + q * 1.12, py - L + 4)], 10, piel)
        tp.ellipse(px - 19, py + 16, px + 21, py + 48, fill=piel)
    mano(min(410, max(66, hx)), hy + 6, d, (0, 0, 1, 1))
    tx = (kx(act) + kx(ac2)) / 2 + 14
    mano(tx, 306 + (3 if f < 0.7 else -5) - 8, 0.4 * -d, (0 if f < 0.7 else 1, 1, 0 if f < 0.7 else 1, 1)) if False else None
    for i in (act, ac2):
        px = kx(i) + 14
        py = 322 + (0 if f < 0.7 else -10)
        tp.line([(px, py), (px + (tx - px) * 0.4, 356)], 17, B)
        tp.line([(px, py), (px + (tx - px) * 0.4, 356)], 11, piel)
    if f < 0.8:
        P.nota(tp, tx, 236 - 40 * f, 0.9 * (1 - 0.5 * f), (255, 206, 90))
    gx = 343 if not cam else 137
    y = 168 + 2 * math.sin(t * 4)
    tp.poly(P.suave([(gx - 24, y + 36), (gx + 24, y + 36), (gx + 56, y + 50), (gx + 60, 246), (gx - 60, 246), (gx - 56, y + 50)], 5), fill=(44, 40, 66), outline=B, w=4)
    tp.poly([(gx - 14, y + 36), (gx + 14, y + 36), (gx, 244)], fill=WHITE)
    tp.poly([(gx, y + 44), (gx - 15, y + 36), (gx - 15, y + 52)], fill=(200, 40, 50), outline=B, w=2)
    tp.poly([(gx, y + 44), (gx + 15, y + 36), (gx + 15, y + 52)], fill=(200, 40, 50), outline=B, w=2)
    tp.circle(gx, y, 34, fill=piel, outline=B, w=4)
    tp.poly(P.suave([(gx - 35, y - 6), (gx - 28, y - 32), (gx, y - 42), (gx + 28, y - 32), (gx + 35, y - 6), (gx + 20, y - 22), (gx - 20, y - 22)]), fill=(30, 24, 22), outline=B, w=2)
    tp.rect(gx - 29, y - 11, gx - 3, y + 8, fill=B, r=6)
    tp.rect(gx + 3, y - 11, gx + 29, y + 8, fill=B, r=6)
    tp.line([(gx - 34, y - 4), (gx + 34, y - 4)], 5, B)
    tp.line([(gx - 23, y - 6), (gx - 15, y - 6)], 3, (150, 170, 200))
    tp.line([(gx + 9, y - 6), (gx + 17, y - 6)], 3, (150, 170, 200))
    tp.poly([(gx - 14, y + 15), (gx + 14, y + 15), (gx + 7, y + 25), (gx - 7, y + 25)], fill=WHITE, outline=B, w=3)


SPEC = P.spec(
    462, "oro", "blues", ['LEÍA LA MÚSICA', 'SIN VERLA:', 'CON LOS DEDOS'], 'Quedo', 'dedos', '¡CON LOS DEDOS!',
    fondos=[(None, 90), ('braille', 107), ('memorizar', 91)],
    poses=[(None, 'señala'), ('dedos', 'susto'), ('Quedo', 'explica'), ('braille', 'explica'), ('juntaba', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Quedo', 'leia con', 'CIEGO DESDE LOS', 'SIETE AÑOS'), ('leia con', 'memorizar', 'UNA MANO LEE,', 'LA OTRA TOCA'), ('memorizar', 'Vos', 'DESPUÉS JUNTABA', 'TODO DE MEMORIA')],
    preg=('Vos', '¿De memoria', 'o leyendo?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
