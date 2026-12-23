"""152 Cambiá de nota sin levantar el dedo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=152, nombre='Cambiá de nota sin levantar el dedo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto='Cambiá de nota… ¡sin levantar el dedo! Se llama slide. Tocás el traste cinco y, mientras suena, deslizás hasta el siete sin aflojar. Si la nota se muere en el camino, es que soltaste. Mirá el traste de llegada, no el dedo. ¿Llegás justo o te pasás?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t, 0.6, 0.4)
    tp.text(w / 2, 46, "SLIDE", "arialblack", 46, AC)
    P.mastil(tp, w, [], TINTA, primero=4, trastes=5)
    dx = (w - 70) / 5
    y = 105 + 2 * 36
    xa, xb = 45 + 1.5 * dx, 45 + 3.5 * dx
    x = lerp(xa, xb, k)
    tp.line([(xa, y), (x, y)], 12, (255, 190, 90))
    for j in range(3):
        tp.circle(lerp(xa, x, j / 3), y, 9 + j * 3, fill=(255, 190, 90))
    tp.circle(x, y, 23, fill=(210, 45, 45), outline=WHITE, w=4)
    tp.text(w / 2, 352, "UN GOLPE, DOS NOTAS", "arialblack", 28, TINTA)


SPEC = P.spec(
    152, "rojo", "rock", ['CAMBIÁ DE NOTA', 'SIN LEVANTAR', 'EL DEDO'], 'llama', 'levantar', '¡SLIDE!',
    fondos=[(None, 84), ('Tocas', 87), ('Mira', 89)],
    poses=[(None, 'señala'), ('levantar', 'festeja'), ('Tocas', 'explica'), ('muere', 'susto'), ('Mira', 'explica'), ('Llegas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tocas', 'muere', 'DEL TRASTE 5 AL 7', 'SIN AFLOJAR'), ('muere', 'Mira', '¿SE MUERE LA NOTA?', 'NO SUELTES'), ('Mira', 'Llegas', 'MIRÁ EL TRASTE', 'DE LLEGADA')],
    preg=('Llegas', '¿Llegás justo', 'o te pasás?'),
    lado='der', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
