"""341 El tubito que hace hablar a la guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=341, nombre='El tubito que hace hablar a la guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto="¡A Jon Bon Jovi no le gustaba Livin' on a Prayer! La primera versión le parecía floja, y casi la deja afuera. Richie Sambora lo convenció de insistir. Cambiaron el bajo, y sumaron un tubito que va a la boca, y hace hablar a la guitarra. ¡Fue número uno! ¿Hacés el guau guau?")


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TALK BOX", AC)
    guitar(tp, 96, 272, 0.36, -14 + 3 * math.sin(t * 5), "electrica")
    tp.rect(182, 270, 288, 346, fill=(60, 66, 84), outline=WHITE, w=5, r=10)
    tp.circle(235, 308, 24, fill=(24, 28, 38), outline=(150, 160, 184), w=4)
    tp.circle(235, 308, 9 + 4 * abs(math.sin(t * 9)), fill=AC)
    tp.line([(124, 306), (150, 332), (182, 326)], 6, (230, 90, 70))
    p0, p1, p2, p3 = (262, 272), (246, 96), (300, 262), (354, 232)

    def bez(u):
        a = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        return tuple(a[0] * p0[i] + a[1] * p1[i] + a[2] * p2[i] + a[3] * p3[i] for i in (0, 1))
    m = abs(math.sin(t * 6))
    cx, cy = 376, 204
    tp.circle(cx, cy, 62, fill=(238, 194, 158), outline=(12, 14, 20), w=5)
    tp.poly([(cx + 64 * math.cos(q), cy + 64 * math.sin(q)) for q in [math.pi * 1.0 + i * math.pi * 1.1 / 14 for i in range(15)]] + [(cx + 30, cy - 18), (cx + 6, cy - 34), (cx - 30, cy - 24)], fill=(120, 74, 36))
    for d in (-20, 16):
        tp.circle(cx + d, cy - 6, 6, fill=(12, 14, 20))
    tp.ellipse(cx - 34, cy + 26 - 5 - 15 * m, cx + 2, cy + 26 + 5 + 15 * m, fill=(110, 24, 40), outline=(12, 14, 20), w=3)
    pts = [bez(i / 30) for i in range(31)]
    tp.line(pts, 19, (150, 210, 226))
    tp.line(pts, 12, (30, 52, 66))
    for j in range(4):
        u = (t * 0.7 + j / 4) % 1
        tp.circle(*bez(u), 6.5, fill=(255, 210, 90))
    tp.text(376, 312, "GUAU" if m > 0.5 else "GÜIU", "arialblack", 34 + 8 * m, (255, 210, 90))


SPEC = P.spec(
    341, "cian", "rock", ['A BON JOVI NO LE', 'GUSTABA SU TEMA', 'MÁS FAMOSO'], 'La primera', 'gustaba', '¿EN SERIO?',
    fondos=[(None, 103), ('Richie', 96), ('sumaron', 91)],
    poses=[(None, 'señala'), ('gustaba', 'susto'), ('La primera', 'explica'), ('Richie', 'explica'), ('Fue numero', 'festeja'), ('Haces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La primera', 'Richie', 'CASI LA', 'DEJA AFUERA'), ('Richie', 'sumaron', 'SAMBORA INSISTIÓ', 'Y CAMBIÓ EL BAJO'), ('sumaron', 'Haces', 'EL TALK BOX:', 'UN TUBITO EN LA BOCA')],
    preg=('Haces', '¿Hacés el', 'guau guau?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
