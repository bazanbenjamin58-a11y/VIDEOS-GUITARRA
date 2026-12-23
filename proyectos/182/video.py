"""182 Significa pulga saltarina."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=182, nombre='Significa pulga saltarina', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='El nombre de este instrumento significa… ¡pulga saltarina! Eso quiere decir ukelele, en hawaiano. Nació de una guitarrita que llevaron inmigrantes portugueses, en mil ochocientos setenta y nueve. Una teoría dice que los dedos parecían pulgas saltando. ¿Ukelele o guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "UKELELE", AC)
    x, y = 150, 268
    for dy, r in ((30, 62), (-36, 47)):
        tp.circle(x, y + dy, r + 5, fill=TINTA)
    tp.rect(x - 15, 92, x + 15, 220, fill=TINTA)
    for dy, r in ((30, 62), (-36, 47)):
        tp.circle(x, y + dy, r, fill=(222, 150, 74))
    tp.rect(x - 11, 96, x + 11, 240, fill=(110, 66, 38))
    tp.circle(x, y - 14, 20, fill=(50, 28, 16))
    tp.rect(x - 24, y + 48, x + 24, y + 58, fill=(70, 40, 24))
    for i in range(4):
        tp.line([(x - 8 + i * 5.4, 98), (x - 8 + i * 5.4, y + 52)], 2, (250, 246, 230))
    for j in range(3):
        u = (t * 1.3 + j * 0.33) % 1
        px, py = 255 + 170 * u, 318 - 130 * math.sin(math.pi * u) - j * 14
        tp.ellipse(px - 15, py - 11, px + 15, py + 11, fill=(96, 52, 30))
        tp.circle(px + 13, py - 6, 8, fill=(96, 52, 30))
        tp.circle(px + 15, py - 8, 3, fill=WHITE)
        for q in (-8, 0, 8):
            tp.line([(px + q, py + 8), (px + q - 6, py + 20)], 3, (96, 52, 30))
    tp.text(345, 350, "¡BOING!", "arialblack", 26, ROJO)


SPEC = P.spec(
    182, "verde", "pop", ['SU NOMBRE', 'SIGNIFICA', 'PULGA SALTARINA'], 'decir', 'pulga', '¡UNA PULGA!',
    fondos=[(None, 92), ('decir', 133), ('teoria', 131)],
    poses=[(None, 'señala'), ('pulga', 'susto'), ('decir', 'explica'), ('portugueses', 'explica'), ('saltando', 'festeja'), (('guitarra', 0, 'exact'), 'señala')],
    dibujo=dibujo,
    tarjetas=[('decir', 'portugueses', 'UKELELE', 'EN HAWAIANO'), ('portugueses', 'teoria', 'LLEGÓ EN BARCO', 'EN 1879'), ('teoria', ('guitarra', 0, 'exact'), 'DEDOS QUE SALTAN', 'COMO PULGAS')],
    preg=(('guitarra', 0, 'exact'), '¿Ukelele', 'o guitarra?'),
    lado='izq', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
