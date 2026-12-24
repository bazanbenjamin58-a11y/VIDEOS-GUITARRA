"""346 Las cuatro canciones de la Navidad."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=346, nombre='Las cuatro canciones de la Navidad', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='¡La historia de la Navidad tiene cuatro canciones! La de María, cuando visita a Elisabet. La de Zacarías, que estuvo mudo y volvió a hablar. La de los ángeles, sobre los pastores. Y la de Simeón, que alza al bebé y dice: ahora puedo irme en paz. ¿Cuál leerías esta noche?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LUCAS 1 Y 2", AC)
    oro = (255, 214, 120)
    for j in range(16):
        k = 0.5 + 0.5 * math.sin(t * 3 + j * 2.1)
        tp.circle(44 + (j * 101) % 396, 84 + (j * 29) % 36, 1.4 + 1.8 * k, fill=(220, 236, 255))
    x, y = 78, 200
    for i in range(8):
        q = i * math.pi / 4 + 0.06 * math.sin(t * 2)
        r = (64 if i % 2 == 0 else 34) * (1 + 0.08 * math.sin(t * 5 + i))
        tp.poly([(x + r * math.cos(q), y + r * math.sin(q)), (x + 13 * math.cos(q + 0.5), y + 13 * math.sin(q + 0.5)), (x + 13 * math.cos(q - 0.5), y + 13 * math.sin(q - 0.5))], fill=oro)
    tp.circle(x, y, 17, fill=(255, 246, 214))
    tp.poly([(30, 356), (30, 316), (78, 282), (126, 316), (126, 356)], fill=(110, 72, 46), outline=oro, w=4)
    tp.poly([(54, 356), (54, 324), (102, 324), (102, 356)], fill=(255, 226, 140))
    n = P.fase(t, TT, ("b", "c", "d"), 0.7)
    for i, (a, b) in enumerate((("MARÍA", "1:46"), ("ZACARÍAS", "1:68"), ("ÁNGELES", "2:14"), ("SIMEÓN", "2:29"))):
        y0 = 126 + i * 60
        on = i == n
        tp.rect(150, y0, 444, y0 + 50, fill=(44, 96, 120) if on else (30, 40, 58), outline=oro if on else (80, 110, 130), w=5 if on else 3, r=12)
        P.nota(tp, 172, y0 + 36, 0.55, oro if on else (120, 150, 170))
        tp.text(280, y0 + 25, a, "arialblack", 26, WHITE if on else (190, 206, 220))
        tp.text(406, y0 + 25, b, "arialblack", 20, oro)


SPEC = P.spec(
    346, "cian", "vals", ['LA NAVIDAD', 'TIENE CUATRO', 'CANCIONES'], 'La de Maria', 'canciones', '¡CUATRO!',
    fondos=[(None, 124), ('La de los', 94), ('Y la de', 95)],
    poses=[(None, 'señala'), ('canciones', 'susto'), ('La de Maria', 'explica'), ('La de los', 'explica'), ('Y la de', 'festeja'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La de Maria', 'La de los', 'MARÍA Y', 'ZACARÍAS'), ('La de los', 'Y la de', 'LOS ÁNGELES', 'Y LOS PASTORES'), ('Y la de', 'Cual', 'SIMEÓN: ME VOY', 'EN PAZ')],
    preg=('Cual', '¿Cuál leerías', 'esta noche?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'La de Zacarias', 'c': 'La de los', 'd': 'Y la de'})
