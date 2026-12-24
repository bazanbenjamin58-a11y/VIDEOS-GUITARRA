"""645 El fracaso que cambió la música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=645, nombre='El fracaso que cambió la música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 76),
           texto='¡Este fracaso cambió la música! En mil novecientos ochenta, Roland sacó una batería electrónica, la ochocientos ocho. No sonaba a batería de verdad, y vendió poco. Encima usaba transistores fallados, y cuando se acabaron, dejaron de fabricarla. ¿Y entonces? Las usadas se vendían baratísimas, las compraron los pibes del hip hop, ¡y ese bombo hoy suena en todos lados! ¿Lo reconocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("f", "u"), 2.3)
    P.tit(tp, w, ("NO SUENA A BATERÍA", "¡FALLADO!", "¡BUUUM!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    B = (12, 22, 40)
    if k == 0:
        tp.rect(44, 128, 436, 330, fill=(40, 42, 48), outline=(190, 200, 214), w=5, r=10)
        tp.text(110, 152, "TR-808", "arialblack", 24, (255, 140, 60))
        for i in range(11):
            x = 68 + i * 34.4
            for j in range(2):
                y = 186 + j * 34
                tp.circle(x, y, 12, fill=((226, 226, 220), (255, 150, 60))[j if i % 3 else 0], outline=B, w=3)
                a = i * 0.9 + j * 2 + 0.3 * s
                tp.line([(x, y), (x + 9 * math.cos(a), y + 9 * math.sin(a))], 3, B)
        n = int(t * 7) % 16
        C = ((230, 60, 50), (255, 150, 50), (255, 220, 80), (240, 240, 236))
        for i in range(16):
            x = 60 + i * 23.2
            tp.rect(x, 262, x + 18, 304, fill=C[i // 4], outline=B, w=2.5, r=3)
            tp.circle(x + 9, 252, 4.5, fill=(255, 60, 60) if i == n else (90, 40, 40))
        tp.text(240, 108, "TIC  TOC  BUM", "arialblack", 23, (190, 220, 240))
    elif k == 1:
        x, y = 176, 206 + 3 * s
        for i in range(3):
            tp.line([(x - 30 + i * 30, y + 48), (x - 40 + i * 40, y + 142)], 9, (200, 210, 220))
        tp.poly([(x - 72, y + 52), (x - 72, y - 20)] + [(x + 72 * math.cos(math.pi + i * math.pi / 14), y - 20 + 74 * math.sin(math.pi + i * math.pi / 14)) for i in range(15)] + [(x + 72, y + 52)], fill=(50, 54, 66), outline=(190, 200, 214), w=5)
        for d in (-1, 1):
            q = P.giro(x + d * 24, y - 28, 1, 0)
            tp.line([q(-9, -9), q(9, 9)], 6, WHITE)
            tp.line([q(9, -9), q(-9, 9)], 6, WHITE)
        tp.arc(x, y + 32, 18, 200, 340, 6, WHITE)
        z = P.giro(x + 46, y - 66, 1, 38)
        tp.poly([z(-30, -11), z(30, -11), z(30, 11), z(-30, 11)], fill=(250, 210, 160), outline=B, w=3)
        for i in range(3):
            tp.circle(*z(-6 + i * 6, 0), 2, fill=B)
        P.figura(tp, 372, 352, 1.02, (240, 240, 246), pelo=(60, 44, 40), brazos=(62, 40), codos=(40, 30), boca=0.7, falda=None, largo=False, pant=(60, 70, 100), lentes=True, borde=B)
        tp.text(330, 118 + 4 * s, "¡PERFECTO!", "arialblack", 25, (120, 240, 170))
    else:
        g = abs(math.sin(t * 4))
        tp.rect(150, 96, 330, 350, fill=(30, 32, 42), outline=(190, 200, 214), w=5, r=12)
        tp.circle(240, 140, 26, fill=(70, 74, 90), outline=(190, 200, 214), w=4)
        tp.circle(240, 260, 74 + 5 * g, fill=(70, 74, 90), outline=(190, 200, 214), w=5)
        tp.circle(240, 260, 52 + 6 * g, fill=(48, 50, 64), outline=(120, 130, 150), w=3)
        tp.circle(240, 260, 24 + 7 * g, fill=(255, 140, 60), outline=B, w=4)
        for i in range(3):
            r = 92 + i * 22 + 12 * g
            for d in (-1, 1):
                tp.arc(240, 260, r, (-26 if d > 0 else 154), (26 if d > 0 else 206), 6, ((80, 220, 255), (150, 160, 255), (255, 120, 210))[i])
        for i, x in enumerate((86, 394)):
            P.figura(tp, x, 354 - 8 * g, 0.92, ((230, 70, 80), (255, 206, 70))[i], pelo=(30, 24, 28), piel=((150, 98, 70), (120, 78, 56))[i], brazos=((40, 140), (140, 40))[i], codos=(20, 20), boca=0.9, falda=None, largo=False, pant=((60, 80, 150), (60, 60, 76))[i], borde=B, lentes=i == 1)
            yy = 354 - 8 * g - 196 * 0.92
            tp.poly([(x - 26, yy + 8)] + [(x + 26 * math.cos(math.pi + j * math.pi / 10), yy + 8 + 28 * math.sin(math.pi + j * math.pi / 10)) for j in range(11)] + [(x + (40 if i == 0 else 26), yy + 12), (x - (26 if i == 0 else 40), yy + 12)], fill=((40, 60, 130), (220, 60, 70))[i], outline=B, w=4)


SPEC = P.spec(
    645, "cian", "lofi", ['ESTE FRACASO', 'CAMBIÓ LA', 'MÚSICA'], 'En mil', 'fracaso', '¿¡UN FRACASO!?',
    fondos=[(None, 87), ('Encima', 111), ('Las usadas', 86)],
    poses=[(None, 'señala'), ('fracaso', 'susto'), ('En mil', 'explica'), ('vendio poco', 'susto'), ('Encima', 'explica'), ('Las usadas', 'explica'), ('ese bombo', 'festeja'), ('Lo reconoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'Encima', 'ROLAND TR-808,', 'AÑO 1980'), ('Encima', 'Y entonces', 'USABA PIEZAS', 'FALLADAS'), ('Y entonces', 'Lo reconoces', 'USADA Y BARATA:', '¡HIP HOP!')],
    preg=('Lo reconoces', '¿Reconocés', 'ese bombo?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'Encima', 'u': 'Y entonces'})
