"""679 La pieza de guitarra sin dueño."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=679, nombre='La pieza de guitarra sin dueño', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 80),
           texto='¡Una de las piezas más famosas de la guitarra no tiene dueño! Seguro la conocés: es la Romanza de la película Juegos prohibidos. El que la grabó contaba que la había escrito él, de chico. El problema: existe una grabación de alrededor de mil novecientos, ¡y él todavía no había nacido! Por eso dice: autor anónimo. ¿La sabés tocar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "a"), 2.3)
    B = (74, 30, 30)
    P.tit(tp, w, ("¿QUIÉN LA HIZO?", "NO DAN LAS CUENTAS", "DON ANÓNIMO")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(170, 60, 60))
        tp.poly([(96, 96), (372, 88), (384, 350), (106, 356)], fill=(255, 250, 234), outline=B, w=6)
        tp.text(238, 124, "ROMANZA", "arialblack", 34, B)
        tp.text(182, 156, "AUTOR:", "arialblack", 20, B)
        tp.text(284, 156, "¿¿¿???" if int(t * 3) % 2 else "_______", "arialblack", 22, (210, 50, 50))
        for f in range(2):
            y0 = 190 + f * 78
            for i in range(5):
                tp.line([(122 + f * 3, y0 + i * 10), (364 + f * 3, y0 + i * 10 - 4)], 3, (190, 170, 160))
            for i in range(9):
                x = 140 + i * 25 + f * 3
                u = (t * 2.2 + 18 - (i + f * 9)) % 18
                on = u < 1
                y = y0 + (34, 20, 6)[i % 3] - (7 if on else 0)
                c = (210, 50, 50) if on else B
                tp.ellipse(x - 8, y - 6, x + 8, y + 6, fill=c)
                tp.line([(x + 7, y), (x + 7, y - 30)], 4, c)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(255, 236, 200))
        tp.rect(40, 318, 440, 360, fill=(190, 130, 90))
        tp.line([(240, 92), (240, 316)], 5, (200, 160, 120))
        tp.text(140, 112, "1900", "arialblack", 38, (200, 60, 50))
        tp.text(340, 112, "1927", "arialblack", 38, (40, 110, 160))
        tp.rect(74, 270, 206, 320, fill=(150, 90, 56), outline=B, w=5, r=6)
        for i in range(9):
            q = (t * 3 + i * 0.7) % 6.28
            tp.line([(98 + i * 7, 250 - 14 * abs(math.cos(q))), (98 + i * 7, 250 + 14 * abs(math.cos(q)))], 5, (120, 70, 50) if i % 2 else (170, 110, 80))
        tp.rect(94, 233, 158, 267, outline=B, w=5, r=8)
        tp.line([(158, 250), (186, 250), (186, 272)], 6, B)
        tp.poly([(136, 232), (112, 176), (70, 160), (180, 134), (166, 174), (150, 228)], fill=(240, 190, 80), outline=B, w=5)
        P.notas(tp, t, 176, 220, 224, 164, 2, (200, 60, 50), 0.6)
        z = P.giro(340, 246, 1, 5 * s)
        tp.poly([z(-74, 12), z(74, 12), z(58, 62), z(-58, 62)], fill=(120, 180, 220), outline=B, w=5)
        tp.poly(P.suave([z(-72, 64), z(0, 80), z(72, 64), z(0, 94)]), fill=(150, 90, 56), outline=B, w=4)
        tp.poly(P.suave([z(-24, 14), z(6, -8), z(64, 0), z(70, 16)]), fill=(255, 250, 240), outline=B, w=4)
        h = z(-34, -2)
        tp.circle(*h, 27, fill=(244, 206, 170), outline=B, w=5)
        tp.line([(h[0] - 3, h[1] - 26), (h[0] + 5, h[1] - 36)], 5, B)
        for d in (-1, 1):
            tp.arc(h[0] + d * 10, h[1] - 3, 5, 20, 160, 3, B)
        tp.circle(h[0], h[1] + 11, 5, fill=(210, 70, 80), outline=B, w=3)
        tp.text(384, 196, "¡GUGU!", "arialblack", 20, (40, 110, 160))
    else:
        tp.rect(40, 82, 440, 360, fill=(60, 50, 90))
        tp.poly([(150, 82), (330, 82), (412, 346), (68, 346)], fill=(100, 84, 140))
        tp.ellipse(110, 326, 370, 358, fill=(140, 120, 180))
        P.figura(tp, 240, 348, 1.02, (44, 38, 60), pelo=(44, 38, 60), piel=(150, 130, 170), brazos=(40, 58), codos=(64, 50), boca=0, falda=None, largo=False, pant=(36, 30, 50), guita="criolla", ojos=False, borde=(24, 18, 36))
        y = 348 - 164 * 1.02
        tp.ellipse(240 - 58, y - 34, 240 + 58, y - 12, fill=(30, 24, 44), outline=(24, 18, 36), w=4)
        tp.poly([(240 - 32, y - 24), (240 - 26, y - 62), (240 + 26, y - 62), (240 + 32, y - 24)], fill=(30, 24, 44), outline=(24, 18, 36), w=4)
        tp.rect(240 - 30, y - 34, 240 + 30, y - 25, fill=(210, 60, 60))
        tp.text(240, y + 3, "?", "arialblack", 40, (255, 220, 110))
        P.notas(tp, t, 340, 424, 186, 130, 3, (255, 220, 110), 0.75)
        P.notas(tp, t + 1.7, 60, 120, 186, 130, 2, (255, 220, 110), 0.75)


SPEC = P.spec(
    679, "lacre", "vals", ['LA PIEZA', 'MÁS FAMOSA NO', 'TIENE DUEÑO'], 'Seguro', 'no tiene dueno', '¿¡DE NADIE!?',
    fondos=[(None, 107), ('El que la', 80), ('El problema', 87)],
    poses=[(None, 'señala'), ('no tiene dueno', 'susto'), ('Seguro', 'explica'), ('El que la', 'explica'), ('El problema', 'susto'), ('no habia nacido', 'festeja'), ('Por eso', 'explica'), ('La sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Seguro', 'El que la', 'LA ROMANZA DE', 'JUEGOS PROHIBIDOS'), ('El que la', 'existe', 'DECÍA QUE LA', 'ESCRIBIÓ DE CHICO'), ('existe', 'La sabes', 'HAY UN CILINDRO', 'DEL AÑO 1900')],
    preg=('La sabes', '¿La sabés', 'tocar?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'El problema', 'a': 'Por eso'})
