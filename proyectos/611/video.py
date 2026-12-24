"""611 La rana en el bolsillo de Grieg."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=611, nombre='La rana en el bolsillo de Grieg', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Este compositor salía al escenario con una rana en el bolsillo! Era una ranita de la suerte, y la frotaba antes de cada concierto. Es Edvard Grieg, el noruego de En la gruta del rey de la montaña. En su casa, que hoy es un museo, todavía están la rana, un chanchito y un trol. ¿Vos tenés algún amuleto para tocar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "c"), 2.3)
    B = (30, 54, 44)
    P.tit(tp, w, ("UNA CARICIA Y A TOCAR", "EDVARD GRIEG", "SUS TRES AMULETOS")[k], AC, m=44)
    s = math.sin(t * 2.4)

    def rana(x, y, e, sal=0.0):
        y -= sal
        V, V2 = (110, 200, 90), (190, 236, 150)
        for d in (-1, 1):
            tp.ellipse(x + d * 40 * e - 26 * e, y - 40 * e, x + d * 40 * e + 26 * e, y, fill=V, outline=B, w=5)
            for j in (-1, 0, 1):
                tp.circle(x + d * 50 * e + j * 11 * e, y, 6 * e, fill=V, outline=B, w=3)
        tp.ellipse(x - 44 * e, y - 84 * e, x + 44 * e, y - 2 * e, fill=V, outline=B, w=5)
        tp.ellipse(x - 28 * e, y - 46 * e, x + 28 * e, y - 6 * e, fill=V2)
        for d in (-1, 1):
            tp.circle(x + d * 24 * e, y - 84 * e, 17 * e, fill=V, outline=B, w=5)
            tp.circle(x + d * 24 * e, y - 86 * e, 10 * e, fill=WHITE)
            tp.circle(x + d * 24 * e + 2 * s, y - 85 * e, 5 * e, fill=B)
        tp.arc(x, y - 66 * e, 22 * e, 20, 160, 5, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(214, 236, 214))
        tp.rect(28, 226, 452, 360, fill=(60, 70, 96))
        for i in range(9):
            tp.line([(28 + i * 53, 228), (28 + i * 53, 358)], 2, (74, 86, 114))
        rana(240, 300 - 8 * s, 1.42)
        tp.rect(120, 258, 360, 350, fill=(74, 86, 116), outline=B, w=6, r=14)
        for i in range(11):
            tp.line([(134 + i * 20, 270), (145 + i * 20, 270)], 3, (190, 200, 224))
        x, y = 318 + 16 * s, 150 + 6 * abs(s)
        tp.line([(x + 110, y - 40), (x + 34, y - 10)], 42, B)
        tp.line([(x + 110, y - 40), (x + 34, y - 10)], 32, (60, 70, 96))
        for j in range(4):
            tp.line([(x + 22 - j * 2, y - 24 + j * 12), (x - 26 + j * 3, y - 14 + j * 14)], 17, B)
        for j in range(4):
            tp.line([(x + 22 - j * 2, y - 24 + j * 12), (x - 26 + j * 3, y - 14 + j * 14)], 11, (244, 206, 170))
        tp.circle(x + 24, y - 6, 24, fill=(244, 206, 170), outline=B, w=4)
        tp.circle(x + 20, y - 6, 19, fill=(244, 206, 170))
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            P.corazon(tp, 110 - 24 * math.sin(i * 2), 220 - 90 * u, 9 + 5 * u, (230, 90, 110))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 240))
        tp.poly([(28, 250), (100, 128), (164, 226), (250, 104), (340, 230), (398, 150), (452, 226), (452, 300), (28, 300)], fill=(120, 150, 180), outline=B, w=4)
        for x, y in ((100, 128), (250, 104), (398, 150)):
            tp.poly([(x, y), (x + 22, y + 34), (x + 8, y + 28), (x - 4, y + 38), (x - 20, y + 32)], fill=WHITE)
        tp.rect(28, 290, 452, 360, fill=(90, 160, 200))
        for i in range(8):
            x = 40 + (i * 57 + t * 12) % 396
            tp.line([(x, 306 + (i % 3) * 16), (x + 26, 306 + (i % 3) * 16)], 4, (170, 214, 236))
        tp.ellipse(130, 326, 350, 372, fill=(96, 150, 90), outline=B, w=4)
        P.figura(tp, 240, 346, 1.08, (60, 70, 96), pelo=(236, 232, 226), brazos=(92 + 12 * s, 92 - 12 * s), codos=(36, 36), boca=0.0, falda=None, largo=False, pant=(50, 56, 76), borde=B, barba=None)
        tp.line(P.suave([(218, 178), (229, 172), (240, 177), (251, 172), (262, 178)])[:-6], 11, B)
        tp.line(P.suave([(218, 178), (229, 172), (240, 177), (251, 172), (262, 178)])[:-6], 7, (236, 232, 226))
        P.notas(tp, t, 60, 150, 130, 270, 4, (30, 90, 70), 0.95)
        P.notas(tp, t + 1.3, 330, 420, 130, 270, 4, (30, 90, 70), 0.95)
    else:
        tp.rect(28, 82, 452, 360, fill=(236, 226, 200))
        for x0, x1 in ((40, 170), (176, 304), (310, 440)):
            tp.rect(x0, 118, x1, 330, fill=(206, 226, 214), outline=(170, 120, 70), w=7, r=6)
        tp.rect(34, 322, 446, 346, fill=(170, 120, 70), outline=B, w=4, r=4)
        rana(105, 312, 0.98, 10 * abs(s))
        x, y = 240, 276
        for d in (-1, 1):
            tp.rect(x + d * 24 - 9, y + 12, x + d * 24 + 9, y + 38, fill=(246, 160, 170), outline=B, w=4, r=4)
        tp.ellipse(x - 50, y - 48, x + 50, y + 28, fill=(250, 176, 184), outline=B, w=5)
        for d in (-1, 1):
            tp.poly([(x + d * 14, y - 46), (x + d * 38, y - 66), (x + d * 38, y - 34)], fill=(246, 150, 164), outline=B, w=4)
            tp.circle(x + d * 18, y - 20, 4, fill=B)
        tp.ellipse(x - 17, y - 12, x + 17, y + 12, fill=(246, 150, 164), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(x + d * 6, y, 3, fill=B)
        tp.line([(x + 10, y + 8), (x + 34, y + 18 + 2 * s)], 4, (40, 120, 60))
        for a in range(4):
            q = math.radians(45 + a * 90)
            tp.circle(x + 38 + 6 * math.cos(q), y + 20 + 2 * s + 6 * math.sin(q), 6, fill=(70, 180, 90), outline=B, w=2)
        x, y = 375, 314
        tp.poly(P.suave([(x - 44, y), (x - 40, y - 70), (x, y - 88), (x + 40, y - 70), (x + 44, y)]), fill=(150, 110, 70), outline=B, w=5)
        tp.poly(P.suave([(x - 30, y - 76), (x - 44, y - 124), (x - 14, y - 150), (x + 14, y - 150), (x + 44, y - 124), (x + 30, y - 76)]), fill=(196, 160, 120), outline=B, w=5)
        for j in range(7):
            q = math.radians(200 + j * 23)
            tp.line([(x + 34 * math.cos(q), y - 122 + 26 * math.sin(q)), (x + 50 * math.cos(q + 0.1 * s), y - 122 + 46 * math.sin(q + 0.1 * s))], 8, (90, 60, 40))
        for d in (-1, 1):
            tp.circle(x + d * 15, y - 122, 8, fill=WHITE, outline=B, w=3)
            tp.circle(x + d * 15, y - 122, 3.4, fill=B)
        tp.ellipse(x - 11, y - 116, x + 11, y - 92, fill=(226, 150, 120), outline=B, w=4)
        tp.arc(x, y - 96, 18, 25, 155, 4, B)


SPEC = P.spec(
    611, "verde", "vals", ['TOCABA CON', 'UNA RANA EN', 'EL BOLSILLO'], 'Era una', 'bolsillo', '¿¡UNA RANA!?',
    fondos=[(None, 91), ('Edvard Grieg', 123), ('En su casa', 101)],
    poses=[(None, 'señala'), ('bolsillo', 'susto'), ('Era una', 'explica'), ('Edvard Grieg', 'explica'), ('En su casa', 'festeja'), ('Vos tenes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era una', 'Edvard Grieg', 'SU RANITA', 'DE LA SUERTE'), ('Edvard Grieg', 'En su casa', 'EDVARD GRIEG,', 'DE NORUEGA'), ('En su casa', 'Vos tenes', 'SIGUEN AHÍ:', 'RANA, CHANCHO Y TROL')],
    preg=('Vos tenes', '¿Tenés algún', 'amuleto?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'Edvard Grieg', 'c': 'En su casa'})
