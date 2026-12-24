"""580 El himno de la Champions viene de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=580, nombre='El himno de la Champions viene de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 60),
           texto='¡El himno de la Champions viene de una coronación de la Biblia! Tony Britten lo hizo en mil novecientos noventa y dos, inspirado en Zadok el sacerdote, que Händel escribió para coronar a un rey inglés. ¿Y esa letra? Sale de Primera de Reyes: el día en que ungieron rey a Salomón. ¿Se te pone la piel de gallina?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("h", "r"), 2.3)
    B = (26, 32, 50)
    P.tit(tp, w, ("NOCHE DE CHAMPIONS", "CORONACIÓN INGLESA", "SALOMÓN, REY")[k], AC, m=36)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(24, 40, 110))
        for i in range(16):
            tp.circle(40 + (i * 83) % 400, 92 + (i * 37) % 80, 1.8 + abs(math.sin(t * 2 + i)), fill=WHITE)
        for d in (-1, 1):
            tp.line([(240 + d * 180, 92), (240 + d * 180, 238)], 9, (90, 110, 170))
            for i in range(3):
                for j in range(2):
                    tp.circle(240 + d * (164 + j * 22), 100 + i * 17, 7, fill=(255, 250, 220), outline=(90, 110, 170), w=2)
            tp.poly([(240 + d * 176, 116), (240 + d * 40, 312), (240 + d * 150, 312)], fill=(46, 70, 150))
        tp.rect(28, 236, 452, 262, fill=(60, 80, 150))
        for i in range(26):
            tp.circle(38 + i * 16, 246 + (i % 2) * 8 - 3 * abs(math.sin(t * 6 + i)), 6.4, fill=((250, 200, 90), (240, 240, 250), (220, 80, 80))[i % 3])
        tp.rect(28, 262, 452, 360, fill=(60, 160, 90))
        for i in range(4):
            tp.poly([(60 + i * 106, 262), (113 + i * 106, 262), (113 + i * 106 + (i - 1.5) * 24, 360), (60 + i * 106 + (i - 2) * 24, 360)], fill=(76, 178, 104)) if 28 <= 60 + i * 106 + (i - 2) * 24 and 113 + i * 106 + (i - 1.5) * 24 <= 452 else None
        for i in range(6):
            x = 90 + i * 60
            P.monigote(tp, x, 346, 0.66, (240, 240, 250) if i % 2 else (206, 50, 60), pelo=((40, 30, 30), (150, 100, 60), (90, 60, 40))[i % 3], piel=((238, 194, 158), (120, 80, 58), (200, 150, 116))[i % 3], brazos=(14, 14), boca=0.6 * abs(math.sin(t * 3 + i)), borde=B)
        x, y = 240, 160 + 4 * s
        tp.poly(P.suave([(x - 34, y - 46), (x - 30, y + 2), (x - 10, y + 26), (x - 12, y + 44), (x + 12, y + 44), (x + 10, y + 26), (x + 30, y + 2), (x + 34, y - 46)]), fill=(226, 232, 242), outline=B, w=5)
        for d in (-1, 1):
            tp.arc(x + d * 38, y - 18, 22, 90 if d < 0 else -90, 270 if d < 0 else 90, 11, B)
            tp.arc(x + d * 38, y - 18, 22, 90 if d < 0 else -90, 270 if d < 0 else 90, 5, (226, 232, 242))
        tp.rect(x - 24, y + 42, x + 24, y + 56, fill=(190, 200, 216), outline=B, w=4, r=3)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(150, 50, 60))
        for x in (28, 392):
            tp.poly([(x, 82), (x + 60, 82), (x + (46 if x < 100 else 60), 316), (x + (0 if x < 100 else 14), 316)], fill=(190, 70, 76), outline=B, w=3)
        tp.rect(28, 316, 452, 360, fill=(120, 84, 60), outline=B, w=4)
        tp.poly([(98, 316), (170, 316), (184, 360), (84, 360)], fill=(206, 60, 60))
        P.figura(tp, 134, 346, 1.0, (70, 90, 170), pelo=(236, 232, 224), brazos=(18, 18), falda=None, largo=True, pant=(240, 236, 228), faja=(255, 214, 90), corona=(255, 214, 90), borde=B)
        P.figura(tp, 318, 350, 1.04, (190, 60, 50), pelo=(240, 236, 228), brazos=(110 + 26 * s, 110 - 26 * s), codos=(16, 16), boca=0.4, falda=None, largo=True, pant=(240, 236, 228), borde=B)
        tp.poly([(312, 214), (324, 214), (331, 244), (318, 252), (305, 244)], fill=WHITE, outline=B, w=3)
        P.notas(tp, t, 196, 270, 110, 250, 5, (255, 220, 130), 1.0)
        P.notas(tp, t + 1, 380, 440, 110, 230, 2, (255, 220, 130), 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 214, 140))
        P.rayos(tp, 240, 196, 92, 110, 22, (255, 236, 180), t * 0.4, 9)
        for x in (58, 422):
            tp.rect(x - 24, 104, x + 24, 316, fill=(236, 196, 130), outline=B, w=4)
            tp.rect(x - 29, 92, x + 29, 108, fill=(214, 160, 90), outline=B, w=4)
        tp.rect(28, 312, 452, 360, fill=(190, 130, 84), outline=B, w=4)
        P.figura(tp, 268, 352, 0.86, (70, 90, 170), pelo=(60, 40, 34), piel=(200, 146, 108), brazos=(24, 24), boca=0.3, falda="larga", largo=False, faja=(255, 206, 90), corona=(255, 206, 90) if (t > TT["s"] if TT else (t % 2.3) > 1.1) else None, borde=B)
        z = P.figura(tp, 146, 350, 1.06, (246, 240, 226), pelo=(220, 216, 210), piel=(214, 164, 126), brazos=(20, 128), codos=(20, 24), barba=(220, 216, 210), falda="larga", panio=(246, 240, 226), faja=(170, 60, 60), borde=B)
        hx, hy = z[1]
        c = P.giro(hx, hy, 1, 78)
        tp.poly(P.suave([c(-6, 12), c(-12, -8), c(-4, -30), c(10, -50), c(20, -46), c(10, -26), c(8, -4), c(4, 12)]), fill=(214, 170, 110), outline=B, w=4)
        for i in range(4):
            u = (t * 0.9 + i / 4) % 1
            ox, oy = c(17, -50)
            tp.ellipse(ox - 3, min(330, oy + 40 * u), ox + 4, min(334, oy + 9 + 40 * u), fill=(255, 226, 110), outline=B, w=1.6)
        P.trompeta(tp, 366, 200 + 3 * s, 0.6, (255, 206, 90), B, -20)
        P.notas(tp, t, 316, 396, 104, 170, 3, (190, 60, 50), 0.9)


SPEC = P.spec(
    580, "azul", "epica", ['EL HIMNO DE LA', 'CHAMPIONS NACIÓ', 'EN LA BIBLIA'], 'noventa', 'Biblia', '¿¡LA BIBLIA!?',
    fondos=[(None, 103), ('sacerdote', 91), ('Primera', 153)],
    poses=[(None, 'señala'), ('Biblia', 'susto'), ('noventa', 'explica'), ('sacerdote', 'explica'), ('Salomon', 'festeja'), ('piel de', 'señala')],
    dibujo=dibujo,
    tarjetas=[('noventa', 'sacerdote', 'TONY BRITTEN,', 'AÑO 1992'), ('sacerdote', 'Primera', 'HÄNDEL, 1727:', 'ZADOK THE PRIEST'), ('Primera', 'piel de', '1 REYES 1:39:', '«¡VIVA EL REY!»')],
    preg=('piel de', '¿Se te pone la', 'piel de gallina?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'h': 'sacerdote', 'r': 'Primera', 's': 'Salomon'})
