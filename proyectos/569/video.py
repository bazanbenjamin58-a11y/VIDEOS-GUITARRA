"""569 El disco de Bach hecho con cables."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=569, nombre='El disco de Bach hecho con cables', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 68),
           texto='¡El disco de música clásica que rompió todo se tocó con cables y perillas! En mil novecientos sesenta y ocho, Wendy Carlos grabó a Bach en un sintetizador Moog, capa por capa. Los puristas se agarraban la cabeza. Pero fue el primer disco clásico en llegar al platino, y ganó tres Grammys. ¿Vos sos de violín, o de sintetizador?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.8) and 1
    B = (30, 22, 18)
    P.tit(tp, w, "¡DISCO DE PLATINO!" if k else "BACH, ENCHUFADO", AC, m=38)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(120, 76, 50))
        tp.rect(150, 92, 438, 352, fill=(50, 46, 56), outline=B, w=5, r=6)
        for r in range(4):
            tp.line([(152, 92 + 65 * r), (436, 92 + 65 * r)], 3, (30, 28, 36)) if r else None
            for i in range(6):
                cx_, cy_ = 178 + i * 47, 114 + r * 65
                a = t * (0.8 + 0.3 * ((i + r) % 3)) + i + r * 2
                tp.circle(cx_, cy_, 13, fill=(226, 222, 210), outline=B, w=3)
                tp.line([(cx_, cy_), (cx_ + 11 * math.cos(a), cy_ + 11 * math.sin(a))], 3.5, (200, 60, 50))
                tp.circle(cx_, cy_ + 28, 6, fill=(20, 18, 24), outline=(170, 170, 180), w=3)
                if (i * 7 + r * 5 + int(t * 6)) % 6 == 0:
                    tp.circle(cx_ + 21, cy_ + 28, 4.5, fill=(255, 90, 80))
        n = 6 if not TT else min(6, max(1, int((t - 0.2) / 0.5)))
        for j, (a, b_, c_, d, col) in enumerate(((0, 0, 3, 1, (240, 90, 70)), (1, 1, 4, 2, (90, 190, 240)), (5, 0, 2, 2, (255, 210, 80)), (0, 2, 4, 0, (140, 220, 130)), (1, 3, 5, 2, (240, 140, 200)), (3, 3, 5, 1, (250, 170, 80)))):
            if j < n:
                x0, y0, x1, y1 = 178 + a * 47, 142 + b_ * 65, 178 + c_ * 47, 142 + d * 65
                pts = [(x0 + (x1 - x0) * q / 12, min(350, y0 + (y1 - y0) * q / 12 + (34 + 5 * math.sin(t * 2 + j)) * math.sin(math.pi * q / 12))) for q in range(13)]
                tp.line(pts, 8, B)
                tp.line(pts, 4.5, col)
        y = 218 + 3 * math.sin(t * 5)
        x = 92
        tp.poly(P.suave([(x - 50, 356), (x - 46, y + 74), (x, y + 52), (x + 46, y + 74), (x + 50, 356)]), fill=(236, 232, 222), outline=B, w=4)
        for d in (-1, 1):
            for i in range(5):
                tp.circle(x + d * 39, y - 22 + i * 17, 13, fill=(246, 242, 232), outline=B, w=3)
        tp.ellipse(x - 35, y - 40, x + 35, y + 52, fill=(240, 204, 172), outline=B, w=4)
        tp.poly(P.suave([(x - 37, y - 8), (x - 40, y - 44), (x, y - 62), (x + 40, y - 44), (x + 37, y - 8), (x + 22, y - 26), (x, y - 30), (x - 22, y - 26)]), fill=(246, 242, 232), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 13, y + 2, 4, fill=B)
            tp.line([(x + d * 7, y - 9), (x + d * 20, y - 12)], 4, (150, 130, 110))
        tp.arc(x, y + 20, 10, 20, 160, 4, (170, 80, 70))
        tp.arc(x, y - 14, 46, 180, 360, 8, (200, 50, 46))
        for d in (-1, 1):
            tp.ellipse(x + d * 44 - 11, y - 14, x + d * 44 + 11, y + 24, fill=(200, 50, 46), outline=B, w=4)
        P.notas(tp, t, 44, 134, 126, 156, 2, (255, 214, 110), 0.75)
    else:
        tp.rect(34, 82, 446, 360, fill=(90, 40, 50))
        P.rayos(tp, 176, 214, 116, 130, 26, (150, 80, 80), t * 0.5, 10)
        tp.rect(62, 104, 290, 326, fill=(250, 240, 214), outline=(214, 170, 90), w=9)
        P.disco(tp, 176, 204, 82, (120, 130, 150), t)
        tp.circle(176, 204, 82, outline=(236, 240, 246), w=9)
        tp.text(176, 204, "BACH", "arialblack", 15, B)
        tp.rect(100, 294, 252, 318, fill=(206, 212, 222), outline=B, w=3)
        tp.text(176, 306, "DISCO DE PLATINO", "arialblack", 12.5, B)
        n = 3 if not TT else sum(t > TT["g"] + i * 0.22 for i in range(3))
        for i in range(3):
            x, y = 366, 156 + i * 78
            if i < n:
                b = 3 * abs(math.sin(t * 5 + i))
                z = P.giro(x - 6, y - b, 0.72, -14)
                tp.rect(x - 32, y + 16, x + 24, y + 28, fill=(120, 72, 46), outline=B, w=3)
                tp.poly([z(-9, 16), z(9, 16), z(6, -12), z(-6, -12)], fill=(255, 206, 90), outline=B, w=3)
                tp.poly([z(-12, -10), z(12, -10), z(44, -52), z(-20, -48)], fill=(255, 206, 90), outline=B, w=3)
                tp.ellipse(z(12, -50)[0] - 24, z(12, -50)[1] - 9, z(12, -50)[0] + 24, z(12, -50)[1] + 9, fill=(190, 130, 50), outline=B, w=3)
            else:
                tp.text(x, y, "?", "arialblack", 34, (150, 80, 80))


SPEC = P.spec(
    569, "oro", "pop", ['ESTE DISCO', 'DE BACH SE HIZO', 'CON CABLES'], 'sesenta', 'cables', '¡CABLES!',
    fondos=[(None, 87), ('Wendy', 111), ('primer disco', 105)],
    poses=[(None, 'señala'), ('cables', 'susto'), ('sesenta', 'explica'), ('puristas', 'explica'), ('platino', 'festeja'), ('violin', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sesenta', 'puristas', 'WENDY CARLOS,', 'AÑO 1968'), ('puristas', 'ganó', 'PRIMER CLÁSICO', 'EN LLEGAR A PLATINO'), ('ganó', 'Vos sos', '¡Y TRES', 'PREMIOS GRAMMY!')],
    preg=('Vos sos', '¿Violín o', 'sintetizador?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'primer disco', 'g': 'tres Grammys'})
