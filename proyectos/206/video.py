"""206 La cuerda que siempre se corta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=206, nombre='La cuerda que siempre se corta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 56),
           texto='¿Se te corta siempre la misma cuerda? ¡No es mala suerte! Mirá en qué parte se cortó. Si fue en el puente, hay un filo: suavizalo con lija bien finita. Si fue arriba, en la clavija, quedó mal enrollada: dos o tres vueltas prolijas. ¿A vos cuál se te corta?')


def dibujo(tp, w, h, t, ki):
    u = t % 3
    P.tit(tp, w, "¡CLAC!" if 1.2 < u < 1.8 else "¿DÓNDE SE CORTÓ?", ROJO if 1.2 < u < 1.8 else AC)
    met = (196, 202, 214)
    tp.rect(30, 268, 200, 345, fill=(214, 150, 80), outline=TINTA, w=5, r=8)
    tp.rect(90, 225, 140, 270, fill=met, outline=TINTA, w=5, r=4)
    tp.rect(290, 268, 450, 345, fill=(110, 66, 38), outline=TINTA, w=5, r=8)
    tp.rect(352, 170, 388, 270, fill=met, outline=TINTA, w=5, r=6)
    for i in range(3):
        tp.line([(350, 238 - i * 13), (390, 232 - i * 13)], 6, (170, 120, 40))
    if u < 1.2:
        P.vibra(tp, 115, 352, 222, 3 + 6 * u, t, 5, (170, 120, 40))
    else:
        q = min(1, (u - 1.2) * 3)
        tp.line([(115, 222), (150 + 10 * q, 200 - 60 * q), (128 + 60 * q, 150 - 40 * q), (170 + 20 * q, 120)], 5, (170, 120, 40))
        tp.line([(352, 222), (310 - 10 * q, 190 - 40 * q), (322 - 50 * q, 160 - 30 * q)], 5, (170, 120, 40))
        P.rayos(tp, 115, 222, 20, 38, 9, (255, 80, 60), t, 5)
    tp.text(115, 308, "PUENTE", "arialblack", 26, TINTA)
    tp.text(370, 308, "CLAVIJA", "arialblack", 26, WHITE)


SPEC = P.spec(
    206, "azul", "blues", ['¿SE CORTA SIEMPRE', 'LA MISMA', 'CUERDA?'], 'Mira', 'suerte', '¡HAY UN MOTIVO!',
    fondos=[(None, 80), ('Mira', 96), ('clavija', 88)],
    poses=[(None, 'señala'), ('suerte', 'susto'), ('Mira', 'explica'), ('filo', 'explica'), ('vueltas', 'festeja'), ('cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Mira', 'filo', 'MIRÁ DÓNDE', 'SE CORTÓ'), ('filo', 'arriba', 'EN EL PUENTE:', 'HAY UN FILO'), ('arriba', 'cual', 'EN LA CLAVIJA:', '2 O 3 VUELTAS')],
    preg=('cual', '¿Cuál se te', 'corta a vos?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
