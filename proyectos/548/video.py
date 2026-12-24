"""548 Así desfilaba la banda de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=548, nombre='Así desfilaba la banda de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 72),
           texto='¡La Biblia cuenta cómo se acomodaba la banda para desfilar! Está en el Salmo sesenta y ocho: adelante iban los cantores, atrás los que tocaban las cuerdas, y en el medio, las chicas con sus panderos. ¡Nada de amontonarse! Cada uno tenía su lugar, hace miles de años. ¿Vos en cuál irías?')


def dibujo(tp, w, h, t, ki):
    B = (12, 44, 52)
    P.tit(tp, w, "CADA UNO EN SU LUGAR", AC, m=36)
    tp.rect(40, 82, 446, 358, fill=(190, 230, 240))
    tp.circle(404, 118, 22, fill=(255, 236, 150))
    tp.poly([(40, 230)] + [(40 + i * 10.15, 196 - 20 * math.sin(i * 0.17 + 1.2)) for i in range(41)] + [(446, 230)], fill=(196, 206, 150))
    tp.rect(196, 128, 446, 232, fill=(236, 210, 164), outline=(168, 128, 86), w=3)
    for i in range(8):
        tp.rect(196 + i * 32, 114, min(446, 214 + i * 32), 132, fill=(236, 210, 164), outline=(168, 128, 86), w=3)
    tp.poly([(378, 232), (378, 178), (392, 160), (412, 154), (432, 160), (446, 178), (446, 232)], fill=(120, 84, 58), outline=(168, 128, 86), w=4)
    for i in range(12):
        tp.rect(206 + (i * 43) % 160, 146 + (i * 29) % 76, 226 + (i * 43) % 160, 150 + (i * 29) % 76, fill=(212, 178, 130))
    tp.rect(40, 230, 446, 358, fill=(226, 192, 140))
    for i in range(12):
        x = 40 + (i * 37 - t * 34) % 396
        tp.rect(x, 330 + (i * 7) % 20, x + 10, 334 + (i * 7) % 20, fill=(202, 164, 112))
    s = math.sin(t * 7)
    L = [TT[q] - 0.1 if TT else 0 for q in ("b", "c", "a")]
    gr = ((76, 134, "CUERDAS"), (212, 268, "PANDEROS"), (342, 398, "VOCES"))
    cols = ((214, 110, 70), (90, 110, 180), (200, 80, 120), (240, 170, 60), (70, 150, 120), (140, 96, 170))
    for g, (x0, x1, lb) in enumerate(gr):
        dt = t - L[g]
        salto = 16 * abs(math.sin(dt * 7)) if TT and 0 <= dt < 1.4 else 0
        for j, x in enumerate((x0, x1)):
            i = g * 2 + j
            y = 318 - 5 * abs(math.sin(t * 7 + i)) - salto
            q = 10 * math.sin(t * 7 + i)
            pi = ((222, 170, 130), (190, 134, 98), (236, 190, 150))[i % 3]
            br, co = ((36, 30), (-84, -92)) if g == 0 else ((128 + q, 20 + q), (30, 0)) if g == 1 else ((26 + q, 26 - q), (66, 66))
            m = P.figura(tp, x, y, 0.72, cols[i], pelo=((60, 40, 30), (34, 26, 26), (96, 58, 36))[i % 3], piel=pi, brazos=br, codos=co, falda="larga", largo=g == 1, faja=(250, 224, 150), panio=(250, 240, 220) if g != 1 and j else None,
                         barba=(60, 40, 32) if g != 1 and not j else None, boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)) if g == 2 else 0.0, borde=B, paso_=8 * math.sin(t * 7 + i), gira=1)
            if g == 0:
                P.lira(tp, x + 3, y - 84, 0.56, (214, 146, 62), B, 8, t + i)
            if g == 1:
                a, b = m[0]
                f = P.giro(a - 4, b - 10, 1, 14 * math.sin(t * 14 + i))
                tp.circle(a - 4, b - 10, 19, fill=(255, 246, 224), outline=(196, 60, 60), w=6)
                for u in range(6):
                    tp.circle(*f(18 * math.cos(u * 1.047), 18 * math.sin(u * 1.047)), 3.6, fill=(250, 206, 84), outline=B, w=1.5)
        if not TT or dt > 0 or t < TT["h"]:
            on = TT and 0 <= dt < 1.6
            P.cartel(tp, (x0 + x1) / 2, 339, 128, 32, lb, AC if on else (255, 253, 245), WHITE if on else B, 0, 23, B)
    P.notas(tp, t, 330, 430, 151, 107, 3, (200, 60, 90), 0.7)


SPEC = P.spec(
    548, "turquesa", "pop", ['ASÍ DESFILABA', 'LA BANDA', 'DE LA BIBLIA'], 'Salmo', 'desfilar', '¡EN FILA!',
    fondos=[(None, 164), ('cuerdas', 94), ('Nada', 95)],
    poses=[(None, 'señala'), ('desfilar', 'susto'), ('Salmo', 'explica'), ('cuerdas', 'explica'), ('Nada', 'festeja'), ('en cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Salmo', 'atras', 'ADELANTE:', 'LOS CANTORES'), ('atras', 'Nada', 'ATRÁS: CUERDAS', 'MEDIO: PANDEROS'), ('Nada', 'en cual', 'SALMO 68:25,', 'CADA UNO SU LUGAR')],
    preg=('en cual', '¿En qué lugar', 'irías vos?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'h': 'Salmo', 'a': 'cantores', 'b': 'cuerdas', 'c': 'chicas'})
