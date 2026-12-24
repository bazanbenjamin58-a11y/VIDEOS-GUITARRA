"""115 Leé una tablatura en 15 segundos — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=115, nombre="Leé una tablatura en 15 segundos", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 74),
           texto='Las tablaturas se leen… ¡en quince segundos! Son seis líneas: seis cuerdas. La de abajo es la más gruesa. El número te dice qué traste apretar, y el cero es la cuerda al aire. Se lee de izquierda a derecha. ¿Vos usás tablatura?')


def dibujo(tp, w, h, t, ki):
    notas = ((0, 6), (3, 6), (0, 5), (2, 5), (0, 4), (2, 4))
    paso = int(t * 2.2) % 7
    tp.text(w / 2, 42, "TABLATURA", "arialblack", 40, AC)
    for i, n in enumerate(("Mi", "Si", "Sol", "Re", "La", "Mi")):
        y = 100 + i * 44
        tp.text(48, y, n, "arialblack", 24, TINTA)
        tp.line([(85, y), (w - 25, y)], 2 + i * 0.7, (190, 180, 210))
    for j, (f, s) in enumerate(notas):
        x, y = 120 + j * 60, 100 + (s - 1) * 44
        on = paso == j
        tp.circle(x, y, 24 if on else 19, fill=AC if on else CARD)
        tp.text(x, y, str(f), "arialblack", 34 if on else 28, OSCURO if on else TINTA)


SPEC = P.spec(
    115, "violeta", "lofi", ['LEÉ UNA TABLATURA', 'EN 15 SEGUNDOS', 'SIN PARTITURA'], 'lineas', 'quince', '¡15 SEGUNDOS!',
    fondos=[(None, 104), ('numero', 141)],
    poses=[(None, 'señala'), ('quince', 'festeja'), ('lineas', 'explica'), ('numero', 'explica'), ('izquierda', 'señala_arriba'), ('usas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('lineas', 'numero', '6 LÍNEAS = 6 CUERDAS', 'ABAJO, LA MÁS GRUESA'), ('numero', 'izquierda', 'EL NÚMERO = TRASTE', '0 = CUERDA AL AIRE'), ('izquierda', 'usas', 'SE LEE', 'DE IZQUIERDA A DERECHA')],
    preg=('usas', '¿Tablatura', 'o partitura?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
