"""214 La guitarra que se llama como un barco."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=214, nombre='La guitarra que se llama como un barco', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='Tu guitarra acústica se llama… ¡como un barco de guerra! Esa forma grandota es la dreadnought. Martin la creó en mil novecientos dieciséis, y le puso el nombre de un acorazado inglés. Su caja era mucho más grande que las otras, y sonaba más fuerte. ¿La tuya es así?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DREADNOUGHT", AC)
    b = 5 * math.sin(t * 2)
    gris, osc = (138, 148, 164), (84, 94, 112)
    for j in range(5):
        u = (t * 0.5 + j / 5) % 1
        tp.circle(206 + 60 * u, 176 + b - 80 * u, 8 + 16 * u, fill=(205, 210, 220))
    tp.rect(150, 176 + b, 188, 240 + b, fill=gris, outline=TINTA, w=4, r=4)
    tp.rect(136, 196 + b, 200, 212 + b, fill=osc, outline=TINTA, w=3, r=3)
    tp.rect(196, 184 + b, 218, 240 + b, fill=osc, outline=TINTA, w=4, r=4)
    tiro = (t % 1.5) < 0.18
    for x0, x1, s in ((82, 126, -1), (228, 272, 1)):
        xb = x0 if s < 0 else x1
        for dy in (0, 9):
            tp.line([(xb, 224 + b + dy), (xb + s * 42, 212 + b + dy)], 6, TINTA)
        tp.rect(x0, 216 + b, x1, 242 + b, fill=gris, outline=TINTA, w=4, r=8)
        if tiro:
            tp.circle(xb + s * 54, 212 + b, 17, fill=(255, 150, 40))
            tp.circle(xb + s * 54, 212 + b, 9, fill=(255, 235, 140))
    tp.poly([(38, 240 + b), (318, 240 + b), (292, 310 + b), (64, 310 + b)], fill=gris, outline=TINTA, w=5)
    for i in range(7):
        tp.circle(82 + i * 32, 264 + b, 5, fill=osc)
    guitar(tp, 392, 250 - b, 0.37, 8, "acustica")
    for j, c in enumerate(((96, 168, 235), (54, 126, 210), (30, 90, 175))):
        y = 304 + j * 20
        tp.poly([(20, 362)] + [(20 + i * 22, y + 7 * math.sin(i * 0.9 + t * (2 + j) + j)) for i in range(21)] + [(460, 362)], fill=c)


SPEC = P.spec(
    214, "azul", "epica", ['TU GUITARRA SE', 'LLAMA COMO UN', 'BARCO DE GUERRA'], 'Esa', 'guerra', '¡DE GUERRA!',
    fondos=[(None, 100), ('Martin', 80), ('Su caja', 88)],
    poses=[(None, 'señala'), ('guerra', 'susto'), ('Esa', 'explica'), ('Martin', 'explica'), ('fuerte', 'festeja'), ('tuya', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Esa', 'Martin', 'ESA FORMA ES LA', 'DREADNOUGHT'), ('Martin', 'Su caja', 'MARTIN, 1916:', 'NOMBRE DE ACORAZADO'), ('Su caja', 'tuya', 'CAJA MÁS GRANDE,', 'MÁS VOLUMEN')],
    preg=('tuya', '¿La tuya', 'es así?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
