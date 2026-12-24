"""227 El profe de los mejores."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=227, nombre='El profe de los mejores', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 58),
           texto='¡Un solo profe les enseñó a todos estos! A Steve Vai, a Kirk Hammett, el de Metallica, y al guitarrista de Testament. El profe era Joe Satriani, que daba clases en un local de música. Después, él también se hizo famoso. Un buen profe te ahorra años. ¿Vos tenés, o aprendés solo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SATRIANI", COLOR)
    i = P.fase(t, TT, ("b", "c"), 0.9)
    xs = (92, 240, 388)
    tp.line([(240, 76), (240, 100)], 6, TIZA)
    for j, (x, a, b) in enumerate(zip(xs, ("VAI", "HAMMETT", "SKOLNICK"), ("Solista", "Metallica", "Testament"))):
        on = i == j
        c = COLOR if on else TIZA
        tp.line([(240, 100), (x, 100), (x, 132)], 6 if on else 4, c)
        tp.poly([(x - 9, 130), (x + 9, 130), (x, 144)], fill=c)
        z = 1.08 if on else 0.94
        guitar(tp, x, 262, 0.235 * z, 8 * math.sin(t * 5) if on else 0, ("electrica", "crema", "electrica")[j])
        tp.text(x, 312, a, "arialblack", (26 if len(a) < 5 else 23) * z, c)
        tp.text(x, 340, b, "arialblack", 18, c)
        if on:
            P.notas(tp, t, x - 50, x + 50, 240, 150, 2, COLOR, 0.7)


SPEC = P.spec(
    227, "pizarra", "rock", ['UN SOLO PROFE', 'LES ENSEÑÓ A', 'TODOS ESTOS'], 'Steve', 'todos', '¡UN SOLO PROFE!',
    fondos=[(None, 96), ('profe era', 87), ('famoso', 128)],
    poses=[(None, 'señala'), ('todos', 'susto'), ('Steve', 'explica'), ('profe era', 'festeja'), ('famoso', 'explica'), ('aprendes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Steve', 'profe era', 'VAI, HAMMETT', 'Y SKOLNICK'), ('profe era', 'famoso', 'EL PROFE ERA', 'JOE SATRIANI'), ('famoso', 'aprendes', 'UN BUEN PROFE', 'TE AHORRA AÑOS')],
    preg=('aprendes', '¿Tenés profe o', 'aprendés solo?'),
    lado='der', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Kirk', 'c': 'Testament'})
