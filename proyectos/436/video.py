"""436 El duelo de guitarras que creó un día."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=436, nombre='El duelo de guitarras que creó un día', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 64),
           texto='¡Hubo un duelo de guitarras que todavía se festeja! En Paysandú, Gabino Ezeiza y Juan de Nava se enfrentaron improvisando versos. Gabino le cantó a la ciudad, ¡y se ganó a todos! Por eso el veintitrés de julio es el Día del Payador. ¿Te animás a improvisar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PAYADA EN PAYSANDÚ", AC, m=34)
    B = (52, 26, 22)
    tp.rect(44, 82, 450, 362, fill=(255, 226, 170))
    tp.rect(44, 82, 450, 150, fill=(120, 66, 60))
    for i in range(1, 8):
        tp.line([(44 + i * 52, 82), (44 + i * 52, 150)], 3, (92, 48, 46))
    for i in range(6):
        x = 74 + i * 68
        tp.line([(x, 82), (x, 96)], 3, B)
        tp.circle(x, 106, 11, fill=P.lerp3((255, 206, 90), (255, 244, 200), 0.5 + 0.5 * math.sin(t * 4 + i)), outline=B, w=3)
    tp.rect(44, 304, 450, 362, fill=(176, 112, 66))
    tp.line([(44, 304), (450, 304)], 5, B)
    turno = int(t / 1.5) % 2
    e = (t / 1.5) % 1
    for k, (x, pn, pl, piel, d) in enumerate(((130, (40, 44, 70), (30, 24, 26), (120, 78, 54), 1), (364, (150, 50, 44), (90, 56, 34), (236, 190, 150), -1))):
        on = turno == k
        b = 5 * abs(math.sin(t * 8)) if on else 0
        y = 344 - b
        tp.rect(x - 32, 306, x + 32, 322, fill=(120, 76, 44), outline=B, w=3)
        for a in (-24, 24):
            tp.line([(x + a, 322), (x + a * 1.2, 358)], 6, B)
        tp.line([(x - 12, 304 - b * 0.4), (x + d * 34, 312), (x + d * 34, 350)], 15, B)
        tp.line([(x - 12, 304 - b * 0.4), (x + d * 34, 312), (x + d * 34, 350)], 9, (60, 60, 76))
        tp.rect(x - 24, 236 - b, x + 24, 308 - b, fill=pn, outline=B, w=4, r=10)
        tp.poly([(x - 12, 238 - b), (x + 12, 238 - b), (x, 258 - b)], fill=(250, 246, 236))
        tp.circle(x, 212 - b, 23, fill=piel, outline=B, w=4)
        tp.poly([(x - 40, 202 - b), (x + 40, 202 - b), (x + 34, 192 - b), (x - 34, 192 - b)], fill=pl, outline=B, w=3)
        tp.poly([(x - 21, 193 - b), (x - 17, 172 - b), (x + 17, 172 - b), (x + 21, 193 - b)], fill=pl, outline=B, w=3)
        for a in (-8, 8):
            tp.circle(x + a, 210 - b, 3, fill=B)
        if on:
            tp.ellipse(x - 7, 218 - b, x + 7, 224 - b + 7 * abs(math.sin(t * 11)), fill=(150, 40, 50))
        else:
            tp.line([(x - 6, 222), (x + 6, 222)], 3, B)
        guitar(tp, x - d * 6, 282 - b, 0.27, 66 * d, "criolla")
        tp.line([(x - d * 20, 254 - b), (x - d * 30, 280 - b), (x - d * 6, 282 - b + (5 * math.sin(t * 16) if on else 0))], 8, pn)
        tp.circle(x - d * 6, 282 - b + (5 * math.sin(t * 16) if on else 0), 7, fill=piel, outline=B, w=2)
        if on:
            s = min(1, e * 7)
            cx, cy = x + d * 58, 166
            tp.rect(cx - 56 * s, cy - 26 * s, cx + 56 * s, cy + 22 * s, fill=(255, 252, 244), outline=B, w=4, r=14)
            tp.poly([(x + d * 28, cy + 14 * s), (x + d * 48, cy + 16 * s), (x + d * 24, cy + 34 * s)], fill=(255, 252, 244), outline=None)
            if s > 0.9:
                n = int(e * 5)
                for r in range(3):
                    L = (76, 60, 84)[r] * min(1, max(0, e * 4 - r))
                    if L > 4:
                        tp.line([(cx - 42, cy - 14 + r * 12), (cx - 42 + L, cy - 14 + r * 12)], 5, AC if r == 2 else (120, 96, 90))
    tp.circle(247, 244, 26, fill=AC, outline=B, w=4)
    tp.text(247, 245, "VS", "arialblack", 23, WHITE)


SPEC = P.spec(
    436, "rojo", "milonga", ['EL DUELO DE', 'GUITARRAS QUE', 'HIZO HISTORIA'], 'Paysandu', 'duelo', '¡DUELO!',
    fondos=[(None, 93), ('improvisando', 138), ('julio', 143)],
    poses=[(None, 'señala'), ('duelo', 'susto'), ('Paysandu', 'explica'), ('improvisando', 'explica'), ('ciudad', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paysandu', 'improvisando', 'EZEIZA VS. DE NAVA,', 'PAYSANDÚ, 1884'), ('improvisando', 'julio', 'VERSOS INVENTADOS', 'EN EL MOMENTO'), ('julio', 'Te animas', '23 DE JULIO:', 'DÍA DEL PAYADOR')],
    preg=('Te animas', '¿Te animás a', 'improvisar?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
