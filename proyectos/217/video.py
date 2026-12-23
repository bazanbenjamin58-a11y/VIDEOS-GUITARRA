"""217 El secreto del logo de Yamaha."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=217, nombre='El secreto del logo de Yamaha', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¡Mirá bien el logo de tu Yamaha! No son flechas: son tres diapasones, los fierritos que se usan para afinar. Representan la melodía, la armonía y el ritmo. Y el fundador empezó arreglando el órgano de una escuela, en mil ochocientos ochenta y siete. ¿Lo habías notado?')


def dibujo(tp, w, h, t, ki):
    i = int(t * 0.9) % 3
    nom = ("MELODÍA", "ARMONÍA", "RITMO")
    cols = ((255, 130, 230), (110, 220, 255), (255, 210, 90))
    P.tit(tp, w, nom[i], cols[i])
    tp.circle(240, 222, 134, outline=cols[i], w=6)
    for j in range(3):
        on = j == i
        f = P.giro(240, 222, 1, j * 120)
        d = 2.6 * math.sin(t * 60) if on else 0
        c = cols[j] if on else tuple(int(v * 0.5) for v in cols[j])
        tp.line([f(0, 22), f(0, -34)], 13, c)
        tp.line([f(-15 - d, -118), f(-15, -58), f(-12, -44), f(0, -34), f(12, -44), f(15, -58), f(15 + d, -118)], 11, c)
        tp.circle(*f(0, 26), 9, fill=c)
        if on:
            for r in (1, 2):
                u = (t * 1.6 + r / 2) % 1
                p = f(0, -118)
                tp.circle(p[0], p[1], 16 + 26 * u, outline=c + (int(230 * (1 - u)),), w=4)


SPEC = P.spec(
    217, "violeta", "pop", ['EL LOGO DE TU', 'YAMAHA', 'TIENE UN SECRETO'], 'diapasones', 'flechas', '¡NO SON FLECHAS!',
    fondos=[(None, 119), ('Representan', 87), ('fundador', 108)],
    poses=[(None, 'señala'), ('flechas', 'susto'), ('diapasones', 'explica'), ('Representan', 'festeja'), ('fundador', 'explica'), ('habias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('diapasones', 'Representan', 'SON TRES', 'DIAPASONES'), ('Representan', 'fundador', 'MELODÍA, ARMONÍA', 'Y RITMO'), ('fundador', 'habias', 'EMPEZÓ ARREGLANDO', 'UN ÓRGANO')],
    preg=('habias', '¿Lo habías', 'notado?'),
    lado='der', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
