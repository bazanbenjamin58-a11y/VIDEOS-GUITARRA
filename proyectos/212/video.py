"""212 La guitarra sin cabeza."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=212, nombre='La guitarra sin cabeza', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 58),
           texto='¿Dónde está la cabeza de esta guitarra? ¡No tiene! Ned Steinberger sacó las clavijas de arriba, y las pasó a la otra punta. Primero hizo un bajo, y después llegó la guitarra. Pesa menos, no se te cae para adelante, y es más corta. ¿La tocarías o te parece rara?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SIN CABEZA", AC)
    y = 215 + 5 * math.sin(t * 2)
    tp.rect(52, y - 13, 300, y + 13, fill=(60, 64, 84), outline=(20, 22, 30), w=4)
    for i in range(12):
        tp.line([(66 + i * 19, y - 12), (66 + i * 19, y + 12)], 3, (190, 196, 214))
    tp.rect(44, y - 16, 58, y + 16, fill=(230, 232, 240), r=3)
    tp.rect(285, y - 58, 428, y + 58, fill=(40, 44, 60), outline=AC, w=5, r=10)
    for x in (322, 362):
        tp.rect(x - 9, y - 32, x + 9, y + 32, fill=(18, 20, 28), r=4)
    tp.rect(388, y - 30, 414, y + 30, fill=(200, 206, 222), r=4)
    for i in range(6):
        yy = y - 10 + i * 4
        tp.line([(52, yy), (400, yy)], 1.6, (235, 238, 250))
        q = t * 3 + i
        tp.circle(434, y - 25 + i * 10, 6, fill=COLOR if int(q) % 6 == i else (150, 156, 176))
    k = (t * 0.6) % 1
    for s in (-1, 1):
        tp.poly([(22 + s * 10, y - 62), (22, y - 42), (22 - s * 10, y - 62)], fill=(255, 80, 90))
    tp.text(52, y - 86, "¿?", "arialblack", 44, (255, 80, 90))
    tp.text(392, y + 92, "CLAVIJAS", "arialblack", 24, COLOR)
    tp.line([(420, y + 76), (434, y + 40)], 5, COLOR)


SPEC = P.spec(
    212, "cian", "rock", ['¿DÓNDE ESTÁ', 'LA CABEZA DE', 'ESTA GUITARRA?'], 'Ned', 'tiene', '¡SIN CABEZA!',
    fondos=[(None, 86), ('Ned', 78), ('Pesa', 119)],
    poses=[(None, 'señala'), ('tiene', 'susto'), ('Ned', 'explica'), ('bajo', 'explica'), ('Pesa', 'festeja'), ('tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ned', 'Primero', 'LAS CLAVIJAS', 'EN LA OTRA PUNTA'), ('Primero', 'Pesa', 'PRIMERO UN BAJO,', 'DESPUÉS LA GUITARRA'), ('Pesa', 'tocarias', 'MÁS LIVIANA', 'Y MÁS CORTA')],
    preg=('tocarias', '¿La tocarías o', 'te parece rara?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
