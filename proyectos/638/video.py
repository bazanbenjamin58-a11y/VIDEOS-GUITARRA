"""638 El piano hecho con un bombardero."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=638, nombre='El piano hecho con un bombardero', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 80),
           texto='¡Este piano nació con pedazos de un bombardero! En la Segunda Guerra, Harold Rhodes les enseñaba música a soldados heridos que no podían levantarse. ¿Cómo metés un piano en una cama? Usó caños de aluminio de las alas de un avión, y armó uno chiquito, para la falda. De esa idea salió el Rhodes, ¡el del jazz y el soul! ¿Conocías su sonido?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "r"), 2.3)
    P.tit(tp, w, ("CLASE EN LA CAMA", "DEL ALA AL PIANO", "FENDER RHODES")[k], AC, m=46)
    s = math.sin(t * 2.4)
    B = (12, 22, 40)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(206, 226, 226))
        tp.rect(34, 326, 446, 360, fill=(150, 176, 180))
        tp.rect(330, 104, 420, 176, fill=WHITE, outline=B, w=4)
        tp.rect(366, 116, 384, 164, fill=(230, 70, 80))
        tp.rect(351, 131, 399, 149, fill=(230, 70, 80))
        tp.rect(52, 180, 66, 344, fill=(180, 190, 200), outline=B, w=4)
        tp.rect(58, 280, 340, 318, fill=(236, 240, 246), outline=B, w=5, r=8)
        tp.rect(330, 236, 344, 344, fill=(180, 190, 200), outline=B, w=4)
        tp.rect(66, 208, 124, 282, fill=WHITE, outline=B, w=4, r=14)
        tp.poly(P.suave([(92, 282), (98, 246), (130, 236), (166, 250), (176, 284)]), fill=(120, 160, 200), outline=B, w=4)
        tp.circle(124, 206, 30, fill=(244, 206, 170), outline=B, w=4)
        tp.poly(P.suave([(94, 200), (96, 178), (124, 168), (152, 178), (154, 200), (124, 190)]), fill=WHITE, outline=B, w=3)
        for d in (-1, 1):
            tp.circle(128 + d * 10, 208, 3.4, fill=B)
        tp.arc(128, 214, 9, 10, 170, 3, B)
        tp.poly(P.suave([(150, 292), (190, 268), (270, 268), (326, 280), (326, 312), (150, 312)]), fill=(90, 140, 150), outline=B, w=4)
        tp.rect(166, 236, 300, 272, fill=(150, 90, 60), outline=B, w=5, r=5)
        n = int(t * 4) % 9
        for i in range(9):
            tp.rect(172 + i * 13.6, 246, 184 + i * 13.6, 268, fill=(255, 214, 90) if i == n else WHITE, outline=B, w=2)
        for d, x in ((0, 192), (1, 232)):
            tp.line([(150, 256 - 4 * d), (x + 6 * s, 246)], 13, B)
            tp.line([(150, 256 - 4 * d), (x + 6 * s, 246)], 8, (120, 160, 200))
            tp.circle(x + 6 * s, 246, 8, fill=(244, 206, 170), outline=B, w=3)
        P.notas(tp, t, 190, 300, 126, 214, 4, (20, 130, 160), 0.9)
        P.figura(tp, 392, 352, 0.96, (110, 120, 80), pelo=(90, 60, 40), brazos=(50, 20), codos=(30, 10), boca=0.6, falda=None, largo=False, pant=(90, 96, 70), borde=B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(90, 150, 210))
        for x, y in ((90, 330), (380, 110), (420, 318)):
            for dx, r in ((-20, 13), (0, 19), (22, 12)):
                tp.circle(x + dx if 34 + r < x + dx < 446 - r else x, y, r, fill=(214, 232, 246))
        o = 4 * s
        VE, VO = (120, 134, 96), (92, 106, 74)
        tp.poly([(206, 160 + o), (254, 160 + o), (218, 92 + o), (182, 92 + o)], fill=VO, outline=B, w=4)
        tp.poly([(372, 150 + o), (404, 104 + o), (424, 104 + o), (414, 156 + o)], fill=VO, outline=B, w=4)
        tp.poly(P.suave([(64, 172 + o), (84, 146 + o), (150, 134 + o), (300, 138 + o), (408, 154 + o), (420, 166 + o), (300, 194 + o), (150, 202 + o), (84, 196 + o)]), fill=VE, outline=B, w=5)
        tp.poly(P.suave([(64, 172 + o), (82, 148 + o), (104, 144 + o), (104, 198 + o), (84, 196 + o)]), fill=(190, 226, 240), outline=B, w=4)
        tp.poly([(166, 178 + o), (246, 176 + o), (210, 262 + o), (160, 262 + o)], fill=VE, outline=B, w=5)
        for x in (150, 196):
            tp.line([(x - 10, 214 + o - 18 * math.cos(t * 30)), (x - 10, 214 + o + 18 * math.cos(t * 30))], 5, (230, 236, 240))
        tp.circle(300, 166 + o, 14, fill=WHITE, outline=B, w=3)
        tp.poly([(300 + (6 if i % 2 else 13) * math.sin(i * math.pi / 5), 166 + o - (6 if i % 2 else 13) * math.cos(i * math.pi / 5)) for i in range(10)], fill=(50, 90, 170))
        r_ = P.tramo(t, TT, "a", 2.2, 2.8)
        tp.poly([(236, 262), (252, 262), (252, 284), (262, 284), (244, 302), (226, 284), (236, 284)], fill=(255, 214, 90), outline=B, w=3)
        for i in range(8):
            h = 48 - i * 4
            if r_ * 9 > i:
                tp.rect(268 + i * 20, 330 - h, 282 + i * 20, 330, fill=(222, 230, 238), outline=B, w=3, r=4)
        tp.rect(258, 330, 434, 342, fill=(150, 90, 60), outline=B, w=3)
    else:
        tp.rect(34, 82, 446, 360, fill=(46, 40, 74))
        P.figura(tp, 240, 358, 1.06, (250, 160, 70), pelo=(40, 28, 30), piel=(150, 98, 70), brazos=(34, 34), codos=(56, 56), boca=0.6, lentes=True, ojos=False, falda=None, largo=False, pant=(50, 50, 70), borde=B, gira=0.25 * s)
        tp.rect(82, 256, 398, 326, fill=(26, 26, 32), outline=(190, 200, 214), w=5, r=10)
        tp.rect(82, 246, 398, 268, fill=(40, 40, 48), outline=(190, 200, 214), w=4, r=6)
        tp.text(240, 258, "Rhodes", "arialblack", 16, (226, 232, 240))
        n = int(t * 5) % 16
        for i in range(16):
            tp.rect(94 + i * 18.3, 278, 111 + i * 18.3, 318, fill=(120, 230, 250) if i in (n, (n + 4) % 16) else WHITE, outline=B, w=2)
        for i in range(15):
            if i % 7 not in (2, 6):
                tp.rect(105 + i * 18.3, 278, 116 + i * 18.3, 301, fill=B)
        tp.line([(112, 328), (98, 358)], 7, (190, 200, 214))
        tp.line([(368, 328), (382, 358)], 7, (190, 200, 214))
        P.notas(tp, t, 70, 160, 110, 220, 4, (120, 230, 250), 1.0)
        P.notas(tp, t + 1.2, 320, 420, 110, 220, 4, (255, 170, 220), 1.0)


SPEC = P.spec(
    638, "cian", "lofi", ['ESTE PIANO', 'NACIÓ DE UN', 'BOMBARDERO'], 'En la Segunda', 'bombardero', '¿¡DE UN AVIÓN!?',
    fondos=[(None, 109), ('Uso canos', 111), ('De esa idea', 87)],
    poses=[(None, 'señala'), ('bombardero', 'susto'), ('En la Segunda', 'explica'), ('Como metes', 'susto'), ('Uso canos', 'explica'), ('chiquito', 'festeja'), ('De esa idea', 'festeja'), ('Conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En la Segunda', 'Uso canos', 'HAROLD RHODES', 'Y LOS HERIDOS'), ('Uso canos', 'De esa idea', 'CAÑOS DE LAS ALAS', 'DE UN AVIÓN'), ('De esa idea', 'Conocias', 'ASÍ NACIÓ', 'EL RHODES')],
    preg=('Conocias', '¿Conocías', 'su sonido?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Usó ca', 'r': 'De esa idea'})
