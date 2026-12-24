"""564 La canción que consoló a un nene."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=564, nombre='La canción que consoló a un nene', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Hey Jude se iba a llamar Hey Jules! En mil novecientos sesenta y ocho, los papás de Julian Lennon se estaban separando. Paul McCartney agarró el auto para ir a verlo, y en el camino le inventó una canción para consolarlo. Después cambió Jules por Jude, porque sonaba mejor. ¿A quién le cantarías vos para levantarle el ánimo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "j"), 2.3)
    B = (24, 18, 36)
    P.tit(tp, w, ("JULIAN, 5 AÑOS", "«NO ESTÉS TRISTE»", "¡ASÍ SUENA MEJOR!")[k], AC, m=36)
    if k < 2:
        tp.rect(34, 82, 446, 360, fill=(92, 78, 140) if k == 0 else (236, 178, 120))
        tp.rect(34, 320, 446, 360, fill=(70, 56, 104) if k == 0 else (170, 110, 76))
        tp.rect(300, 104, 424, 214, fill=(180, 210, 240) if k == 0 else (255, 236, 180), outline=B, w=5)
        tp.line([(362, 104), (362, 214)], 4, B)
        tp.line([(300, 159), (424, 159)], 4, B)
        if k == 0:
            for i in range(14):
                x = 306 + (i * 31) % 114
                y = 108 + ((t * 120 + i * 37) % 96)
                tp.line([(x, y), (x - 3, y + 9)], 2.5, (110, 150, 200))
        else:
            tp.circle(394, 134, 16, fill=(255, 214, 90))
        s = math.sin(t * 2.4)
        x = 160 if k == 0 else 126
        P.figura(tp, x, 350, 0.72, (240, 200, 90), pelo=(150, 98, 52), brazos=(18, 18) if k == 0 else (40, 40), codos=(30, 30) if k == 0 else (60 + 20 * s, 60 - 20 * s), boca=-1.0 if k == 0 else 0.6, falda=None, largo=False, pant=(80, 100, 150), borde=B)
        z = P.giro(x - 62, 330, 0.9, -8 + 4 * s)
        for a, b_, r in ((-13, -46, 8), (13, -46, 8), (0, -34, 18), (0, -4, 21), (-19, -10, 8), (19, -10, 8), (-11, 15, 9), (11, 15, 9)):
            tp.circle(*z(a, b_), r * 0.9, fill=(196, 138, 86), outline=B, w=3)
        for d in (-6, 6):
            tp.circle(*z(d, -36), 2.4, fill=B)
        tp.circle(*z(0, -29), 3.4, fill=B)
        if k == 0:
            u = (t * 0.9) % 1
            tp.circle(x + 14, 246 + 34 * u, 4 + 2 * u, fill=(150, 210, 250), outline=B, w=1.5)
            tp.text(240, 118, "…", "arialblack", 30, (170, 160, 210))
        else:
            P.figura(tp, 284, 352, 1.04, (60, 66, 96), pelo=(46, 32, 28), brazos=(0, 0), boca=0.4 + 0.5 * abs(math.sin(t * 4)), falda=None, largo=False, pant=(50, 50, 70), guita="acustica", borde=B)
            P.notas(tp, t, 146, 216, 116, 236, 3, (120, 60, 130), 0.9)
            P.corazon(tp, 126, 176 + 5 * s, 13, (226, 70, 90))
    else:
        tp.rect(34, 82, 446, 360, fill=(64, 40, 96))
        q = min(1, max(0, (t - TT["j"] - 0.15) / 0.5)) if TT else min(1, max(0, (t % 2.3) / 0.6))
        for i, (a, b_) in enumerate(zip("HEY JULES", "HEY JUDE ")):
            f_ = i // 4
            x = (110 + i * 66) if i < 3 else (78 + (i - 4) * 66)
            y = 148 if i < 3 else 244
            if i == 3:
                continue
            u = min(1, max(0, q * 2.2 - max(0, i - 6) * 0.4)) if a != b_ else 0
            h = 40 * abs(math.cos(math.pi * u))
            c_ = (b_ if u > 0.5 else a)
            if c_ == " " and u >= 1:
                continue
            tp.rect(x - 29, y - h, x + 29, y + h, fill=(255, 226, 120) if a != b_ and u > 0.5 else (250, 246, 236), outline=B, w=4, r=7)
            if h > 14 and c_ != " ":
                tp.text(x, y - 1, c_, "arialblack", 46 * h / 40, (150, 40, 90))
        tp.text(240, 322, "MISMA CANCIÓN, OTRO NOMBRE", "arialblack", 17, (230, 200, 250))
        P.notas(tp, t, 330, 430, 190, 120, 3, (255, 170, 220), 1.0)


SPEC = P.spec(
    564, "violeta", "folk", ['HEY JUDE ERA', 'PARA CONSOLAR', 'A UN NENE'], 'sesenta', 'Jules', '¿¡JULES!?',
    fondos=[(None, 90), ('Paul', 106), ('cambio', 87)],
    poses=[(None, 'señala'), ('Jules', 'susto'), ('sesenta', 'explica'), ('Paul', 'explica'), ('cambio', 'festeja'), ('cantarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sesenta', 'Paul', 'JULIAN LENNON', 'TENÍA 5 AÑOS'), ('Paul', 'Despues', 'PAUL FUE A VERLO', 'Y LE HIZO UN TEMA'), ('Despues', 'quien le', 'DE «JULES»', 'A «JUDE»')],
    preg=('quien le', '¿A quién le', 'cantarías vos?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'inventó', 'j': 'cambio'})
