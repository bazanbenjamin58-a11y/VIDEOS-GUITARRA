"""267 La memoria que más resiste."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=267, nombre='La memoria que más resiste', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 56),
           texto='¡Puede olvidarse de un nombre, y acordarse de una canción entera! En el Alzheimer, la zona del cerebro que guarda la música conocida es de las últimas en dañarse. Lo vieron investigadores en dos mil quince. Por eso, a veces, una canción trae de vuelta a alguien. ¿Qué tema no vas a olvidar nunca?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LO QUE QUEDA", AC)
    u = (t * 0.24) % 1
    for j, (s, x, y, a) in enumerate((("NOMBRES", 116, 120, -5), ("FECHAS", 356, 128, 5), ("LUGARES", 120, 318, 4), ("CARAS", 368, 312, -5))):
        k = min(1, max(0, (u - 0.1 - j * 0.16) * 5))
        c = P.lerp3(TINTA, (232, 236, 244), k)
        f = P.giro(x, y, 1, a)
        tp.poly([f(-78, -25), f(78, -25), f(78, 25), f(-78, 25)], fill=P.lerp3((214, 226, 250), (250, 251, 254), k), outline=P.lerp3(TINTA, (222, 228, 238), k), w=4)
        tp.text(x, y, s, "arialblack", 25, c)
    z = 1 + 0.06 * math.sin(t * 6)
    P.rayos(tp, 240, 218, 66 * z, 84 * z, 14, (255, 200, 70), t, 6)
    P.corazon(tp, 240, 212, 50 * z, (230, 60, 80))
    P.nota(tp, 230, 228, 0.9 * z, WHITE)


SPEC = P.spec(
    267, "azul", "vals", ['SE OLVIDA DE TODO', 'MENOS DE LAS', 'CANCIONES'], 'Alzheimer', 'entera', '¡LA CANCIÓN QUEDA!',
    fondos=[(None, 90), ('investigadores', 111), ('Por eso', 85)],
    poses=[(None, 'señala'), ('entera', 'festeja'), ('Alzheimer', 'explica'), ('investigadores', 'explica'), ('trae', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Alzheimer', 'investigadores', 'LA MÚSICA ES DE LO', 'ÚLTIMO QUE SE BORRA'), ('investigadores', 'Por eso', 'UN ESTUDIO', 'DE 2015'), ('Por eso', 'Que tema', 'UNA CANCIÓN TRAE', 'DE VUELTA A ALGUIEN')],
    preg=('Que tema', '¿Qué tema no vas', 'a olvidar nunca?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
