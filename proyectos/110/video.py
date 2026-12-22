"""110 De Do a La menor con un dedo — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=110, nombre="De Do a La menor con un dedo", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 74),
           texto='Cambiar de Do a La menor… ¡es mover un solo dedo! El índice y el mayor se quedan quietos donde están. Solo el anular viaja a la tercera cuerda, segundo traste. Practicalo sin levantar los otros dos. ¿Vos los levantabas?')


def dibujo(tp, w, h, t, ki):
    k = P.ida_vuelta(t)
    tp.text(w / 2, 48, "DO" if k < 0.5 else "LA MENOR", "arialblack", 46, AC)
    P.diagrama(tp, [(2, 1, "1", TINTA), (4, 2, "2", TINTA), (lerp(5, 3, k), lerp(3, 2, k), "3", ROJO)], TINTA)


SPEC = P.spec(
    110, "azul", "pop", ['DE DO A LA MENOR', 'MOVÉS UN SOLO', '¡DEDO!'], 'quedan', 'dedo', '¡UNO SOLO!',
    fondos=[(None, 67), ('anular', 58)],
    poses=[(None, 'señala'), ('dedo', 'susto'), ('quedan', 'explica'), ('anular', 'explica'), ('Practicalo', 'festeja'), ('levantabas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('quedan', 'anular', 'ÍNDICE Y MAYOR', 'SE QUEDAN QUIETOS'), ('anular', 'Practicalo', 'EL ANULAR VIAJA', '3ª CUERDA, TRASTE 2'), ('Practicalo', 'levantabas', 'NO LEVANTES', 'LOS OTROS DOS')],
    preg=('levantabas', '¿Vos los', 'levantabas?'),
    lado='izq', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
