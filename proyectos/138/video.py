"""138 Dos notas con un golpe de púa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=138, nombre='Dos notas con un golpe de púa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 68),
           texto='Dos notas… ¡con un solo golpe de púa! Se llama hammer-on. Tocás el traste cinco y, mientras suena, dejás caer otro dedo en el siete, como un martillito. Fuerte y pegado al traste. ¿Te sale, o se te apaga la nota?')


def dibujo(tp, w, h, t, ki):
    u = t % 1.8
    golpe = u > 0.8
    tp.text(w / 2, 46, "¡PUM!" if golpe and u < 1.3 else "HAMMER-ON", "arialblack", 44, AC)
    pts = [(3, 5, "1", (210, 45, 45))]
    if golpe:
        pts.append((3, 7, "3", (210, 45, 45)))
    P.mastil(tp, w, pts, TINTA, primero=4, trastes=5)
    dx = (w - 25 - 45) / 5
    if 0.8 < u < 1.3:
        x = 45 + 3.5 * dx
        tp.circle(x, 105 + 2 * 36, 24 + 60 * (u - 0.8), outline=(255, 170, 60), w=6)
    tp.text(w / 2, 354, "PÚA: 1    NOTAS: " + ("2" if golpe else "1"), "arialblack", 28, TINTA)


SPEC = P.spec(
    138, "rojo", "rock", ['DOS NOTAS CON', 'UN SOLO GOLPE', 'DE PÚA'], 'llama', 'pua', '¡HAMMER-ON!',
    fondos=[(None, 87), ('Tocas', 99), ('Fuerte', 140)],
    poses=[(None, 'señala'), ('pua', 'festeja'), ('Tocas', 'explica'), ('Fuerte', 'explica'), ('sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tocas', 'dejas', 'TOCÁ EL TRASTE 5', 'CON EL ÍNDICE'), ('dejas', 'Fuerte', 'DEJÁ CAER EL ANULAR', 'EN EL TRASTE 7'), ('Fuerte', 'sale', 'FUERTE Y PEGADO', 'AL TRASTE')],
    preg=('sale', '¿Te sale, o se', 'te apaga la nota?'),
    lado='der', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
