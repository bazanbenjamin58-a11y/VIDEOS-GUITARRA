"""410 Un millón de dólares por la barba."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=410, nombre='Un millón de dólares por la barba', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 68),
           texto='¡Un millón de dólares por afeitarse, y dijeron que no! Billy Gibbons cuenta que una marca de afeitadoras tentó así a los barbudos de ZZ Top. La empresa lo niega. ¿Y el único sin barba? ¡El baterista, que se apellida Beard: barba, en inglés! ¿Vos te afeitarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BARBAS INTOCABLES", AC, m=38)
    B = (26, 24, 30)
    tp.rect(28, 80, 452, 362, fill=(255, 214, 130))
    P.rayos(tp, 240, 230, 60, 300, 0, WHITE, t)
    for i in range(12):
        q = i * math.pi / 6 + t * 0.15
        if i % 2 == 0:
            a, b = (240 + 130 * math.cos(q), 226 + 130 * math.sin(q)), (240 + 130 * math.cos(q + 0.26), 226 + 130 * math.sin(q + 0.26))
            tp.poly([(240, 226), a, b], fill=(255, 232, 172))
    tp.rect(28, 332, 452, 362, fill=(150, 98, 60))
    m = math.sin(t * 5)
    for x, d, c in ((122, 1, (60, 90, 160)), (262, -1, (150, 50, 60))):
        xx = x + 9 * m
        P.monigote(tp, xx, 352, 1.12, c, pelo=(150, 84, 50), piel=(238, 190, 150), brazos=(40 + 8 * m, 40 - 8 * m))
        y = 352 - 116 * 1.12
        L = 74 + 4 * math.sin(t * 5 + 1)
        tp.poly(P.suave([(xx - 21, y + 2), (xx - 12, y + 10), (xx, y + 6), (xx + 12, y + 10), (xx + 21, y + 2), (xx + 25 + 3 * m, y + 34), (xx + 9 + 6 * m, y + L), (xx - 9 + 6 * m, y + L), (xx - 25 + 3 * m, y + 34)]), fill=(196, 118, 66), outline=B, w=4)
        tp.line([(xx - 7, y + 15), (xx, y + 18), (xx + 7, y + 15)], 3, (120, 40, 40))
        for s in (-1, 1):
            tp.rect(xx + s * 10 - 9, y - 9, xx + s * 10 + 9, y + 3, fill=(20, 20, 26), r=4)
        tp.line([(xx - 10, y - 5), (xx + 10, y - 5)], 3, (20, 20, 26))
        tp.ellipse(xx - 38, y - 26, xx + 38, y - 10, fill=(56, 40, 34), outline=B, w=3)
        tp.poly([(xx - 22, y - 18), (xx - 18, y - 46), (xx + 18, y - 46), (xx + 22, y - 18)], fill=(56, 40, 34), outline=B, w=3)
        guitar(tp, xx - 12, 306, 0.24, 62 + 5 * m, "electrica" if d > 0 else "crema")
    k = (t * 0.8) % 1
    xa = 432 - 74 * math.sin(math.pi * min(1, k * 1.5)) if k < 0.67 else 432
    f = P.giro(xa - 26, 214 + 6 * math.sin(t * 9), 1, -28)
    tp.line([f(0, 0), f(70, 0)], 15, B)
    tp.line([f(0, 0), f(70, 0)], 9, (70, 150, 220))
    tp.poly([f(-14, -28), f(6, -28), f(6, 28), f(-14, 28)], fill=(226, 232, 240), outline=B, w=4)
    tp.line([f(-8, -22), f(-8, 22)], 3, (120, 130, 150))
    if 0.3 < k < 0.62:
        P.rayos(tp, 330, 210, 10, 26, 7, (222, 50, 40), t, 5)
    q = P.giro(396, 306, 1, 6 + 3 * math.sin(t * 4))
    tp.poly([q(-48, -24), q(48, -24), q(48, 24), q(-48, 24)], fill=(110, 186, 110), outline=B, w=4)
    tp.text(396, 306, "US$ 1.000.000", "arialblack", 12.4, WHITE)
    tp.line([q(-54, -32), q(54, 32)], 7, (222, 50, 40))


SPEC = P.spec(
    410, "verde", "blues", ['UN MILLÓN POR', 'AFEITARSE…', '¡Y DIJERON NO!'], 'Billy', 'no', '¡NI LOCOS!',
    fondos=[(None, 130), ('empresa', 106), ('unico', 103)],
    poses=[(None, 'señala'), ('no', 'susto'), ('Billy', 'explica'), ('empresa', 'explica'), ('unico', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Billy', 'empresa', 'UN MILLÓN A CADA UNO', 'POR LA BARBA'), ('empresa', 'unico', 'LA MARCA DICE', 'QUE NO PASÓ'), ('unico', 'Vos', 'EL ÚNICO SIN BARBA', 'SE APELLIDA BEARD')],
    preg=('Vos', '¿Te afeitarías', 'por un millón?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
