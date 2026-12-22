"""111 Mi mayor y La menor son la misma forma — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=111, nombre="Mi mayor y La menor son la misma forma", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 74),
           texto='Si sabés Mi mayor… ¡ya sabés La menor! Es exactamente la misma forma, con los mismos tres dedos. Bajás todo junto una cuerda, hacia las finitas, y listo: otro acorde. ¡Dos por el precio de uno! ¿Vos te habías dado cuenta?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t)
    tp.text(w / 2, 48, "MI MAYOR" if k < 0.5 else "LA MENOR", "arialblack", 46, AC)
    c = (205, 90, 30)
    P.diagrama(tp, [(5 - k, 2, "2", c), (4 - k, 2, "3", c), (3 - k, 1, "1", c)], TINTA)


SPEC = P.spec(
    111, "pizarra", "lofi", ['SI SABÉS MI MAYOR', 'YA SABÉS', 'LA MENOR'], 'misma', 'menor', '¡YA LO SABÉS!',
    fondos=[(None, 59), ('Bajas', 61)],
    poses=[(None, 'señala'), ('menor', 'festeja'), ('misma', 'explica'), ('Bajas', 'explica'), ('precio', 'festeja'), ('cuenta', 'señala')],
    dibujo=dibujo,
    tarjetas=[('misma', 'Bajas', 'LA MISMA FORMA', 'LOS MISMOS DEDOS'), ('Bajas', 'precio', 'BAJÁS TODO', 'UNA CUERDA'), ('precio', 'cuenta', '2 ACORDES', 'POR EL PRECIO DE 1')],
    preg=('cuenta', '¿Te habías', 'dado cuenta?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
