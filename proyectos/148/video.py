"""148 La Frankenstein de 130 dólares."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=148, nombre='La Frankenstein de 130 dólares', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto='Una de las guitarras más famosas del rock costó… ¡ciento treinta dólares! La armó Eddie Van Halen. El cuerpo le salió cincuenta, porque la madera tenía un nudo, y el mástil, ochenta. La pintó él mismo, con cinta y aerosol. Le dicen Frankenstein. ¿Cuánto te salió la tuya?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "ARMADA A MANO", "arialblack", 42, AC)
    T_ = guitar(tp, 130, 195, 0.72, 90 + 2 * math.sin(t * 2), "electrica")
    for a, b, c in (((-80, 90), (-20, 20), WHITE), ((-60, 105), (60, 95), TINTA), ((40, 80), (90, 10), WHITE), ((-60, -10), (-75, -85), TINTA), ((50, -20), (52, -85), WHITE), ((-88, 40), (-40, 60), TINTA)):
        tp.line(T_([a, b]), 9, c)
    for x, l1, l2 in ((125, "CUERPO", "50"), (355, "MÁSTIL", "80")):
        tp.rect(x - 96, 290, x + 96, 362, fill=AC, r=14)
        tp.text(x, 310, l1, "arialblack", 22, WHITE)
        tp.text(x, 342, "US$ " + l2, "arialblack", 32, WHITE)


SPEC = P.spec(
    148, "rojo", "rock", ['UN ÍCONO DEL ROCK', 'POR 130', 'DÓLARES'], 'armo', 'treinta', '¡130 DÓLARES!',
    fondos=[(None, 88), ('cuerpo', 96), ('dicen', 103)],
    poses=[(None, 'señala'), ('treinta', 'susto'), ('armo', 'explica'), ('pinto', 'explica'), ('dicen', 'festeja'), ('Cuanto', 'señala')],
    dibujo=dibujo,
    tarjetas=[('armo', 'pinto', 'CUERPO: 50 DÓLARES', 'MÁSTIL: 80 DÓLARES'), ('pinto', 'dicen', 'LA PINTÓ ÉL MISMO', 'CON CINTA Y AEROSOL'), ('dicen', 'Cuanto', 'LE DICEN', 'FRANKENSTEIN')],
    preg=('Cuanto', '¿Cuánto te', 'salió la tuya?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
