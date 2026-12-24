"""495 El cómic con sangre de verdad."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=495, nombre='El cómic con sangre de verdad', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡Este cómic está impreso con sangre de verdad! En mil novecientos setenta y siete, los cuatro de Kiss se sacaron sangre. Una enfermera juntó los tubitos, y los volcaron en la tinta roja de la imprenta. ¡Hasta firmó un escribano! Fue la historieta de Marvel sobre la banda. ¿Vos la leerías?')


def dibujo(tp, w, h, t, ki):
    B = (52, 28, 14)
    k = P.fase(t, TT, ("tinta", "firma"), 2.0)
    P.tit(tp, w, ("4 TUBITOS", "A LA TINTA ROJA", "CERTIFICADO")[k], AC, m=42)
    # tacho de tinta
    x, y = 126, 276
    tp.rect(x - 72, y - 46, x + 72, y + 74, fill=(120, 126, 140), outline=B, w=5, r=8)
    tp.rect(x - 60, y - 4, x + 60, y + 48, fill=(250, 246, 238), outline=B, w=3, r=4)
    tp.text(x, y + 12, "TINTA", "arialblack", 25, B)
    tp.text(x, y + 36, "ROJA", "arialblack", 23, (210, 40, 40))
    tp.ellipse(x - 72, y - 66, x + 72, y - 26, fill=(200, 34, 40), outline=B, w=5)
    tp.arc(x + 10 * math.sin(t * 2), y - 46, 26, 200, 330, 4, (240, 120, 110))
    # los cuatro tubitos
    for i in range(4):
        incl = smooth(min(1, max(0, (t - (TT["tinta"] if TT else 2.0) - i * 0.25) / 0.5))) if (k >= 1 or not TT) else 0
        incl = 1 if k == 2 else incl if k == 1 else 0
        f = P.giro(60 + i * 44, 134 + 3 * math.sin(t * 3 + i), 1, 0 + 118 * incl * (1 if i < 2 else -1))
        tp.poly([f(-10, -38), f(10, -38), f(10, 26), f(6, 34), f(-6, 34), f(-10, 26)], fill=(236, 244, 250), outline=B, w=4)
        if k < 2:
            top = -14 + 44 * incl
            if top < 28:
                tp.poly([f(-7, top), f(7, top), f(7, 25), f(4, 30), f(-4, 30), f(-7, 25)], fill=(210, 30, 40))
        tp.poly([f(-13, -46), f(13, -46), f(13, -36), f(-13, -36)], fill=((230, 60, 60), (70, 110, 210), (240, 190, 60), (120, 180, 90))[i], outline=B, w=3)
        if 0.6 < incl and k == 1:
            u = (t * 2.2 + i * 0.3) % 1
            gx, gy = 60 + i * 44, 160 + 56 * u
            tp.poly(P.suave([(gx, gy - 11), (gx - 7, gy + 2), (gx, gy + 9), (gx + 7, gy + 2)]), fill=(210, 30, 40), outline=B, w=2)
    # el cómic
    g = P.giro(342, 224, 1, 5 + 2 * math.sin(t * 2.4))
    tp.poly([g(-84, -124), g(90, -124), g(90, 126), g(-84, 126)], fill=(230, 200, 150), outline=B, w=4)
    tp.poly([g(-90, -128), g(84, -128), g(84, 122), g(-90, 122)], fill=(255, 206, 70), outline=B, w=5)
    tp.poly([g(-90, -128), g(84, -128), g(84, -72), g(-90, -72)], fill=(214, 44, 44), outline=B, w=5)
    tp.text(*g(-3, -100), "HISTORIETA", "arialblack", 23, WHITE)
    for i in range(4):
        cx, cy = g(-48 + (i % 2) * 90, -24 + (i // 2) * 84)
        tp.circle(cx, cy, 31, fill=(24, 22, 26))
        tp.ellipse(cx - 21, cy - 23, cx + 21, cy + 26, fill=(250, 250, 250))
        for s in (-1, 1):
            if i == 0:
                tp.poly([(cx + s * 9, cy - 16), (cx + s * 13, cy - 5), (cx + s * 9, cy + 5), (cx + s * 5, cy - 5)], fill=(24, 22, 26))
            elif i == 1:
                tp.circle(cx + s * 9, cy - 5, 7, fill=(180, 186, 200))
            elif i == 2:
                tp.poly([(cx + s * 3, cy - 2), (cx + s * 10, cy - 15), (cx + s * 18, cy - 4), (cx + s * 9, cy + 3)], fill=(24, 22, 26))
            else:
                tp.circle(cx + s * 9, cy - 5, 7, fill=(80, 160, 90))
        tp.line([(cx - 8, cy + 14), (cx + 8, cy + 14)], 4, (210, 30, 40))
    if k == 2:
        z = P.giro(388, 316, 1 + 0.04 * math.sin(t * 7), -14)
        tp.poly([z(-52, -26), z(52, -26), z(52, 26), z(-52, 26)], fill=(255, 250, 240), outline=(40, 120, 70), w=6)
        tp.text(*z(0, 0), "¡POSTA!", "arialblack", 19, (40, 120, 70))


SPEC = P.spec(
    495, "naranja", "rock", ['ESTE CÓMIC', 'TIENE SANGRE', 'DE VERDAD'], 'Kiss', 'sangre', '¡PUAJ!',
    fondos=[(None, 83), ('enfermera', 111), ('escribano', 107)],
    poses=[(None, 'señala'), ('sangre', 'susto'), ('Kiss', 'explica'), ('enfermera', 'explica'), ('escribano', 'festeja'), ('leerias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Kiss', 'enfermera', 'LOS CUATRO DE KISS,', 'AÑO 1977'), ('enfermera', 'escribano', 'SANGRE EN LA', 'TINTA ROJA'), ('escribano', 'leerias', 'CON FIRMA', 'DE ESCRIBANO')],
    preg=('leerias', '¿Vos la', 'leerías?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'tinta': 'los volcaron', 'firma': 'firmo'})
