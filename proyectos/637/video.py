"""637 La guitarra que nació de una mentira."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=637, nombre='La guitarra que nació de una mentira', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 76),
           texto='¡Esta guitarra a lunares nació de una mentira! Buddy Guy se iba a Chicago, y su mamá estaba enferma. Para animarla, le prometió volver en un Cadillac a lunares. Era mentira, y ella murió antes de que él se lo confesara. ¿Qué hizo entonces? Le pidió a Fender una guitarra a lunares, ¡y la toca en su honor! ¿A quién le dedicás tu música?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "f"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("CHAU, MAMÁ…", "¡VUELVO EN ESTE!", "PARA VOS, MAMÁ")[k], AC, m=46)
    s = math.sin(t * 2.2)
    PI = (150, 98, 70)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(246, 230, 200))
        tp.rect(28, 330, 452, 360, fill=(170, 120, 80))
        tp.rect(46, 176, 62, 342, fill=(150, 96, 56), outline=B, w=4)
        tp.rect(52, 266, 280, 312, fill=(250, 246, 238), outline=B, w=5, r=8)
        tp.rect(268, 236, 284, 342, fill=(150, 96, 56), outline=B, w=4)
        tp.rect(70, 216, 136, 266, fill=WHITE, outline=B, w=4, r=14)
        tp.circle(112, 218, 29, fill=PI, outline=B, w=4)
        tp.poly(P.suave([(84, 222), (80, 196), (104, 184), (134, 190), (142, 214), (124, 200), (100, 204)]), fill=(120, 110, 110), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(114 + d * 10, 218, 3.4, fill=B)
        tp.arc(114, 224, 9, 20, 160, 3, B)
        tp.poly(P.suave([(118, 262), (170, 238), (230, 246), (270, 264), (272, 306), (120, 306)]), fill=(120, 170, 210), outline=B, w=4)
        for i in range(4):
            tp.line([(146 + i * 32, 256), (146 + i * 32, 304)], 3, (160, 200, 232))
        P.figura(tp, 352, 352, 1.1, (90, 130, 190), pelo=(24, 20, 24), piel=PI, brazos=(62, 18), codos=(30, 6), boca=0.5, falda=None, largo=False, pant=(70, 70, 90), sombrero=(110, 74, 48), borde=B)
        tp.rect(392, 292, 446, 338, fill=(160, 100, 60), outline=B, w=4, r=5)
        tp.arc(419, 292, 12, 180, 360, 5, B)
        P.corazon(tp, 236, 150 + 5 * s, 17, (230, 80, 90))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 244))
        tp.circle(394, 128, 26, fill=(255, 214, 90))
        tp.rect(28, 300, 452, 360, fill=(120, 124, 134))
        for i in range(5):
            x = 40 + (i * 96 - t * 120) % 440
            if x < 400:
                tp.rect(x, 330, x + 48, 337, fill=(250, 226, 120))
        o = 3 * math.sin(t * 14)
        tp.poly(P.suave([(150, 214 + o), (178, 166 + o), (270, 162 + o), (306, 212 + o)]), fill=(200, 232, 244), outline=B, w=5)
        tp.poly([(58, 218 + o), (96, 212 + o), (150, 214 + o), (308, 212 + o), (410, 222 + o), (424, 246 + o), (424, 290 + o), (54, 290 + o), (50, 246 + o)], fill=(24, 24, 32), outline=B, w=6)
        tp.poly([(50, 246 + o), (44, 196 + o), (66, 214 + o), (104, 216 + o)], fill=(24, 24, 32), outline=B, w=5)
        for i in range(11):
            for j in range(3):
                x, y = 78 + i * 33 + (j % 2) * 16, 231 + j * 22 + o
                if x < 416:
                    tp.circle(x, y, 6.6, fill=WHITE)
        tp.circle(228, 192 + o, 23, fill=PI, outline=B, w=4)
        tp.poly(P.suave([(206, 184 + o), (212, 166 + o), (244, 166 + o), (250, 184 + o)]), fill=(24, 20, 24))
        for d in (-1, 1):
            tp.circle(232 + d * 8, 192 + o, 2.8, fill=B)
        tp.arc(233, 197 + o, 8, 10, 170, 3, B)
        for x in (124, 346):
            tp.circle(x, 296 + o * 0.4, 31, fill=(40, 40, 46), outline=B, w=5)
            tp.circle(x, 296 + o * 0.4, 15, fill=(214, 220, 228), outline=B, w=3)
        tp.circle(418, 246 + o, 9, fill=(255, 240, 180), outline=B, w=3)
    else:
        tp.rect(28, 82, 452, 360, fill=(30, 62, 78))
        tp.poly([(210, 82), (270, 82), (360, 356), (120, 356)], fill=(52, 96, 110))
        tp.ellipse(110, 330, 370, 366, fill=(76, 126, 130))
        P.figura(tp, 222, 350, 1.12, (240, 240, 244), pelo=(24, 20, 24), piel=PI, brazos=(20, 20), codos=(20, 20), boca=0.9 if s > -0.3 else 0.4, falda=None, largo=False, pant=(60, 66, 90), guita="electrica", sombrero=(230, 230, 236), borde=B)
        T_ = P.giro(222 + 4 * 1.12, 350 - 88 * 1.12, 0.37 * 1.12, 66)
        for px_, py_, r in ((-10, 40, 90), (30, 35, 82), (0, -25, 66), (-52, -85, 31), (42, -72, 27)):
            tp.circle(*T_(px_, py_), r * 0.41, fill=(24, 24, 32))
        for a, b in ((-60, 30), (-34, -40), (-70, 78), (-20, 104), (30, 104), (74, 72), (90, 24), (50, -62), (-52, -92), (-8, 56), (40, 40), (4, 10), (-34, 84), (44, -10)):
            tp.circle(*T_(a, b), 5.4, fill=WHITE)
        for i in range(6):
            u = (i - 2.5) / 2.5
            tp.line([T_(u * 8, -100), T_(u * 18, 66)], 1.2, (214, 220, 226))
        P.corazon(tp, 384, 132 + 6 * s, 20, (240, 90, 100))
        P.notas(tp, t, 60, 140, 120, 200, 3, (255, 220, 120), 0.9)


SPEC = P.spec(
    637, "verde", "blues", ['ESTA GUITARRA', 'NACIÓ DE UNA', 'MENTIRA'], 'Buddy', 'mentira', '¿¡CÓMO!?',
    fondos=[(None, 80), ('Para animarla', 106), ('Que hizo', 161)],
    poses=[(None, 'señala'), ('mentira', 'susto'), ('Buddy', 'explica'), ('Cadillac', 'festeja'), ('murio', 'susto'), ('Que hizo', 'explica'), ('en su honor', 'festeja'), ('A quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Buddy', 'Para animarla', 'BUDDY GUY', 'SE IBA DE CASA'), ('Para animarla', 'Que hizo', 'PROMETIÓ UN AUTO', 'A LUNARES'), ('Que hizo', 'A quien', 'LUNARES', 'PARA MAMÁ')],
    preg=('A quien', '¿A quién le', 'dedicás tu música?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Para animarla', 'f': 'Qué hizo'})
