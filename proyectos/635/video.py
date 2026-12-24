"""635 La canción sin letra que prohibieron."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=635, nombre='La canción sin letra que prohibieron', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 72),
           texto='¡Prohibieron esta canción, y no tiene ni una palabra! Se llama Rumble, es de Link Wray, y es pura guitarra. ¿Qué tenía de malo? En la calle, rumble quería decir pelea de pandillas, y varias radios tuvieron miedo de que armara lío. ¿Y ese sonido roto? Cuentan que agujereó el parlante con un lápiz. ¡Fue un éxito igual! ¿Qué tema subís al máximo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "l"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("SIN LETRA… ¡PROHIBIDA!", "¿¿PELEA??", "UN LÁPIZ Y LISTO")[k], AC, m=42)
    s = math.sin(t * 2.6)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 196))
        P.figura(tp, 134, 352, 1.08, (40, 40, 48), pelo=(28, 22, 24), brazos=(20, 20), codos=(20, 20), boca=0.0, falda=None, largo=False, pant=(60, 66, 90), guita="electrica", lentes=True, borde=B)
        x, y = 350, 226
        tp.poly(P.suave([(x - 74, y - 40), (x - 40, y - 76), (x + 40, y - 76), (x + 74, y - 40), (x + 74, y + 34), (x + 34, y + 62), (x - 34, y + 62), (x - 74, y + 34)]), fill=WHITE, outline=B, w=5)
        tp.poly([(x - 60, y + 40), (x - 92, y + 70), (x - 36, y + 58)], fill=WHITE, outline=B, w=5)
        tp.poly([(x - 60, y + 34), (x - 40, y + 54), (x - 30, y + 46), (x - 50, y + 26)], fill=WHITE)
        for i in range(3):
            tp.circle(x - 34 + i * 34, y - 8 + 6 * math.sin(t * 4 + i), 9, fill=(170, 160, 170))
        tp.circle(x, y - 6, 60, outline=(220, 40, 50), w=11)
        tp.line([(x - 42, y - 48), (x + 42, y + 36)], 11, (220, 40, 50))
        tp.text(x, 326, "0 PALABRAS", "arialblack", 25, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(120, 100, 130))
        tp.rect(44, 318, 446, 360, fill=(80, 70, 90))
        for f_ in range(5):
            for i in range(6):
                tp.rect(max(44, 46 + i * 70 - (f_ % 2) * 34), 86 + f_ * 46, min(446, 112 + i * 70 - (f_ % 2) * 34), 128 + f_ * 46, outline=(98, 80, 108), w=3)
        for d, c in ((-1, (40, 40, 50)), (1, (170, 50, 60))):
            for i in range(3):
                x = 245 + d * (62 + i * 58) + d * 4 * s
                P.monigote(tp, x, 352 - (i % 2) * 8, 0.94, c, pelo=((40, 28, 28), (120, 74, 44), (24, 20, 24))[i], brazos=(34, 70) if d < 0 else (70, 34), boca=-0.7, borde=B)
        tp.poly([(245 + (44 if i % 2 else 78) * 1.5 * math.cos(i * math.pi / 9), 146 + (30 if i % 2 else 50) * math.sin(i * math.pi / 9) * 1.1) for i in range(18)], fill=(255, 214, 70), outline=B, w=5)
        tp.text(245, 146, "RUMBLE", "arialblack", 28 + 2 * s, (200, 40, 40))
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 196))
        tp.rect(70, 100, 318, 352, fill=(60, 50, 60), outline=B, w=7, r=10)
        tp.circle(194, 232, 98, fill=(200, 180, 160), outline=B, w=6)
        tp.circle(194, 232, 78, fill=(150, 130, 116), outline=B, w=3)
        tp.circle(194, 232, 28, fill=(80, 66, 66), outline=B, w=4)
        n = int(P.tramo(t, TT, "l", 2.4, 3.0) * 7.99)
        H = ((238, 176), (252, 238), (232, 290), (150, 180), (136, 238), (168, 298), (204, 160), (120, 200))
        for x, y in H[:n + 1]:
            tp.circle(x, y, 8, fill=(26, 18, 24))
            tp.line([(x - 12, y - 7), (x - 7, y - 3)], 2.4, (90, 72, 66))
            tp.line([(x + 7, y + 4), (x + 13, y + 9)], 2.4, (90, 72, 66))
        x, y = H[min(n, 7)]
        r = P.giro(x, y, 1, -38 + 4 * s)
        tp.poly([r(0, 0), r(20, -11), r(130, -11), r(130, 11), r(20, 11)], fill=(255, 190, 60), outline=B, w=4)
        tp.poly([r(0, 0), r(20, -11), r(20, 11)], fill=(250, 226, 190), outline=B, w=3)
        tp.rect(330, 262, 434, 350, fill=(255, 246, 230), outline=B, w=4, r=8)
        P.onda(tp, 338, 426, 306, 26, t, (220, 40, 50), 5, 0.11, 13)


SPEC = P.spec(
    635, "rojo", "rock", ['LA PROHIBIERON', 'Y NO TIENE', 'NI UNA PALABRA'], 'Se llama', 'ni una', '¿¡POR QUÉ!?',
    fondos=[(None, 117), ('En la calle', 106), ('Y ese sonido', 96)],
    poses=[(None, 'señala'), ('ni una', 'susto'), ('Se llama', 'explica'), ('pelea', 'susto'), ('Y ese sonido', 'explica'), ('Fue un exito', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'En la calle', 'RUMBLE, 1958:', 'PURA GUITARRA'), ('En la calle', 'Y ese sonido', 'RUMBLE = PELEA', 'DE PANDILLAS'), ('Y ese sonido', 'Que tema', 'CON UN LÁPIZ', 'EN EL PARLANTE')],
    preg=('Que tema', '¿Qué tema', 'subís al máximo?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'En la calle', 'l': 'Y ese sonido'})
