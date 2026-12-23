"""174 El riff que habla de un incendio."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=174, nombre='El riff que habla de un incendio', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='Este riff lo aprende todo el mundo… ¡y habla de un incendio real! Deep Purple iba a grabar en un casino de Suiza. Pero en un show, alguien del público tiró una bengala, y se quemó todo. El humo sobre el lago les dio el título: Smoke on the Water. ¿Lo tocás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MONTREUX, 1971", AC)
    tp.rect(35, 85, 445, 345, fill=(40, 34, 60), r=10)
    for j in range(9):
        u = (t * 0.25 + j / 9) % 1
        tp.circle(215 + 60 * math.sin(j * 2.1) + 110 * u, 200 - 95 * u, 16 + 26 * u, fill=(118 - int(40 * u), 108 - int(36 * u), 128 - int(36 * u)))
    tp.poly([(110, 268), (110, 190), (215, 150), (320, 190), (320, 268)], fill=(90, 50, 50), outline=(30, 20, 30), w=4)
    for i in range(4):
        tp.rect(128 + i * 48, 208, 156 + i * 48, 244, fill=(255, 190, 70))
    for i in range(7):
        h = 34 + 22 * math.sin(t * 11 + i * 1.9)
        x = 124 + i * 30
        tp.poly([(x - 17, 190), (x + 4 * math.sin(t * 9 + i), 190 - h), (x + 17, 190)], fill=(255, 130, 30))
        tp.poly([(x - 9, 190), (x, 190 - h * 0.55), (x + 9, 190)], fill=(255, 225, 90))
    tp.rect(35, 268, 445, 345, fill=(44, 82, 140))
    for j in range(4):
        P.onda(tp, 45, 435, 284 + j * 16, 3, t * (0.5 + 0.1 * j), (255, 160, 70) if j % 2 else (90, 140, 200), 4, 0.05)


SPEC = P.spec(
    174, "rojo", "rock", ['EL RIFF QUE', 'CUENTA UN', 'INCENDIO REAL'], 'Deep', 'incendio', '¡FUE REAL!',
    fondos=[(None, 86), ('Deep', 101), ('humo', 105)],
    poses=[(None, 'señala'), ('incendio', 'susto'), ('Deep', 'explica'), ('bengala', 'susto'), ('humo', 'explica'), (('tocas', 0, 'exact'), 'señala')],
    dibujo=dibujo,
    tarjetas=[('Deep', 'bengala', 'IBAN A GRABAR', 'EN UN CASINO'), ('bengala', 'humo', 'ALGUIEN TIRÓ', 'UNA BENGALA'), ('humo', ('tocas', 0, 'exact'), 'HUMO SOBRE EL LAGO', 'SUIZA, 1971')],
    preg=(('tocas', 0, 'exact'), '¿Lo tocás', 'vos también?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
