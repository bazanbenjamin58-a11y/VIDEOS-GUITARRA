"""167 Nació hablando por teléfono."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=167, nombre='Nació hablando por teléfono', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='Este tema nació… ¡hablando por teléfono! James Hetfield, de Metallica, tenía el tubo en una mano, y con la otra tocaba las cuerdas al aire. Así empieza Nothing Else Matters: cuatro cuerdas sueltas, sin apretar nada. Probalo: sexta, tercera, segunda y primera. ¿Te salió?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CUERDAS AL AIRE", AC)
    orden = (6, 3, 2, 1)
    u = t * 1.6
    act, f = orden[int(u) % 4], u % 1
    for s in range(1, 7):
        y = 95 + (s - 1) * 44
        on = s == act
        P.vibra(tp, 90, 440, y, 13 * math.exp(-f * 2.2) if on else 0, t, 3 + s * 0.7, COLOR if on else (120, 126, 146))
        usa = s in orden
        tp.circle(52, y, 19, fill=(ROJO if on else AC) if usa else (54, 58, 74))
        tp.text(52, y, str(s), "arialblack", 24, WHITE)
    P.tit(tp, w, "6 - 3 - 2 - 1", TINTA, y=352, m=30)


SPEC = P.spec(
    167, "cian", "lofi", ['ESTE TEMA NACIÓ', 'HABLANDO POR', 'TELÉFONO'], 'James', 'telefono', '¡AL TELÉFONO!',
    fondos=[(None, 99), ('James', 82), ('Probalo', 102)],
    poses=[(None, 'señala'), ('telefono', 'susto'), ('James', 'explica'), ('empieza', 'festeja'), ('Probalo', 'explica'), ('salio', 'señala')],
    dibujo=dibujo,
    tarjetas=[('James', 'empieza', 'UNA MANO OCUPADA', 'Y LA OTRA TOCANDO'), ('empieza', 'Probalo', 'CUATRO CUERDAS', 'SIN APRETAR NADA'), ('Probalo', 'salio', '6ª, 3ª, 2ª Y 1ª', 'TODAS AL AIRE')],
    preg=('salio', '¿Te', 'salió?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
