"""452 El médico que hacía tapping en 1965."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=452, nombre='El médico que hacía tapping en 1965', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 62),
           texto='¡Un médico italiano hacía tapping antes que Van Halen! Vittorio Camardese tocaba por gusto. En mil novecientos sesenta y cinco mostró su truco en la televisión: golpeaba con las dos manos, ¡como un piano! Casi nadie se acordaba… hasta que el video apareció en internet. ¿Vos hacés tapping?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TAPPING EN BLANCO Y NEGRO", AC, m=29)
    B = (18, 14, 12)
    tp.line([(200, 104), (150, 76)], 5, (200, 204, 214))
    tp.line([(240, 104), (296, 74)], 5, (200, 204, 214))
    for x, y in ((150, 76), (296, 74)):
        tp.circle(x, y, 5, fill=(200, 204, 214))
    tp.rect(40, 100, 440, 344, fill=(146, 92, 48), outline=B, w=6, r=16)
    for i in range(6):
        tp.line([(52, 116 + i * 40), (428, 122 + i * 40)], 2, (124, 74, 36))
    for x in (90, 390):
        tp.line([(x, 344), (x + (8 if x > 200 else -8), 362)], 11, B)
    tp.rect(58, 116, 356, 328, fill=(206, 210, 214), outline=B, w=6, r=26)
    tp.rect(72, 194, 342, 268, fill=(70, 70, 76))
    for i in range(6):
        x = 88 + i * 46
        tp.line([(x, 194), (x, 268)], 5, (170, 172, 180))
    for x in (111, 203, 295):
        tp.circle(x, 231, 6, fill=(190, 192, 200))
    b = t * 5.2
    f = b % 1
    s = int(b)
    izq = ((108, 1), (156, 3), (108, 2), (200, 4))[(s // 2) % 4]
    der = ((250, 4), (296, 2), (330, 1), (270, 3))[(s // 2) % 4]
    for i in range(6):
        y = 201 + i * 12
        v_ = 2.4 * math.sin(t * 80 + i) * (1 - f) if i in (izq[1], der[1]) else 0
        tp.line([(72, y), (150, y + v_), (260, y - v_), (342, y)], 2 + i * 0.35, (236, 238, 242))
    for k, (cx, cu) in enumerate((izq, der)):
        act = s % 2 == k
        y = 201 + cu * 12
        up = 0 if act and f < 0.6 else 22
        d = -1 if k == 0 else 1
        col, sh = (232, 232, 234), (150, 152, 160)
        base = (cx + d * 6, 318) if k == 0 else (cx + d * 4, 126)
        if k == 0:
            tp.poly([(cx - 40, 326), (cx + 34, 326), (cx + 30, 292), (cx - 34, 292)], fill=col, outline=B, w=4)
            for j in range(4):
                fx = cx - 27 + j * 18
                ty = (y + up * 0.7) if j == 1 else 280
                tp.line([(fx, 300), (fx, ty)], 17, B)
                tp.line([(fx, 300), (fx, ty)], 11, col)
        else:
            tp.poly([(max(80, cx - 34), 119), (min(334, cx + 40), 119), (min(334, cx + 34), 156), (max(80, cx - 30), 156)], fill=col, outline=B, w=4)
            for j in range(4):
                fx = min(326, cx - 24 + j * 17)
                ty = (y - up * 0.7) if j == 2 else 176
                tp.line([(fx, 148), (fx, ty)], 17, B)
                tp.line([(fx, 148), (fx, ty)], 11, col)
        if act and f < 0.6:
            tp.circle(cx + (-9 if k == 0 else 10), y, 10 + 26 * f, outline=(255, 255, 255), w=4)
    y = 124 + (t * 70) % 200
    tp.line([(64, y), (350, y)], 3, (176, 180, 186))
    tp.circle(398, 150, 21, fill=(220, 190, 130), outline=B, w=4)
    tp.line([(398, 150), (398 + 15 * math.cos(-0.8), 150 + 15 * math.sin(-0.8))], 5, B)
    tp.circle(398, 206, 15, fill=(220, 190, 130), outline=B, w=4)
    tp.line([(398, 206), (398, 195)], 4, B)
    for i in range(6):
        tp.line([(378, 244 + i * 11), (418, 244 + i * 11)], 4, B)
    tp.rect(372, 308, 426, 330, fill=(255, 206, 80), outline=B, w=3, r=4)
    tp.text(399, 319, "1965", "arialblack", 16, B)


SPEC = P.spec(
    452, "oro", "blues", ['HACÍA TAPPING', 'TRECE AÑOS', 'ANTES QUE EDDIE'], 'Vittorio', 'medico', '¡UN MÉDICO!',
    fondos=[(None, 120), ('television', 104), ('internet', 141)],
    poses=[(None, 'señala'), ('medico', 'susto'), ('Vittorio', 'explica'), ('television', 'festeja'), ('internet', 'explica'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Vittorio', 'television', 'VITTORIO CAMARDESE,', 'MÉDICO EN ROMA'), ('television', 'Casi', 'A DOS MANOS,', 'COMO UN PIANO'), ('Casi', 'Vos', 'EL VIDEO REAPARECIÓ', 'EN INTERNET')],
    preg=('Vos', '¿Vos hacés', 'tapping?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
