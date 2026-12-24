"""116 Cómo leer cualquier acorde — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=116, nombre="Cómo leer cualquier acorde", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 74),
           texto='Este dibujito te enseña… ¡cualquier acorde! Las líneas paradas son las cuerdas, las acostadas son los trastes, y los puntos, tus dedos. La equis es una cuerda que no se toca. El circulito, una cuerda al aire. ¿Vos ya los leías?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 36, "RE MAYOR", "arialblack", 38, AC)
    late = 1 if t < TT["p"] - 0.2 else 0
    a = []
    if t > TT["e"] - 0.1 or late:
        a += [(6, "X", ROJO), (5, "X", ROJO)]
    if t > TT["c"] - 0.1 or late:
        a += [(4, "O", VERDE)]
    c = ROJO if TT["p"] < t < TT["e"] - 0.2 else AC
    P.diagrama(tp, [(3, 2, "1", c), (2, 3, "3", c), (1, 2, "2", c)], TINTA, y0=125, arriba=a)
    if TT["e"] < t < TT["c"]:
        tp.rect(108, 82, 198, 118, outline=ROJO, w=5, r=10)
    if t < TT["p"]:
        i = int(t * 5) % 6
        tp.line([(130 + i * 44, 125), (130 + i * 44, 357)], 9, COLOR)


SPEC = P.spec(
    116, "azul", "pop", ['CON ESTE DIBUJO', 'LEÉS CUALQUIER', 'ACORDE'], 'paradas', 'cualquier', '¡CUALQUIERA!',
    fondos=[(None, 107), ('puntos', 99)],
    poses=[(None, 'señala'), ('cualquier', 'festeja'), ('paradas', 'explica'), ('puntos', 'explica'), ('equis', 'encoge'), ('leias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('paradas', 'puntos', 'PARADAS: CUERDAS', 'ACOSTADAS: TRASTES'), ('puntos', 'equis', 'LOS PUNTOS', 'SON TUS DEDOS'), ('equis', 'leias', 'X = NO SE TOCA', 'O = AL AIRE')],
    preg=('leias', '¿Vos ya', 'los leías?'),
    lado='izq', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'puntos', 'e': 'equis', 'c': 'circulito'})
