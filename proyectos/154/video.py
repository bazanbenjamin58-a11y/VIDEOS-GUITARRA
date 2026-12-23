"""154 El truco del metrónomo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=154, nombre='El truco del metrónomo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='Este truco te arregla el ritmo: ¡usá la mitad de los clics! Poné el metrónomo lento, y pensá que cada clic es el dos y el cuatro, como las palmas. El uno y el tres los ponés vos. Al principio cuesta; después, tocás con otro groove. ¿Vos practicás con metrónomo?')


def dibujo(tp, w, h, t, ki):
    u = t * 1.7
    k = int(u) % 4
    f = u % 1
    tp.text(w / 2, 46, "¡CLIC!" if k in (1, 3) else "VOS", "arialblack", 46, AC)
    for i in range(4):
        x = 78 + i * 108
        clic = i in (1, 3)
        on = i == k
        r = 46 + (10 * math.exp(-f * 4) if on else 0)
        tp.circle(x, 180, r, fill=(AC if clic else ROJO) if on else (54, 58, 74), outline=AC if clic else (120, 126, 146), w=5)
        tp.text(x, 180, str(i + 1), "arialblack", 48, WHITE)
        tp.text(x, 262, "CLIC" if clic else "VOS", "arialblack", 26, AC if clic else TINTA)
    tp.text(w / 2, 330, "COMO LAS PALMAS", "arialblack", 32, TINTA)


SPEC = P.spec(
    154, "cian", "lofi", ['ESTE TRUCO', 'TE ARREGLA', 'EL RITMO'], 'Pone', 'mitad', '¡LA MITAD!',
    fondos=[(None, 87), ('Pone', 86), ('principio', 91)],
    poses=[(None, 'señala'), ('mitad', 'susto'), ('Pone', 'explica'), ('principio', 'festeja'), ('practicas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pone', 'uno', 'CADA CLIC ES', 'EL 2 Y EL 4'), ('uno', 'principio', 'EL 1 Y EL 3', 'LOS PONÉS VOS'), ('principio', 'practicas', 'CUESTA AL PRINCIPIO', 'DESPUÉS HAY GROOVE')],
    preg=('practicas', '¿Practicás con', 'metrónomo?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
