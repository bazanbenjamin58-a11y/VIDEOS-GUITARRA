"""381 Cuánto aguanta tu oído."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=381, nombre='Cuánto aguanta tu oído', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡Un ensayo a todo volumen te puede dañar el oído en quince minutos! A ochenta y cinco decibeles, aguanta ocho horas. Pero cada tres decibeles más, ¡el tiempo se corta a la mitad! A cien, ya son quince minutos. Unos tapones baratos lo solucionan. ¿Te quedaron zumbando los oídos alguna vez?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿CUÁNTO AGUANTA?", AC, m=40)
    n = int(t * 1.2) % 6 if not TT else 5 if t < TT["b"] or t >= TT["d"] else 0 if t < TT["c"] else min(4, 1 + int(4 * (t - TT["c"]) / (TT["d"] - TT["c"])))
    f = (t * 1.2) % 1
    for i, (d, h, s) in enumerate(((85, 480, "8 HORAS"), (88, 240, "4 HORAS"), (91, 120, "2 HORAS"), (94, 60, "1 HORA"), (97, 30, "30 MIN"), (100, 15, "15 MIN"))):
        y = 92 + i * 44
        on = i == n
        c = P.lerp3((80, 190, 90), (230, 50, 50), i / 5)
        L = 34 + 176 * (h / 480) ** 0.62
        tp.rect(40, y, 136, y + 36, fill=c if on else P.lerp3(c, WHITE, 0.45), outline=TINTA, w=4 if on else 3, r=7)
        tp.text(88, y + 18, "%d dB" % d, "arialblack", 21, WHITE if on else TINTA)
        tp.rect(146, y + 3, 146 + L, y + 33, fill=c if on else P.lerp3(c, WHITE, 0.45), outline=TINTA, w=3, r=6)
        tp.text(146 + L + 56, y + 18, s, "arialblack", 20 if on else 17, TINTA)
    a = 3 + 1.2 * n
    x = 416 + a * math.sin(t * 46) * 0.6
    y = 296 - 0 * n
    tp.poly(P.suave([(x - 22, y - 46), (x + 8, y - 60), (x + 30, y - 30), (x + 24, y + 4), (x + 8, y + 24), (x + 2, y + 46), (x - 18, y + 48), (x - 24, y + 20)]), fill=(240, 196, 160), outline=TINTA, w=4)
    tp.line([(x - 8, y - 34), (x + 8, y - 38), (x + 14, y - 18), (x + 4, y - 2), (x - 4, y + 14)], 5, (200, 140, 104))


SPEC = P.spec(
    381, "naranja", "rock", ['TU OÍDO AGUANTA', 'SOLO QUINCE', 'MINUTOS'], 'A ochenta', 'oido', '¡OJO!',
    fondos=[(None, 96), ('Pero cada', 103), ('Unos tapones', 87)],
    poses=[(None, 'señala'), ('oido', 'susto'), ('A ochenta', 'explica'), ('Pero cada', 'explica'), ('Unos tapones', 'festeja'), ('Te quedaron', 'señala')],
    dibujo=dibujo,
    tarjetas=[('A ochenta', 'Pero cada', '85 DECIBELES:', '8 HORAS'), ('Pero cada', 'A cien', '+3 DECIBELES:', 'LA MITAD'), ('A cien', 'Te quedaron', '100 DECIBELES:', '15 MINUTOS')],
    preg=('Te quedaron', '¿Te zumbaron', 'los oídos?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'ochenta y cinco', 'c': 'cada tres', 'd': 'A cien'})
