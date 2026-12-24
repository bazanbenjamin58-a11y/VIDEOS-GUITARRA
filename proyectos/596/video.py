"""596 El rey de siete años."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=596, nombre='El rey de siete años', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 76),
           texto='¡Las trompetas anunciaron a un rey de siete años! A Joás lo tenían escondido en el templo desde bebé, porque su abuela Atalía se había quedado con el trono. Un día le pusieron la corona: sonaron las trompetas, y los cantores dirigían la fiesta. Atalía oyó el ruido, entró y gritó: ¡traición! Segunda de Crónicas, veintitrés. ¿La conocías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "a"), 2.3)
    B = (40, 28, 12)
    P.tit(tp, w, ("6 AÑOS ESCONDIDO", "¡VIVA EL REY!", "«¡TRAICIÓN!»")[k], AC, m=44)
    s = math.sin(t * 3)
    tp.rect(34, 82, 446, 360, fill=(120, 96, 70) if k == 0 else (240, 206, 140))
    tp.rect(34, 326, 446, 360, fill=(176, 140, 92) if k == 0 else (206, 160, 100), outline=B, w=4)
    for x in ((84, 396) if k else (96, 240, 384)):
        tp.rect(x - 26, 82, x + 26, 326, fill=(206, 172, 120) if k == 0 else (250, 230, 180), outline=B, w=5)
        tp.rect(x - 36, 82, x + 36, 104, fill=(224, 176, 84), outline=B, w=4)
        tp.rect(x - 36, 308, x + 36, 328, fill=(224, 176, 84), outline=B, w=4)
        for d in (-10, 10):
            tp.line([(x + d, 108), (x + d, 304)], 3, (176, 140, 92))
    if k == 0:
        o = 12 * max(0, math.sin(t * 2))
        P.monigote(tp, 292 + o, 350, 0.86, (230, 200, 120), pelo=(70, 44, 30), brazos=(70, 20), boca=0.2, borde=B)
        tp.rect(214, 104, 266, 308, fill=(206, 172, 120), outline=B, w=5)
        for d in (-10, 10):
            tp.line([(240 + d, 108), (240 + d, 304)], 3, (176, 140, 92))
        tp.rect(204, 308, 276, 328, fill=(224, 176, 84), outline=B, w=4)
        P.figura(tp, 166, 350, 0.94, (90, 110, 150), pelo=(60, 40, 30), brazos=(24, 60), codos=(20, 100), boca=0.1, falda="larga", panio=(230, 224, 210), faja=(214, 180, 110), borde=B)
        tp.text(326, 206, "SHHH…", "arialblack", 24, AC)
    else:
        P.monigote(tp, 240, 330, 1.12, (150, 50, 90), pelo=(70, 44, 30), brazos=(130, 130) if k == 1 else (30, 30), boca=0.9 if k == 1 else -0.4, borde=B)
        yc = 330 - 158 * 1.12 * 0.93
        tp.poly([(214, yc + 10), (208, yc - 22), (226, yc - 6), (240, yc - 28), (254, yc - 6), (272, yc - 22), (266, yc + 10)], fill=(255, 214, 70), outline=B, w=4)
        if k == 1:
            for d in (-1, 1):
                x = 240 + d * 122
                P.figura(tp, x, 352, 0.86, (60, 90, 150), pelo=(60, 40, 30), brazos=(-145, 176) if d < 0 else (176, -145), codos=(0, 0), falda="larga", largo=False, faja=(230, 190, 90), borde=B)
                P.trompeta(tp, x - d * 32, 352 - 156 * 0.86 - 58, 0.55, (255, 206, 70), B, ang=-62 if d < 0 else 242)
            P.notas(tp, t, 190, 290, 128, 180, 3, (190, 60, 50), 0.8)
        else:
            P.figura(tp, 386 + 4 * s, 356, 1.0, (130, 40, 90), pelo=(120, 116, 122), brazos=(112, 150 + 8 * s), codos=(24, 10), boca=0.95, falda="larga", panio=(90, 30, 70), corona=(255, 214, 70), faja=(255, 214, 70), borde=B)
            for i in range(3):
                tp.line([(300 - i * 5, 176 + i * 26), (276 - i * 12, 172 + i * 30)], 6, (200, 50, 40))
            P.figura(tp, 110, 354, 0.84, (60, 90, 150), pelo=(60, 40, 30), brazos=(30, 50), codos=(20, 40), boca=-0.3, falda="larga", largo=False, faja=(230, 190, 90), borde=B)


SPEC = P.spec(
    596, "oro", "epica", ['UN REY DE', '7 AÑOS, A PURA', 'TROMPETA'], 'Joas', 'siete', '¿¡SIETE AÑOS!?',
    fondos=[(None, 153), ('corona', 164), ('Cronicas', 107)],
    poses=[(None, 'señala'), ('siete', 'susto'), ('Joas', 'explica'), ('cantores', 'festeja'), ('traicion', 'susto'), ('La conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Joas', 'corona', 'JOÁS, ESCONDIDO', 'DESDE BEBÉ'), ('corona', 'Atalia oyo', 'TROMPETAS Y', 'CANTORES'), ('Atalia oyo', 'La conocias', '«¡TRAICIÓN!»', '2 CRÓNICAS 23')],
    preg=('La conocias', '¿Conocías', 'esta historia?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'corona', 'a': 'atalia oyo'})
