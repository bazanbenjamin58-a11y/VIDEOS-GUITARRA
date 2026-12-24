"""670 El instrumento que nació en la guerra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=670, nombre='El instrumento que nació en la guerra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 78),
           texto='¡Este instrumento nació de los ruidos de la guerra! Maurice Martenot era chelista, y en la Primera Guerra fue operador de radio. Los aparatos chillaban, ¡y esos chillidos tenían notas! En mil novecientos veintiocho presentó las ondas Martenot: se tocan moviendo un anillo sobre un hilo. ¿Quién las usa hoy? El guitarrista de Radiohead. ¿Te suena a fantasma?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "r"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¡PIIII-UUUU!", "UN ANILLO, UN HILO", "¡UUUUH!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(110, 100, 90))
        tp.rect(34, 326, 446, 360, fill=(80, 66, 54))
        P.figura(tp, 128, 352, 1.06, (110, 120, 80), pelo=(70, 46, 34), brazos=(24, 72), codos=(20, 14), boca=-0.2, falda=None, largo=False, pant=(90, 100, 70), borde=B)
        tp.arc(128, 176, 36, 180, 360, 8, B)
        for d in (-1, 1):
            tp.ellipse(128 + d * 35 - 10, 170, 128 + d * 35 + 10, 200, fill=(60, 50, 60), outline=B, w=4)
        tp.rect(222, 224, 426, 336, fill=(130, 90, 60), outline=B, w=6, r=6)
        for i in range(3):
            a = t * (1 + i) + i
            x, y = 258 + i * 48, 306
            tp.circle(x, y, 15, fill=(60, 46, 40), outline=B, w=3)
            tp.line([(x, y), (x + 13 * math.cos(a), y + 13 * math.sin(a))], 4, (255, 226, 150))
        tp.rect(238, 238, 376, 280, fill=(30, 50, 40), outline=B, w=4)
        tp.line([(242 + i * 4.3, 259 + 15 * math.sin(i * (0.35 + 0.25 * math.sin(t * 1.5)) + t * 9)) for i in range(31)], 4, (130, 255, 160))
        for i in range(2):
            tp.rect(388 + i * 18, 238, 400 + i * 18, 278, fill=(255, 200, 110), outline=B, w=3, r=5)
        tp.line([(400, 224), (412, 120)], 5, B)
        P.notas(tp, t, 210, 390, 126, 200, 5, (220, 140, 255), 0.95)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(240, 226, 206))
        u = 0.5 + 0.5 * math.sin(t * 1.5)
        x = 100 + 280 * u
        P.onda(tp, 60, 420, 134, 27, t, (150, 50, 160), 6, 0.03 + 0.09 * u, 0)
        tp.rect(48, 256, 432, 346, fill=(140, 90, 60), outline=B, w=6, r=6)
        P.teclado(tp, 60, 270, 420, 340, 15, [int(15 * (x - 60) / 360)], (220, 140, 255), B)
        for d in (56, 424):
            tp.circle(d, 236, 9, fill=(214, 190, 120), outline=B, w=3)
        tp.line([(56, 236), (424, 236)], 4, B)
        tp.line([(x + 40, 198 - 26), (x + 8, 220)], 33, B)
        tp.line([(x + 40, 198 - 26), (x + 8, 220)], 24, (244, 206, 170))
        tp.line([(x + 8, 220), (x, 246)], 27, B)
        tp.line([(x + 8, 220), (x, 246)], 18, (244, 206, 170))
        tp.circle(x + 3, 236, 15, outline=(255, 200, 70), w=8)
        tp.circle(x + 3, 236, 19, outline=B, w=2)
    else:
        tp.rect(34, 82, 446, 360, fill=(40, 26, 74))
        for x, c in ((110, (90, 60, 160)), (380, (160, 60, 130))):
            tp.poly([(x - 14, 82), (x + 14, 82), (x + 66, 330), (x - 66, 330)], fill=(56, 38, 100) if x < 200 else (66, 36, 92))
        tp.rect(34, 330, 446, 360, fill=(24, 16, 44))
        P.figura(tp, 172, 354, 1.08, (60, 60, 76), pelo=(30, 24, 30), brazos=(26, 60), codos=(30, 24), boca=0.0, falda=None, largo=False, pant=(50, 50, 80), borde=(14, 8, 26))
        y = 354 - 176 * 1.08
        tp.poly([(138, y + 12), (142, y - 24), (172, y - 36), (204, y - 22), (208, y + 16), (194, y + 2), (182, y + 22), (168, y + 4), (156, y + 24), (148, y + 6)], fill=(30, 24, 30), outline=(14, 8, 26), w=4)
        tp.rect(214, 258, 420, 286, fill=(140, 90, 60), outline=(14, 8, 26), w=5, r=4)
        P.teclado(tp, 222, 240, 412, 260, 12, [int(6 + 5 * s)], (220, 140, 255), (14, 8, 26))
        for x in (232, 404):
            tp.line([(x, 286), (x, 354)], 8, (14, 8, 26))
        for i, (x, y0, e) in enumerate(((330, 166, 1.0), (92, 150, 0.62))):
            y = y0 + 8 * math.sin(t * 2 + i * 2)
            P0 = [(x + 40 * e * math.cos(math.pi + j * math.pi / 14), y - 6 * e + 46 * e * math.sin(math.pi + j * math.pi / 14)) for j in range(15)]
            P0 += [(x + (40 - j * 13.3) * e, y + (54 + (12 if j % 2 else 0) + 4 * math.sin(t * 5 + j)) * e) for j in range(7)]
            tp.poly(P0, fill=(236, 230, 252), outline=(14, 8, 26), w=5 * e)
            for d in (-1, 1):
                tp.ellipse(x + d * 14 * e - 5 * e, y - 14 * e, x + d * 14 * e + 5 * e, y + 2 * e, fill=(40, 26, 74))
            tp.ellipse(x - 8 * e, y + 10 * e, x + 8 * e, y + (24 + 4 * s) * e, fill=(40, 26, 74))


SPEC = P.spec(
    670, "violeta", "lofi", ['NACIÓ DE LOS', 'RUIDOS DE', 'LA GUERRA'], 'Maurice', 'ruidos', '¿¡DE LA GUERRA!?',
    fondos=[(None, 148), ('En mil nov', 87), ('Quien las', 89)],
    poses=[(None, 'señala'), ('ruidos', 'susto'), ('Maurice', 'explica'), ('Los aparatos', 'susto'), ('En mil nov', 'explica'), ('un anillo', 'explica'), ('Radiohead', 'festeja'), ('Te suena', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Maurice', 'En mil nov', 'MARTENOT: CHELO', 'Y RADIO'), ('En mil nov', 'Quien las', 'ONDAS MARTENOT,', 'AÑO 1928'), ('Quien las', 'Te suena', 'LAS USA JONNY', 'GREENWOOD')],
    preg=('Te suena', '¿Te suena', 'a fantasma?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'En mil novecientos v', 'r': 'Quién las'})
