"""292 El slide que era un frasco."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=292, nombre='El slide que era un frasco', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 68),
           texto='¡El slide más famoso del rock era un frasco de remedios! Duane Allman estaba lastimado en su casa, y su hermano Gregg le llevó un disco y unas pastillas para el resfrío. Vació el frasquito, se lo puso en el dedo, ¡y aprendió a tocar así! ¿Con qué probaste vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "FRASCO = SLIDE", AC)
    tp.rect(24, 196, 456, 322, fill=(86, 52, 34))
    for i in range(7):
        tp.line([(52 + i * 64, 196), (52 + i * 64, 322)], 5, (206, 210, 220))
    x = 236 + 108 * math.sin(t * 1.3)
    for i in range(6):
        y = 212 + i * 19
        tp.line([(24, y), (x, y)], 3, (236, 220, 180))
        P.vibra(tp, x, 456, y, 5, t + i * 0.7, 3, (255, 248, 214))
    tp.rect(x - 28, 150, x + 28, 330, fill=(176, 224, 236), outline=WHITE, w=4, r=12)
    tp.rect(x - 18, 160, x - 9, 316, fill=WHITE, r=4)
    tp.rect(x - 20, 126, x + 20, 154, fill=(150, 200, 214), outline=WHITE, w=4, r=5)
    for k in range(3):
        tp.line([(x - 18, 134 + k * 7), (x + 18, 134 + k * 7)], 2.5, WHITE)
    tp.poly([(x - 17, 382), (x - 17, 214), (x - 12, 196), (x, 190), (x + 12, 196), (x + 17, 214), (x + 17, 382)], fill=(236, 188, 150), outline=OSCURO, w=4)
    tp.poly([(x - 9, 220), (x - 7, 204), (x + 7, 204), (x + 9, 220)], fill=(250, 220, 200))
    for j in range(5):
        u = (t * 0.7 + j / 5) % 1
        px, py = x + 34 + 60 * u + j * 6, 132 - 60 * math.sin(math.pi * u) + 30 * u
        f = P.giro(px, py, 1, 200 * u + j * 60)
        tp.line([f(-8, 0), f(0, 0)], 12, (240, 70, 80))
        tp.line([f(0, 0), f(8, 0)], 12, WHITE)


SPEC = P.spec(
    292, "lima", "blues", ['EL SLIDE MÁS', 'FAMOSO ERA', 'UN FRASCO'], 'Duane', 'frasco', '¡UN FRASCO!',
    fondos=[(None, 106), ('Duane', 99), ('aprendio', 103)],
    poses=[(None, 'señala'), ('frasco', 'susto'), ('Duane', 'explica'), ('Vacio', 'explica'), ('aprendio', 'festeja'), ('Con que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Duane', 'Vacio', 'REGALO DE', 'SU HERMANO GREGG'), ('Vacio', 'aprendio', 'EL FRASCO VACÍO', 'EN EL DEDO'), ('aprendio', 'Con que', 'ALLMAN BROTHERS:', 'PURO SLIDE')],
    preg=('Con que', '¿Con qué', 'probaste vos?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
