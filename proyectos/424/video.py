"""424 La voz que nadie podía escuchar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=424, nombre='La voz que nadie podía escuchar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡La primera voz grabada de la historia se hizo para mirarla, no para escucharla! En mil ochocientos sesenta, Scott de Martinville registró una canción como un dibujo en papel ahumado. Nadie podía oírlo… ¡hasta dos mil ocho! Una computadora lo hizo sonar. ¿Qué voz guardarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL DIBUJO DE UNA VOZ", AC, m=36)
    B = (58, 32, 16)
    u = P.paso(t, TT, "x", dur=0.4)
    q = lambda k: math.sin(k * 0.55) * math.sin(k * 0.083) * (0.5 + 0.5 * math.sin(k * 0.021))
    tp.poly([(54, 92), (54, 226), (152, 186), (152, 134)], fill=(214, 164, 84), outline=B, w=5)
    for i in range(1, 4):
        x = 54 + i * 25
        d = 67 - i * 10.2
        tp.line([(x, 159 - d), (x, 159 + d)], 3, (160, 112, 50))
    tp.ellipse(38, 90, 70, 228, fill=(104, 66, 34), outline=B, w=5)
    tp.rect(150, 128, 166, 192, fill=(186, 60, 40), outline=B, w=4, r=4)
    a = 7 * q(t * 60)
    tp.line([(166, 160), (212, 160 + a)], 5, B)
    tp.rect(196, 96, 446, 224, fill=(120, 78, 40), outline=B, w=5, r=12)
    tp.rect(208, 104, 434, 216, fill=(42, 36, 38))
    for i in range(4):
        y = 120 + i * 27
        tp.line([(214 + j * 5, y + 11 * q(t * 60 - j * 1.6 - i * 70)) for j in range(44)], 2.6, (244, 236, 214))
    tp.circle(212, 160 + a, 5, fill=(255, 214, 90), outline=B, w=2)
    if u < 0.5:
        for j in range(2):
            k = (t * 0.7 + j / 2) % 1
            tp.arc(54, 159, 20 + 60 * (1 - k), 150, 210, 5, P.lerp3((244, 226, 184), AC, k)) if 54 - 20 - 60 * (1 - k) > 24 else None
    tp.rect(40, 246, 440, 356, fill=(255, 248, 226), outline=B, w=5, r=14)
    if u < 0.5:
        m = 13 * math.sin(t * 2)
        tp.poly([(64 + 9.6 * i, 301 - 38 * math.sin(math.pi * i / 10)) for i in range(11)] + [(160 - 9.6 * i, 301 + 38 * math.sin(math.pi * i / 10)) for i in range(1, 10)], fill=WHITE, outline=B, w=5)
        tp.circle(112 + m, 301, 23, fill=(80, 140, 190), outline=B, w=4)
        tp.circle(112 + m, 301, 10, fill=B)
        tp.text(304, 286, "EN 1860", "arialblack", 34, B)
        tp.text(304, 326, "SOLO SE MIRABA", "arialblack", 23, AC)
    else:
        tp.poly([(66, 286), (84, 286), (110, 262), (110, 340), (84, 316), (66, 316)], fill=AC, outline=B, w=4)
        for j in range(3):
            k = 0.5 + 0.5 * math.sin(t * 9 - j)
            tp.arc(112, 301, 18 + j * 15, -42, 42, 6, P.lerp3((255, 248, 226), AC, 0.3 + 0.7 * k))
        tp.text(304, 286, "EN 2008", "arialblack", 34, B)
        tp.text(304, 326, "¡SE ESCUCHÓ!", "arialblack", 26, AC)


SPEC = P.spec(
    424, "lacre", "vals", ['LA PRIMERA VOZ', 'GRABADA NO SE', 'PODÍA ESCUCHAR'], 'En mil', 'mirarla', '¡PARA MIRARLA!',
    fondos=[(None, 146), ('Nadie', 107), ('computadora', 111)],
    poses=[(None, 'señala'), ('mirarla', 'susto'), ('En mil', 'explica'), ('Nadie', 'explica'), ('computadora', 'festeja'), ('Que voz', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'Nadie', '1860: UNA CANCIÓN', 'DIBUJADA EN PAPEL'), ('Nadie', 'computadora', '148 AÑOS SIN QUE', 'NADIE LA OYERA'), ('computadora', 'Que voz', 'EN 2008, UNA PC', 'LA HIZO SONAR')],
    preg=('Que voz', '¿Qué voz', 'guardarías vos?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Una computadora'})
