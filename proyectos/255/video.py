"""255 El mundial de guitarra sin guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=255, nombre='El mundial de guitarra sin guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 62),
           texto='¡Hay un mundial de guitarra sin guitarra! Es en Finlandia, desde mil novecientos noventa y seis. Tocan en el aire, y un jurado les pone puntaje. ¿El premio? ¡Una guitarra de verdad! Dicen que el que toca en el aire no puede agarrar un arma. ¿Te anotás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "AIR GUITAR", COLOR)
    b = 8 * abs(math.sin(t * 6))
    x, y = 166, 350 - b
    P.rayos(tp, x, 226, 128, 146, 14, (90, 130, 60), t, 6)
    q = 22 * math.sin(t * 12)
    pi, ro, pa, bo = (236, 188, 150), (230, 60, 70), (50, 70, 130), (20, 22, 26)
    for d, a in ((-1, 30), (1, 34)):
        tp.line([(x, y - 74), (x + d * a, y - 38), (x + d * a * 1.3, y)], 21, WHITE)
        tp.line([(x, y - 74), (x + d * a, y - 38), (x + d * a * 1.3, y)], 15, pa)
    tp.rect(x - 26, y - 146, x + 26, y - 66, fill=ro, outline=WHITE, w=4, r=13)
    for i in range(16):
        a0 = i * 22.5
        tp.arc(x + 4, y - 88, 34, a0, a0 + 12, 4, COLOR)
        tp.arc(x + 36, y - 108, 24, a0, a0 + 14, 4, COLOR)
    f = P.giro(x + 50, y - 118, 1, 62)
    for i in range(7):
        for d in (-7, 7):
            tp.line([f(d, -8 - i * 17), f(d, -17 - i * 17)], 4, COLOR)
    tp.line([(x - 22, y - 132), (x - 44, y - 104), (x + 2 + q * 0.2, y - 86 + q)], 14, pi)
    tp.circle(x + 2 + q * 0.2, y - 86 + q, 9, fill=pi)
    tp.line([(x + 22, y - 132), (x + 62, y - 122), (x + 112 + 8 * math.sin(t * 4), y - 162)], 14, pi)
    tp.circle(x + 112 + 8 * math.sin(t * 4), y - 162, 9, fill=pi)
    h_ = 7 * math.sin(t * 6)
    for i in range(7):
        tp.line([(x - 20 + i * 6, y - 186), (x - 40 + i * 7 - h_ * 2, y - 152 + (i % 2) * 8)], 9, (120, 70, 30))
    tp.circle(x + h_, y - 172, 25, fill=pi, outline=WHITE, w=3)
    tp.poly([(x + h_ + 26 * math.cos(a), y - 176 + 25 * math.sin(a)) for a in [math.pi + i * math.pi / 12 for i in range(13)]], fill=(120, 70, 30))
    tp.line([(x + h_ - 13, y - 170), (x + h_ - 5, y - 170)], 4, bo)
    tp.line([(x + h_ + 5, y - 170), (x + h_ + 13, y - 170)], 4, bo)
    tp.ellipse(x + h_ - 7, y - 163, x + h_ + 7, y - 152, fill=(120, 24, 34))
    u = (t * 0.5) % 1.5
    for i, s in enumerate(("5.9", "6.0", "5.8")):
        z = smooth(min(1, max(0, (u - 0.12 - i * 0.16) * 6)))
        if z > 0.05:
            a = 392
            c = 128 + i * 84
            tp.line([(a, c), (a, c + 38 * z)], 8, (190, 150, 90))
            tp.rect(a - 46 * z, c - 31 * z, a + 46 * z, c + 31 * z, fill=WHITE, outline=COLOR, w=5, r=8)
            tp.text(a, c, s, "arialblack", 34 * z + 1, (30, 40, 34))


SPEC = P.spec(
    255, "lima", "rock", ['HAY UN MUNDIAL', 'DE GUITARRA', 'SIN GUITARRA'], 'Finlandia', 'sin guitarra', '¡EN EL AIRE!',
    fondos=[(None, 103), ('Finlandia', 101), ('premio', 128)],
    poses=[(None, 'señala'), ('sin guitarra', 'susto'), ('Finlandia', 'explica'), ('jurado', 'explica'), ('premio', 'festeja'), ('anotas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Finlandia', 'premio', 'FINLANDIA,', 'DESDE 1996'), ('premio', 'Dicen', 'EL PREMIO: UNA', 'GUITARRA DE VERDAD'), ('Dicen', 'anotas', 'EL LEMA', 'ES LA PAZ')],
    preg=('anotas', '¿Te', 'anotás?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
