"""437 La voz que no querían en el coro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=437, nombre='La voz que no querían en el coro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡A Shakira la rechazaron del coro de la escuela! El profesor decía que su voz tenía demasiado vibrato, y los compañeros, ¡que sonaba como una cabra! Ella siguió cantando igual. Hoy vendió millones de discos… con esa misma voz. ¿Y a vos? ¿Alguna vez te dijeron que no servías?')


def dibujo(tp, w, h, t, ki):
    c = P.tramo(t, TT, "x", 2.7, 5, True)
    a = c < 2.7
    P.tit(tp, w, "¿SUENA A CABRA?" if a else "¡SUENA A ÉXITO!", AC, m=38)
    B = (22, 14, 40)
    if a:
        tp.rect(34, 84, 446, 360, fill=(246, 226, 200))
        tp.rect(34, 306, 446, 360, fill=(200, 140, 90))
        tp.rect(52, 96, 250, 176, fill=(40, 96, 80), outline=(150, 100, 60), w=6)
        for i in range(3):
            tp.line([(66, 116 + i * 16), (236, 116 + i * 16)], 2, (180, 220, 200))
        for i in range(5):
            P.nota(tp, 84 + i * 34, 150 - (i * 7 % 3) * 12, 0.45, (230, 244, 236))
        for i in range(4):
            P.monigote(tp, 78 + i * 46, 350, 0.86, (70, 90, 160), pelo=((60, 40, 30), (200, 150, 70), (30, 26, 30), (130, 80, 40))[i], boca=0, pant=(60, 60, 76))
            x, y = 78 + i * 46, 350 - 116 * 0.86
            for d in (-1, 1):
                tp.line([(x + d * 7, y + 40), (x + d * 24, y + 30), (x + d * 19, y + 4)], 7, B)
                tp.line([(x + d * 7, y + 40), (x + d * 24, y + 30), (x + d * 19, y + 4)], 4, (240, 194, 156))
        x, y = 372, 240 + 3 * math.sin(t * 18)
        tp.poly(P.suave([(x - 40, 352), (x - 30, y + 44), (x + 30, y + 44), (x + 40, 352)], 3), fill=(236, 80, 130), outline=B, w=4)
        for d in (-1, 1):
            tp.poly(P.suave([(x + d * 10, y - 30), (x + d * 22, y - 66), (x + d * 46, y - 74), (x + d * 34, y - 56), (x + d * 24, y - 26)]), fill=(190, 160, 120), outline=B, w=4)
            tp.poly(P.suave([(x + d * 28, y - 14), (x + d * 58, y - 18), (x + d * 62, y - 2), (x + d * 34, y + 4)]), fill=(250, 244, 234), outline=B, w=4)
        tp.poly(P.suave([(x - 30, y - 26), (x, y - 38), (x + 30, y - 26), (x + 30, y + 10), (x + 18, y + 42), (x - 18, y + 42), (x - 30, y + 10)]), fill=(250, 244, 234), outline=B, w=4)
        for d in (-1, 1):
            tp.ellipse(x + d * 16 - 8, y - 14, x + d * 16 + 8, y - 2, fill=(255, 206, 80), outline=B, w=2)
            tp.rect(x + d * 16 - 5, y - 10, x + d * 16 + 5, y - 6, fill=B)
        o = 7 + 6 * abs(math.sin(t * 18))
        tp.ellipse(x - 14, y + 14, x + 14, y + 16 + o * 1.4, fill=(150, 40, 70), outline=B, w=3)
        tp.poly([(x - 8, y + 44), (x + 8, y + 44), (x, y + 72)], fill=(230, 220, 206), outline=B, w=3)
        s = 1 + 0.05 * math.sin(t * 18)
        tp.rect(264, 98, 340, 138, fill=WHITE, outline=B, w=4, r=12)
        tp.poly([(320, 136), (338, 136), (344, 156)], fill=WHITE)
        tp.text(302, 118, "¡BEEE!", "arialblack", 15 * s, (200, 40, 90))
    else:
        tp.rect(34, 84, 446, 360, fill=(44, 26, 84))
        P.rayos(tp, 240, 214, 90, 210 if False else 128, 18, (110, 60, 170), t * 0.6, 14)
        q = t * 0.9
        tp.circle(240, 214, 104, fill=(255, 206, 80), outline=B, w=5)
        for r in (92, 80, 68):
            tp.circle(240, 214, r, outline=(222, 160, 40), w=3)
        for j in range(2):
            aa = q + j * math.pi
            tp.poly([(240 + 46 * math.cos(aa), 214 + 46 * math.sin(aa)), (240 + 96 * math.cos(aa - 0.16), 214 + 96 * math.sin(aa - 0.16)), (240 + 96 * math.cos(aa + 0.16), 214 + 96 * math.sin(aa + 0.16))], fill=(255, 240, 180))
        tp.circle(240, 214, 38, fill=(236, 80, 130), outline=B, w=4)
        tp.circle(240, 214, 7, fill=(44, 26, 84))
        for i in range(12):
            u = (t * 0.5 + i / 12) % 1
            x = 60 + (i * 97) % 360
            tp.circle(x, 344 - 240 * u, 3 + 2 * (i % 2), fill=(255, 226, 130) if i % 2 else AC)
        P.notas(tp, t, 60, 130, 310, 120, 3, AC, 0.8)
        P.notas(tp, t + 0.7, 350, 420, 310, 120, 3, (120, 220, 255), 0.8)
        tp.rect(128, 318, 352, 352, fill=(236, 80, 130), outline=WHITE, w=3, r=10)
        tp.text(240, 335, "MISMA VOZ", "arialblack", 23, WHITE)


SPEC = P.spec(
    437, "violeta", "pop", ['LE DIJERON QUE', 'CANTABA COMO', 'UNA CABRA'], 'profesor', 'rechazaron', '¡RECHAZADA!',
    fondos=[(None, 107), ('cabra', 110), ('millones', 103)],
    poses=[(None, 'señala'), ('rechazaron', 'susto'), ('profesor', 'explica'), ('cabra', 'explica'), ('millones', 'festeja'), ('Alguna vez', 'señala')],
    dibujo=dibujo,
    tarjetas=[('profesor', 'cabra', 'DEMASIADO VIBRATO,', 'SEGÚN EL PROFESOR'), ('cabra', 'millones', 'LOS COMPAÑEROS:', '«PARECE UNA CABRA»'), ('millones', 'Alguna vez', 'MILLONES DE DISCOS', 'CON ESA MISMA VOZ')],
    preg=('Alguna vez', '¿Te dijeron que', 'no servías?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Hoy vendio'})
