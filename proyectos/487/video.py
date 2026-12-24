"""487 El rasgueo de la cumbia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=487, nombre='El rasgueo de la cumbia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡La cumbia se toca más con la mano izquierda que con la derecha! La derecha hace: bajo con el pulgar, y dos golpecitos, abajo, arriba. El secreto es la izquierda: apenas suena, aflojás los dedos, ¡y se corta! Chun, taca. Chun, taca. ¿Con qué cumbia vas a probar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CHUN… ¡TACA!", AC, m=45)
    B = (18, 28, 16)
    tp.rect(32, 82, 448, 362, fill=(38, 58, 40))
    p = (t * 1.5) % 1
    act = 0 if p < 0.5 else (1 if p < 0.75 else 2)
    f = (p / 0.5) if act == 0 else ((p - 0.5) / 0.25 if act == 1 else (p - 0.75) / 0.25)
    cols = ((255, 190, 60), (110, 220, 255), (255, 130, 170))
    X = (98, 232, 366)
    for i in range(3):
        on = i == act
        k = 1 + 0.10 * max(0, 1 - f * 2) if on else 1
        x, y = X[i], 156
        r = 56 * k
        tp.rect(x - r, y - r, x + r, y + r, fill=cols[i] if on else (58, 84, 58), outline=cols[i], w=5, r=16)
        c1 = B if on else cols[i]
        if i == 0:
            tp.line([(x - 14, y + 24), (x - 6, y - 8), (x + 8, y - 28)], 25, c1)
            tp.circle(x + 8, y - 28, 12, fill=c1)
            tp.ellipse(x + 1, y - 38, x + 15, y - 24, fill=cols[i] if on else (58, 84, 58))
        else:
            d = 1 if i == 1 else -1
            tp.line([(x, y - 26 * d), (x, y + 8 * d)], 16, c1)
            tp.poly([(x - 22, y + 4 * d), (x + 22, y + 4 * d), (x, y + 32 * d)], fill=c1)
        tp.text(x, 232, ("CHUN", "TA", "CA")[i], "arialblack", 30 if on else 25, cols[i] if on else (150, 180, 150))
    tp.rect(46, 262, 262, 350, fill=(110, 68, 42), outline=B, w=4, r=5)
    for i in range(4):
        tp.line([(80 + i * 56, 264), (80 + i * 56, 348)], 5, (216, 220, 228))
    suena = 1 if (act == 0 and f < 0.7) or (act > 0 and f < 0.45) else 0
    for s in range(6):
        yy = 273 + s * 13.2
        a = 2.4 * suena * math.sin(t * 60 + s)
        if act == 0 and s < 4:
            a = 0
        tp.line([(48, yy), (156, yy + a), (260, yy)], 1.6 + s * 0.4, (240, 220, 170) if a else (190, 190, 186))
    al = 0 if suena else 7
    for j, (s, tr) in enumerate(((1, 2), (3, 1), (4, 1))):
        x, y = 108 + tr * 56 - 28 - 28, 273 + s * 13.2 - al
        if al:
            tp.circle(x + 2, y + al + 3, 12, fill=(74, 46, 32))
        tp.circle(x, y, 13, fill=(240, 196, 160), outline=B, w=4)
    tp.text(356, 284, "IZQUIERDA:", "arialblack", 19, WHITE)
    tp.rect(282, 300, 430, 342, fill=(60, 170, 80) if suena else (210, 60, 70), outline=B, w=4, r=10)
    tp.text(356, 320, "APRETÁ" if suena else "¡SOLTÁ!", "arialblack", 25, WHITE)


SPEC = P.spec(
    487, "lima", "reggae", ['ASÍ SUENA UNA', 'CUMBIA EN TU', 'GUITARRA'], 'derecha hace', 'izquierda', '¡LA OTRA MANO!',
    fondos=[(None, 128), ('secreto', 98), ('Chun', 137)],
    poses=[(None, 'señala'), ('izquierda', 'susto'), ('derecha hace', 'explica'), ('secreto', 'explica'), ('Chun', 'festeja'), ('Con que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('derecha hace', 'secreto', 'BAJO CON EL PULGAR', '+ ABAJO, ARRIBA'), ('secreto', 'Chun', 'AFLOJÁS LOS DEDOS', 'Y SE CORTA'), ('Chun', 'Con que', 'CHUN, TACA,', 'CHUN, TACA')],
    preg=('Con que', '¿Con qué cumbia', 'lo probás?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
