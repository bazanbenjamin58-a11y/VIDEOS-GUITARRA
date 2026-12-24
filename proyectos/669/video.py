"""669 El instrumento que se llama gansito."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=669, nombre='El instrumento que se llama gansito', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 72),
           texto='¡Este instrumento se llama gansito! Eso quiere decir ocarina en el dialecto de Bolonia. Cuentan que la creó Giuseppe Donati en mil ochocientos cincuenta y tres: tenía diecisiete años y hacía ladrillos. ¡Y la hizo de barro! ¿Cómo suena? Soplás, y tapás los agujeritos. Un siglo y medio después, un videojuego la hizo famosa: Zelda. ¿La jugaste?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "z"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("¡CUAC, CUAC!", "¡DE LADRILLOS A ESTO!", "¡SUBIÓ DE NIVEL!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def oca(x, y, e, a, c):
        z = P.giro(x, y, e, a)
        tp.poly([z(-22, -28), z(-30, -64), z(-8, -68), z(2, -32)], fill=c, outline=B, w=5 * e)
        tp.poly(P.suave([z(-84, 4), z(-50, -28), z(0, -36), z(54, -24), z(96, 6), z(54, 28), z(0, 36), z(-54, 28)]), fill=c, outline=B, w=6 * e)
        h = int(t * 3) % 6
        for i, (a_, b_) in enumerate(((-46, -8), (-20, -14), (26, -12), (50, -6), (-32, 12), (38, 12))):
            tp.circle(*z(a_, b_), 6.6 * e, fill=(255, 226, 120) if i == h else (70, 40, 30), outline=B, w=2 * e)
        return z
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(190, 230, 246))
        tp.rect(28, 316, 452, 360, fill=(120, 190, 100))
        x, y = 128, 262 + 3 * s
        for d in (-12, 14):
            tp.line([(x + d, y + 38), (x + d, y + 66)], 7, (240, 150, 50))
            tp.line([(x + d - 12, y + 67), (x + d + 8, y + 67)], 6, (240, 150, 50))
        tp.poly(P.suave([(x - 74, y - 20), (x - 44, y - 14), (x, y - 32), (x + 46, y - 16), (x + 56, y + 14), (x + 24, y + 42), (x - 26, y + 40), (x - 60, y + 14)]), fill=WHITE, outline=B, w=6)
        tp.line([(x + 38, y - 4), (x + 50, y - 60), (x + 42, y - 98)], 35, B)
        tp.line([(x + 38, y - 4), (x + 50, y - 60), (x + 42, y - 98)], 24, WHITE)
        tp.circle(x + 44, y - 108, 23, fill=WHITE, outline=B, w=5)
        tp.poly([(x + 62, y - 118), (x + 96, y - 108 + 3 * s), (x + 62, y - 98)], fill=(240, 150, 50), outline=B, w=4)
        tp.circle(x + 50, y - 113, 4, fill=B)
        tp.poly([(x - 34, y - 6), (x + 12, y - 10), (x + 26, y + 10), (x - 8, y + 22)], fill=(230, 236, 244), outline=B, w=4)
        tp.text(238, 236, "=", "arialblack", 48, (220, 80, 40))
        oca(352, 240, 0.86, 0, (206, 120, 80))
        P.notas(tp, t, 300, 420, 124, 180, 3, (220, 80, 40), 0.9)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 222, 180))
        tp.rect(28, 330, 452, 360, fill=(200, 150, 100))
        tp.poly([(320, 330), (320, 210), (334, 170), (370, 146), (406, 170), (420, 210), (420, 330)], fill=(190, 90, 70), outline=B, w=6)
        for i in range(5):
            for j in range(3):
                xx = 330 + j * 32 + (i % 2) * 12
                if xx < 404:
                    tp.rect(xx, 212 + i * 23, min(416, xx + 24), 228 + i * 23, fill=(214, 112, 86))
        f = 8 * math.sin(t * 9)
        tp.poly([(342, 330), (342, 280), (370, 256), (398, 280), (398, 330)], fill=(60, 30, 30), outline=B, w=5)
        tp.poly([(350, 328), (356, 294 - f), (368, 306), (376, 280 + f), (390, 328)], fill=(255, 170, 50))
        for i, (x, y) in enumerate(((44, 306), (92, 306), (68, 282))):
            tp.rect(x, y, x + 44, y + 22, fill=(206, 100, 74), outline=B, w=4)
        P.figura(tp, 200, 354, 1.0, (240, 236, 224), pelo=(80, 50, 36), brazos=(40, 74), codos=(96, 86), boca=0.8, falda=None, largo=False, pant=(110, 80, 60), faja=(200, 60, 50), borde=B)
        oca(206, 236, 0.5, 6 * s, (206, 120, 80))
        tp.text(94, 128, "1853", "arialblack", 35, (200, 60, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 60, 110))
        tp.rect(56, 94, 334, 286, fill=(40, 40, 52), outline=B, w=6, r=14)
        tp.rect(72, 108, 318, 270, fill=(130, 210, 160))
        tp.poly([(72, 236), (130, 210), (200, 230), (260, 206), (318, 226), (318, 270), (72, 270)], fill=(70, 150, 90))
        oca(196, 180 + 5 * s, 0.86, 0, (90, 150, 230))
        P.notas(tp, t, 88, 300, 146, 200, 4, (255, 240, 150), 0.7)
        tp.line([(270, 300), (300, 330), (340, 322)], 5, B)
        z = P.giro(376, 310, 1, -8)
        tp.poly(P.suave([z(-56, -20), z(0, -26), z(56, -20), z(66, 22), z(44, 30), z(22, 10), z(-22, 10), z(-44, 30), z(-66, 22)]), fill=(214, 218, 228), outline=B, w=5)
        tp.line([z(-46, -4), z(-24, -4)], 9, B)
        tp.line([z(-35, -15), z(-35, 7)], 9, B)
        h = int(t * 4) % 4
        for i, (a, b, c) in enumerate(((36, -14, (255, 206, 70)), (48, -3, (230, 70, 60)), (36, 7, (90, 190, 110)), (24, -3, (90, 140, 230)))):
            tp.circle(*z(a, b), 7 if i == h else 5.4, fill=c, outline=B, w=2)
        tp.text(392, 130, "1998", "arialblack", 29, (255, 226, 120))


SPEC = P.spec(
    669, "verde", "folk", ['ESTE', 'INSTRUMENTO ES', 'UN GANSITO'], 'Eso quiere', 'gansito', '¿¡GANSITO!?',
    fondos=[(None, 110), ('Cuentan', 98), ('Un siglo', 99)],
    poses=[(None, 'señala'), ('gansito', 'susto'), ('Eso quiere', 'explica'), ('Cuentan', 'explica'), ('de barro', 'festeja'), ('Soplas', 'explica'), ('Un siglo', 'festeja'), ('La jugaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eso quiere', 'Cuentan', 'OCARINA =', 'GANSITO'), ('Cuentan', 'Un siglo', 'DONATI, 17 AÑOS,', 'AÑO 1853'), ('Un siglo', 'La jugaste', '1998: SALTÓ', 'AL VIDEOJUEGO')],
    preg=('La jugaste', '¿La', 'jugaste?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Cuentan que', 'z': 'Un siglo'})
