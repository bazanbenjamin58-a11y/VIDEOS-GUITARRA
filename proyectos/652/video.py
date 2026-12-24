"""652 La música de Minecraft es historia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=652, nombre='La música de Minecraft es historia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¡La música de Minecraft está guardada en la Biblioteca del Congreso! La hizo un músico alemán, Daniel Rosenfeld. En vez de batallas épicas, puso un piano tranquilo que aparece cada tanto, y te acompaña mientras ponés bloques. En dos mil veinticinco, Estados Unidos la sumó a sus grabaciones históricas. ¡Es el segundo videojuego que entra, después de Mario! ¿A vos también te da nostalgia?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "h"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("NOTA POR NOTA", "TRANQUI…", "¡AL ARCHIVO!")[k], AC, m=46)
    s = math.sin(t * 2.2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 110))
        tp.rect(28, 316, 452, 360, fill=(120, 80, 60))
        tp.rect(226, 112, 432, 262, fill=(40, 44, 60), outline=B, w=6, r=8)
        tp.rect(238, 124, 420, 250, fill=(24, 30, 46))
        for i in range(6):
            tp.line([(238, 124 + i * 21), (420, 124 + i * 21)], 1.5, (60, 70, 96))
        N = ((0, 3), (2, 1), (3, 4), (5, 2), (6, 0), (7, 3), (8, 5), (9, 1))
        c_ = (t * 1.6) % 10
        for i, (a, b) in enumerate(N):
            tp.rect(242 + a * 17.6, 126 + b * 21, 242 + a * 17.6 + 26, 126 + b * 21 + 16, fill=(255, 220, 120) if a <= c_ < a + 1.5 else (110, 210, 130), r=2)
        tp.line([(240 + c_ * 17.6, 124), (240 + c_ * 17.6, 250)], 3, WHITE)
        tp.rect(312, 262, 346, 292, fill=(40, 44, 60), outline=B, w=4)
        tp.rect(196, 292, 446, 316, fill=(170, 116, 76), outline=B, w=5)
        P.teclado(tp, 222, 274, 408, 292, 14, [int(t * 3) % 14], (110, 210, 130), B)
        P.figura(tp, 122, 354, 1.1, (90, 160, 110), pelo=(120, 84, 50), brazos=(26, 74), codos=(30, 10), boca=0.4, falda=None, largo=False, pant=(60, 70, 110), borde=B)
        yy = 354 - 178 * 1.1
        tp.arc(122, yy, 36, 180, 360, 9, (40, 44, 60))
        for d in (-1, 1):
            tp.rect(122 + d * 35 - 9, yy - 8, 122 + d * 35 + 9, yy + 20, fill=(230, 80, 70), outline=B, w=4, r=5)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(255, 190, 130))
        tp.rect(28, 82, 452, 150, fill=(150, 150, 210))
        tp.rect(28, 150, 452, 200, fill=(220, 160, 170))
        tp.rect(356, 168, 412, 224, fill=(255, 240, 170))
        o = (t * 9) % 480
        for x, y in ((60, 104), (250, 120), (400, 98)):
            xx = 28 + (x - 28 + o) % 380
            tp.rect(xx, y, xx + 44, y + 14, fill=(246, 236, 240))
        h_ = (2, 3, 2, 1, 1, 1, 2, 2, 3, 4)
        z = 42.4
        for i, h in enumerate(h_):
            x = 28 + i * z
            for j in range(h):
                y = 360 - (j + 1) * 34
                tp.rect(x, y, x + z, y + 34, fill=(146, 100, 66), outline=(116, 76, 50), w=2)
                for q in range(3):
                    tp.rect(x + 6 + (q * 13 + j * 5) % 30, y + 8 + (q * 11) % 20, x + 12 + (q * 13 + j * 5) % 30, y + 14 + (q * 11) % 20, fill=(120, 80, 52))
            y = 360 - h * 34
            tp.rect(x, y, x + z, y + 11, fill=(96, 176, 80), outline=(66, 136, 60), w=2)
        x, y = 196, 326
        tp.rect(x - 15, y - 26, x - 1, y, fill=(60, 80, 170), outline=B, w=3)
        tp.rect(x + 1, y - 26, x + 15, y, fill=(60, 80, 170), outline=B, w=3)
        tp.rect(x - 16, y - 62, x + 16, y - 24, fill=(90, 190, 190), outline=B, w=3)
        tp.poly([(x + 12, y - 60), (x + 46, y - 66), (x + 47, y - 54), (x + 12, y - 48)], fill=(236, 190, 150), outline=B, w=3)
        tp.rect(x - 18, y - 98, x + 18, y - 62, fill=(236, 190, 150), outline=B, w=3)
        tp.rect(x - 18, y - 98, x + 18, y - 86, fill=(110, 74, 50), outline=B, w=3)
        tp.rect(x + 1, y - 82, x + 6, y - 76, fill=B)
        tp.rect(x + 11, y - 82, x + 16, y - 76, fill=B)
        tp.rect(x + 46, y - 74 + 3 * s, x + 76, y - 44 + 3 * s, fill=(146, 100, 66), outline=B, w=3)
        tp.rect(x + 46, y - 74 + 3 * s, x + 76, y - 64 + 3 * s, fill=(96, 176, 80), outline=B, w=3)
        for i in range(4):
            u = (t * 0.28 + i / 4) % 1
            xx, yy = 70 + i * 74 + 12 * math.sin(u * 6), 226 - 90 * u
            c = (250, 246, 230)
            tp.rect(xx - 8, yy, xx + 6, yy + 12, fill=c)
            tp.rect(xx + 2, yy - 28, xx + 6, yy + 4, fill=c)
            tp.rect(xx + 6, yy - 28, xx + 16, yy - 22, fill=c)
    else:
        tp.rect(28, 82, 452, 360, fill=(110, 70, 48))
        for j in range(3):
            y = 166 + j * 92
            tp.rect(28, y, 452, y + 11, fill=(170, 116, 76), outline=B, w=3)
        for i in range(17):
            if i in (5, 6, 7, 8, 9, 10, 11):
                continue
            h = 56 + (i * 17) % 20
            tp.rect(34 + i * 24.4, 166 - h, 55 + i * 24.4, 166, fill=((200, 70, 60), (230, 180, 80), (70, 130, 170), (90, 150, 100))[i % 4], outline=B, w=3)
            tp.rect(34 + i * 24.4, 350 - h, 55 + i * 24.4, 350, fill=((90, 150, 100), (200, 70, 60), (230, 180, 80), (70, 130, 170))[i % 4], outline=B, w=3)
        for i, (x, c, n) in enumerate(((124, (220, 60, 60), "1º"), (330, (96, 176, 80), "2º"))):
            y = 258 if i == 0 else 258 - 46 * max(0, math.cos(min(1, P.tramo(t, TT, "h", 1.2, 2.4) * 1.2) * math.pi / 2))
            tp.rect(x - 54, y - 80, x + 54, y, fill=c, outline=B, w=5, r=6)
            tp.rect(x - 40, y - 68, x + 40, y - 22, fill=(252, 246, 226), outline=B, w=3)
            tp.text(x, y - 45, n, "arialblack", 31, B)
            tp.rect(x - 34, y - 14, x + 34, y, fill=(60, 50, 50))
        tp.text(241, 132 + 3 * s, "¡HISTÓRICO!", "arialblack", 19, (255, 226, 140))


SPEC = P.spec(
    652, "verde", "lofi", ['LA MÚSICA DE', 'MINECRAFT YA', 'ES HISTORIA'], 'La hizo', 'Biblioteca', '¿¡EN EL CONGRESO!?',
    fondos=[(None, 99), ('En vez de', 160), ('En dos mil', 107)],
    poses=[(None, 'señala'), ('Biblioteca', 'susto'), ('La hizo', 'explica'), ('En vez de', 'explica'), ('En dos mil', 'explica'), ('segundo', 'festeja'), ('A vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La hizo', 'En vez de', 'DANIEL ROSENFELD,', '«C418»'), ('En vez de', 'En dos mil', 'UN PIANO SUAVE,', 'CADA TANTO'), ('En dos mil', 'A vos', '2025: GRABACIÓN', 'HISTÓRICA')],
    preg=('A vos', '¿También te da', 'nostalgia?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'En vez de', 'h': 'En dos mil'})
