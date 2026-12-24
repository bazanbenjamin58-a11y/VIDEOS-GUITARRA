"""144 La guitarra que salió de una chimenea."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=144, nombre='La guitarra que salió de una chimenea', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto='La guitarra de Brian May… ¡salió de una chimenea! De adolescente la armó con su papá. El mástil es de la madera de una chimenea vieja, y la palanca usa resortes de moto y una aguja de tejer de su mamá. ¡Con esa guitarra tocó en Queen! ¿Vos te armarías una?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "HECHA EN CASA", "arialblack", 42, AC)
    guitar(tp, 130, 225, 0.62, 90 + 2 * math.sin(t * 2), "electrica")
    y = 335
    tp.text(84, y, "MADERA", "arialblack", 24, TINTA)
    tp.rect(40, 292, 128, 314, fill=(150, 92, 54), outline=TINTA, w=3, r=4)
    x = 240
    c = 5 * math.sin(t * 9)
    tp.line([(x - 40 + i * 10, 303 + (12 if i % 2 else -12)) for i in range(9)], 5, (130, 136, 150))
    tp.text(x, y, "RESORTE", "arialblack", 24, TINTA)
    tp.line([(356, 314), (438, 292)], 7, (90, 150, 210))
    tp.circle(438, 292, 9, fill=(225, 45, 55))
    tp.text(400, y, "AGUJA", "arialblack", 24, TINTA)


SPEC = P.spec(
    144, "rojo", "rock", ['SU GUITARRA', 'SALIÓ DE UNA', 'CHIMENEA'], 'adolescente', 'chimenea', '¡UNA CHIMENEA!',
    fondos=[(None, 101), ('palanca', 96), ('Queen', 103)],
    poses=[(None, 'señala'), ('chimenea', 'susto'), ('adolescente', 'explica'), ('palanca', 'explica'), ('Queen', 'festeja'), ('armarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('adolescente', 'palanca', 'LA ARMÓ CON SU PAPÁ', 'MADERA DE CHIMENEA'), ('palanca', 'Queen', 'RESORTES DE MOTO', 'Y AGUJA DE TEJER'), ('Queen', 'armarias', 'CON ESA GUITARRA', 'TOCÓ EN QUEEN')],
    preg=('armarias', '¿Vos te', 'armarías una?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
