"""166 El inventor que no sabía tocar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=166, nombre='El inventor que no sabía tocar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='El que inventó la guitarra Stratocaster… ¡no sabía tocarla! Leo Fender arreglaba radios, y lo que tocaba era el saxo. Entonces les daba los prototipos a los músicos de la zona, y anotaba cada queja. Así, escuchando, nació una leyenda. ¿Vos qué le cambiarías a tu guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL PLANO", AC)
    tp.rect(40, 85, 440, 345, fill=(28, 78, 160), outline=TINTA, w=5, r=8)
    for i in range(1, 10):
        tp.line([(40 + i * 40, 88), (40 + i * 40, 342)], 1, (90, 140, 215))
    for i in range(1, 7):
        tp.line([(43, 85 + i * 38), (437, 85 + i * 38)], 1, (90, 140, 215))
    guitar(tp, 150, 208, 0.57, 90, "crema")
    k = (t * 0.5) % 1
    x = 80 + 320 * k
    tp.line([(80, 318), (x, 318)], 5, (255, 220, 90))
    tp.line([(x, 318), (x + 26, 284)], 11, (250, 180, 60))
    for a in (80, 400):
        tp.line([(a, 304), (a, 332)], 4, (255, 255, 255))


SPEC = P.spec(
    166, "azul", "rock", ['LA INVENTÓ', 'Y NO SABÍA', 'TOCARLA'], 'Leo', 'sabia', '¡NO TOCABA!',
    fondos=[(None, 88), ('Leo', 96), ('leyenda', 103)],
    poses=[(None, 'señala'), ('sabia', 'susto'), ('Leo', 'explica'), ('daba', 'explica'), ('leyenda', 'festeja'), ('cambiarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Leo', 'daba', 'ARREGLABA RADIOS', 'Y TOCABA EL SAXO'), ('daba', 'escuchando', 'LA PROBABAN', 'LOS MÚSICOS'), ('escuchando', 'cambiarias', 'ANOTABA CADA QUEJA', 'Y LA MEJORABA')],
    preg=('cambiarias', '¿Vos qué le', 'cambiarías?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
