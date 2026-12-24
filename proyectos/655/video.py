"""655 El disco que perdía plata con cada venta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=655, nombre='El disco que perdía plata con cada venta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 72),
           texto='¡Cuanto más vendían este disco, más plata perdían! New Order, mil novecientos ochenta y tres. La tapa imitaba un disquete de computadora, con agujeros de verdad. Quedó hermosa, pero era tan cara de fabricar, que cuentan que perdían unas monedas por cada copia. ¿Y qué pasó? ¡Fue el simple de doce pulgadas más vendido de la historia! ¿Comprás discos por la tapa?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("q", "v"), 2.3)
    B = (12, 22, 40)
    P.tit(tp, w, ("¿DISCO O DISQUETE?", "¡AY, MI BILLETERA!", "¡RÉCORD!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tapa(x, y, e, o=0.0):
        if o > 0:
            P.disco(tp, x + 92 * e * o, y, 84 * e, (80, 210, 240), t, .5)
        tp.rect(x - 88 * e, y - 88 * e, x + 88 * e, y + 88 * e, fill=(44, 46, 54), outline=(200, 210, 224), w=4 * e, r=3)
        tp.circle(x, y, 25 * e, fill=(150, 156, 170), outline=(200, 210, 224), w=3 * e)
        tp.circle(x, y, 10 * e, fill=B)
        tp.rect(x - 11 * e, y + 38 * e, x + 11 * e, y + 78 * e, fill=(150, 156, 170), outline=(200, 210, 224), w=3 * e, r=9 * e)
        tp.circle(x + 40 * e, y - 6 * e, 6 * e, fill=(150, 156, 170))
        for i in range(12):
            tp.rect(x + (72 - (i % 2) * 0) * e, y + (-78 + i * 13) * e, x + 84 * e, y + (-69 + i * 13) * e, fill=((255, 90, 90), (255, 200, 70), (90, 210, 120), (90, 160, 255), (220, 110, 230))[(i * 3) % 5])
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(180, 200, 214))
        tapa(140, 222, 1.06, 0.5 + 0.22 * math.sin(t * 1.4))
        for d in (0,):
            x, y = 380, 292
            tp.rect(x - 48, y - 48, x + 48, y + 48, fill=(44, 46, 54), outline=B, w=4, r=3)
            tp.rect(x - 34, y - 40, x + 34, y - 14, fill=(250, 246, 236), outline=B, w=2)
            tp.circle(x, y + 6, 13, fill=(200, 210, 224), outline=B, w=3)
            tp.rect(x - 6, y + 24, x + 6, y + 44, fill=(200, 210, 224), outline=B, w=2, r=5)
        tp.text(384, 200, "¿=?", "arialblack", 33, (200, 40, 70))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(224, 214, 196))
        tp.rect(34, 322, 446, 360, fill=(150, 120, 96))
        g = abs(math.sin(t * 2.6))
        tp.rect(54, 98, 246, 146, fill=(90, 110, 140), outline=B, w=5, r=6)
        tp.rect(134, 140, 166, 176 + 34 * g, fill=(170, 180, 196), outline=B, w=4)
        tp.poly([(112, 176 + 34 * g), (188, 176 + 34 * g), (182, 204 + 34 * g), (118, 204 + 34 * g)], fill=(214, 60, 60), outline=B, w=4)
        tapa(150, 274, 0.42)
        tp.rect(48, 312, 252, 332, fill=(90, 110, 140), outline=B, w=5)
        for d in (66, 234):
            tp.line([(d, 146), (d, 312)], 9, B)
        if g > 0.9:
            for i in range(5):
                tp.line([(98 + i * 26, 240), (92 + i * 29, 224)], 5, (230, 80, 40))
        P.figura(tp, 350, 352, 1.1, (60, 60, 80), pelo=(40, 30, 30), brazos=(56, 56), codos=(60, 60), boca=-0.8, falda=None, largo=False, pant=(50, 54, 70), borde=B)
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            x = 292 + (i % 2) * 116 + 8 * math.sin(i * 3)
            y = 212 + 124 * u * u
            tp.circle(x, y, 13, fill=(255, 206, 70), outline=B, w=4)
            tp.line([(x, y - 6), (x, y + 6)], 3, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(40, 44, 90))
        for i in range(9):
            a_ = math.radians(194 + i * 19)
            tp.line([(240 + (92 + 5 * s) * math.cos(a_), 206 + (92 + 5 * s) * math.sin(a_)), (240 + (116 + 5 * s) * math.cos(a_), 206 + (116 + 5 * s) * math.sin(a_))], 7, (90, 220, 250))
        n = 10
        for i in range(n):
            for q, x in enumerate((110, 370)):
                y = 344 - i * 15
                if y > 344 - 15 * min(n, 3 + (t * 3) % 9 + (0 if q else 2)):
                    tp.rect(x - 54 + 3 * math.sin(i * 2 + q), y - 13, x + 54 + 3 * math.sin(i * 2 + q), y, fill=((44, 46, 54), (70, 74, 90))[i % 2], outline=(200, 210, 224), w=2)
        x, y = 240, 214 - 4 * s
        for d in (-1, 1):
            tp.arc(x + d * 44, y - 34, 24, (-80 if d > 0 else 100), (80 if d > 0 else 260), 9, (214, 150, 40))
        tp.poly([(x - 50, y - 66), (x + 50, y - 66), (x + 38, y + 4), (x + 12, y + 28), (x + 12, y + 52), (x - 12, y + 52), (x - 12, y + 28), (x - 38, y + 4)], fill=(255, 206, 70), outline=B, w=5)
        tp.rect(x - 38, y + 52, x + 38, y + 72, fill=(214, 150, 40), outline=B, w=5, r=3)
        tp.text(x, y - 28, "Nº 1", "arialblack", 29, B)
        tp.text(240, 324, "12 PULGADAS", "arialblack", 19, (255, 226, 140))


SPEC = P.spec(
    655, "cian", "pop", ['CUANTO MÁS', 'VENDÍAN, MÁS', 'PERDÍAN'], 'New Order', 'plata', '¿¡PERDÍAN PLATA!?',
    fondos=[(None, 83), ('Quedo hermosa', 111), ('Fue el', 89)],
    poses=[(None, 'señala'), ('plata', 'susto'), ('New Order', 'explica'), ('Quedo hermosa', 'explica'), ('por cada', 'susto'), ('Fue el', 'festeja'), ('Compras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('New Order', 'Quedo hermosa', 'BLUE MONDAY,', 'AÑO 1983'), ('Quedo hermosa', 'Y que paso', 'TAPA TROQUELADA:', 'CARÍSIMA'), ('Y que paso', 'Compras', '¡EL MÁS VENDIDO', 'DE LA HISTORIA!')],
    preg=('Compras', '¿Comprás discos', 'por la tapa?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'q': 'Quedó hermosa', 'v': 'Y qué pas'})
