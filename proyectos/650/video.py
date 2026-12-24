"""650 El primer video de MTV."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=650, nombre='El primer video de MTV', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 72),
           texto='¡El primer video de MTV decía que el video mató a la radio! Fue el primero de agosto de mil novecientos ochenta y uno, a las doce y un minuto de la noche. Nacía un canal que pasaba música todo el día, y arrancó con los Buggles. El mensaje era clarísimo. ¿Y la radio? ¡Sigue vivita! ¿Vos qué escuchás más?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "r"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¡AL AIRE!", "THE BUGGLES", "¡SIGO VIVA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(70, 46, 120))
        for d in (-1, 1):
            tp.line([(216, 118), (216 + d * 52, 88)], 6, (220, 214, 240))
            tp.circle(216 + d * 52, 88, 6, fill=(220, 214, 240))
        tp.rect(60, 112, 420, 336, fill=(170, 104, 64), outline=B, w=6, r=18)
        tp.rect(78, 128, 354, 320, fill=(16, 18, 44), outline=B, w=6, r=14)
        for i in range(16):
            tp.circle(94 + (i * 67) % 246, 140 + (i * 41) % 84, 1.8, fill=WHITE)
        tp.poly([(82, 316), (82, 284), (130, 270), (190, 280), (260, 266), (350, 282), (350, 316)], fill=(196, 196, 206))
        for x, y, r in ((116, 300, 9), (190, 304, 12), (322, 302, 8)):
            tp.ellipse(x - r, y - r * 0.45, x + r, y + r * 0.45, fill=(156, 156, 170))
        x, y = 164, 288 - 6 * abs(s)
        tp.rect(x - 19, y - 44, x + 19, y - 8, fill=(240, 240, 246), outline=B, w=4, r=9)
        for d in (-1, 1):
            tp.line([(x + d * 9, y - 10), (x + d * 11, y + 6)], 11, B)
            tp.line([(x + d * 9, y - 10), (x + d * 11, y + 5)], 7, (240, 240, 246))
        tp.line([(x + 16, y - 36), (x + 44, y - 44)], 12, B)
        tp.line([(x + 16, y - 36), (x + 44, y - 44)], 8, (240, 240, 246))
        tp.circle(x, y - 60, 20, fill=(240, 240, 246), outline=B, w=4)
        tp.ellipse(x - 13, y - 71, x + 13, y - 50, fill=(70, 110, 190), outline=B, w=3)
        tp.line([(228, 282), (228, 176)], 5, (220, 214, 240))
        tp.poly([(230, 176), (300, 176 + 3 * s), (300, 222 + 3 * s), (230, 222)], fill=(255, 90, 170), outline=B, w=3)
        P.nota(tp, 262, 208, 0.8, WHITE)
        tp.text(130, 156, "00:01", "arialblack", 25, (255, 220, 90))
        for i in range(2):
            tp.circle(388, 156 + i * 44, 15, fill=(255, 214, 120), outline=B, w=4)
        for i in range(4):
            tp.line([(372, 250 + i * 16), (404, 250 + i * 16)], 5, B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(24, 26, 60))
        for i in range(7):
            tp.rect(44 + i * 58, 96, 88 + i * 58, 96 + 30 + 60 * abs(math.sin(t * 3 + i * 1.3)), fill=((255, 90, 170), (120, 110, 255), (80, 220, 240))[i % 3], r=4)
        P.figura(tp, 150, 354, 1.08, (206, 210, 224), pelo=(120, 80, 50), brazos=(26, 60), codos=(30, 116), boca=0.9 if s > -0.3 else 0.4, falda=None, largo=False, pant=(206, 210, 224), lentes=True, borde=B)
        tp.line([(196, 212), (208, 196)], 9, (30, 30, 40))
        tp.circle(209, 194, 10, fill=(90, 90, 110), outline=B, w=3)
        P.figura(tp, 330, 354, 1.04, (120, 60, 90), pelo=(230, 200, 120), brazos=(30, 30), codos=(50, 50), boca=0.3, falda=None, largo=False, pant=(60, 40, 80), borde=B)
        P.teclado(tp, 232, 262, 432, 300, 14, [int(t * 5) % 14, int(t * 3 + 5) % 14], (255, 90, 170), B)
        tp.rect(228, 300, 436, 312, fill=(50, 50, 70), outline=B, w=4)
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 220, 150))
        tp.rect(34, 328, 446, 360, fill=(230, 170, 110))
        x, y = 164, 226 - 8 * abs(math.sin(t * 4))
        for d in (-1, 1):
            tp.line([(x + d * 40, y + 60), (x + d * 46, y + 112)], 15, B)
            tp.ellipse(x + d * 52 - 22, y + 104, x + d * 52 + 22, y + 122, fill=(214, 50, 60), outline=B, w=4)
            tp.line([(x + d * 90, y + 10), (x + d * 116, y - 34 + d * 8 * s)], 13, B)
            tp.circle(x + d * 116, y - 38 + d * 8 * s, 10, fill=(255, 255, 255), outline=B, w=4)
        tp.line([(x + 60, y - 58), (x + 84, y - 112)], 5, B)
        tp.circle(x + 84, y - 114, 6, fill=(214, 50, 60), outline=B, w=3)
        tp.rect(x - 94, y - 60, x + 94, y + 64, fill=(220, 90, 70), outline=B, w=6, r=22)
        tp.circle(x - 48, y + 4, 34, fill=(250, 226, 180), outline=B, w=5)
        for i in range(-2, 3):
            tp.line([(x - 48 + i * 11, y + 4 - math.sqrt(30 ** 2 - (i * 11) ** 2)), (x - 48 + i * 11, y + 4 + math.sqrt(30 ** 2 - (i * 11) ** 2))], 3, B)
        tp.rect(x, y - 40, x + 78, y - 14, fill=(255, 244, 200), outline=B, w=4, r=4)
        tp.line([(x + 38 + 28 * s, y - 38), (x + 38 + 28 * s, y - 16)], 4, (214, 50, 60))
        tp.poly([(x + 6, y - 2), (x + 36, y - 2), (x + 33, y + 16), (x + 11, y + 16)], fill=B)
        tp.poly([(x + 42, y - 2), (x + 72, y - 2), (x + 67, y + 16), (x + 45, y + 16)], fill=B)
        tp.line([(x + 34, y + 2), (x + 44, y + 2)], 5, B)
        tp.arc(x + 39, y + 24, 20, 20, 160, 6, B)
        tp.rect(318, 228, 430, 318, fill=(150, 92, 60), outline=B, w=5, r=10)
        tp.rect(328, 238, 404, 308, fill=(150, 200, 220), outline=B, w=4, r=8)
        tp.circle(350, 262, 5, fill=B)
        tp.circle(382, 262, 5, fill=B)
        tp.arc(366, 296, 13, 200, 340, 5, B)
        for d in (-1, 1):
            tp.line([(374 + d * 30, 318), (374 + d * 36, 338)], 8, B)
            tp.line([(374, 228), (374 + d * 24, 202)], 4, B)
        P.notas(tp, t, 286, 420, 120, 190, 4, (214, 50, 90), 0.9)


SPEC = P.spec(
    650, "violeta", "pop", ['EL PRIMER', 'VIDEO DE', 'LA HISTORIA'], 'Fue el', 'mato', '¿¡A LA RADIO!?',
    fondos=[(None, 125), ('Nacia', 120), ('El mensaje', 117)],
    poses=[(None, 'señala'), ('mato', 'susto'), ('Fue el', 'explica'), ('Nacia', 'explica'), ('arranco', 'festeja'), ('Y la radio', 'susto'), ('Sigue', 'festeja'), ('Vos que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Fue el', 'Nacia', '1 DE AGOSTO', 'DE 1981'), ('Nacia', 'El mensaje', 'EL PRIMERO:', 'THE BUGGLES'), ('El mensaje', 'Vos que', 'VIDEO KILLED THE', 'RADIO STAR')],
    preg=('Vos que', '¿Qué escuchás más:', 'radio o videos?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'Nac', 'r': 'El mensaje'})
