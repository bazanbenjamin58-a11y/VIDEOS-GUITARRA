"""561 Las dos notas que hicieron reír a Spielberg."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=561, nombre='Las dos notas que hicieron reír a Spielberg', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Spielberg se largó a reír cuando escuchó la música de Tiburón! John Williams se la tocó en el piano, y eran apenas dos notas. El director creyó que era una broma. La escuchó de nuevo… ¡y sintió que algo se le venía encima! Dos notas, cada vez más rápido. ¿Te meterías al mar con esa música?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "s"), 2.4)
    B = (16, 32, 56)
    P.tit(tp, w, "¿Y ESO ES TODO?" if k == 1 else "TAN-TAN… TAN-TAN…", AC, m=38)
    if k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        tp.rect(28, 322, 452, 360, fill=(186, 130, 86))
        n = int(t * 2.4) % 2
        tp.rect(40, 214, 310, 316, fill=(60, 44, 46), outline=B, w=5, r=8)
        tp.rect(52, 234, 298, 302, fill=WHITE, outline=B, w=3)
        for i in range(8):
            x = 52 + i * 30.75
            on = i == 2 + n
            tp.rect(x, 234 + (4 if on else 0), x + 30.75, 302, fill=(250, 90, 80) if on else WHITE, outline=B, w=3)
        for i in (0, 1, 3, 4, 5, 7):
            x = 52 + (i + 1) * 30.75
            if x < 290:
                tp.rect(x - 9, 234, x + 9, 274, fill=B)
        P.monigote(tp, 116, 212, 0.86, (70, 90, 130), pelo=(206, 206, 210), brazos=(30, 30), boca=0.2, borde=B)
        for i in (0, 1):
            a = 1 if i == n else 0.35
            tp.circle(214 + i * 58, 150 - 8 * (i == n), 24, fill=P.lerp3((250, 226, 180), (250, 90, 80), a), outline=B, w=4)
            P.nota(tp, 210 + i * 58, 158 - 8 * (i == n), 0.62, WHITE)
        r = abs(math.sin(t * 9))
        P.figura(tp, 376, 352 - 5 * r, 1.02, (90, 140, 110), pelo=(80, 54, 40), brazos=(60, 60), codos=(100, 100), boca=1.0, barba=(80, 54, 40), lentes=True, falda=None, largo=False, pant=(70, 80, 110), borde=B)
        for i in range(3):
            tp.text(330 + i * 44, 118 - 9 * abs(math.sin(t * 8 + i)), "JA", "arialblack", 27, (214, 60, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 190, 130))
        tp.circle(350, 172, 40, fill=(255, 236, 170))
        for i in range(4):
            tp.line([(300 + i * 12, 226 + i * 6), (400 - i * 12, 226 + i * 6)], 3, (255, 224, 160))
        c = ((t - TT["r"]) / 3.2 if TT and t > TT["r"] else (t / 5) % 1 if not TT else 0.25 + 0.05 * math.sin(t * 2))
        c = min(1, max(0, c))
        v_ = 3 + 14 * c
        x = 64 + 176 * c
        y = 232 + 4 * math.sin(t * 3)
        tp.rect(28, 226, 452, 360, fill=(70, 150, 190))
        tp.poly(P.suave([(x - 6, y + 14), (x + 12, y - 46), (x + 48, y - 74), (x + 44, y - 30), (x + 60, y + 14)]), fill=(100, 116, 136), outline=B, w=5)
        tp.poly([(28, 246)] + [(28 + i * 10.6, 240 + 4 * math.sin(i * 0.9 + t * 4)) for i in range(41)] + [(452, 246), (452, 360), (28, 360)], fill=(44, 116, 164))
        tp.poly(P.suave([(x - 92, 300), (x - 60, 280), (x + 40, 266), (x + 106, 284), (x + 124, 306), (x + 60, 326), (x - 40, 318)], 8), fill=(34, 92, 136)) if x - 92 > 30 else tp.poly(P.suave([(50, 294), (x + 40, 268), (x + 106, 284), (x + 124, 306), (x + 60, 326), (52, 314)], 8), fill=(34, 92, 136))
        for i in range(6):
            tp.poly([(x + 66 + i * 9, 304), (x + 75 + i * 9, 304), (x + 70 + i * 9, 314)], fill=WHITE)
        tp.circle(x + 80, 288, 4, fill=WHITE)
        xn, yn = 402, 246 + 4 * math.sin(t * 5)
        for d in (-1, 1):
            tp.line([(xn + d * 12, yn), (xn + d * 27, yn - 32 - 8 * math.sin(t * 13))], 10, B)
            tp.line([(xn + d * 12, yn), (xn + d * 27, yn - 32 - 8 * math.sin(t * 13))], 5.5, (240, 196, 160))
        P.carita(tp, xn, yn - 20, 21, (240, 196, 160), -1.0, B)
        tp.arc(xn, yn - 22, 19, 190, 350, 9, (120, 70, 40))
        for d in (-1, 1):
            tp.arc(xn + d * 26, yn + 8, 14, 190, 350, 4, WHITE)
        n = int(t * v_ / 3) % 2
        for i in (0, 1):
            tp.circle(66 + i * 50, 116, 20 + 4 * (i == n), fill=(250, 80, 70) if i == n else (250, 220, 190), outline=B, w=4)
            P.nota(tp, 62 + i * 50, 123, 0.55, WHITE if i == n else B)


SPEC = P.spec(
    561, "azul", "epica", ['SOLO DOS NOTAS…', '¡Y DA PÁNICO', 'EL MAR!'], 'John', 'Tiburon', '¿¡DOS NOTAS!?',
    fondos=[(None, 163), ('piano', 90), ('encima', 127)],
    poses=[(None, 'señala'), ('Tiburon', 'susto'), ('John', 'explica'), ('broma', 'explica'), ('encima', 'festeja'), ('Te meterias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('John', 'broma', 'JOHN WILLIAMS', 'AL PIANO, 1975'), ('broma', 'encima', 'SPIELBERG PENSÓ', 'QUE ERA UN CHISTE'), ('encima', 'Te meterias', 'CADA VEZ', 'MÁS RÁPIDO')],
    preg=('Te meterias', '¿Te meterías al', 'mar con esa música?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'piano', 's': 'sintio', 'r': 'cada vez'})
