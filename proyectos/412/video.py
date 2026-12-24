"""412 El bluesman que practicaba en un cementerio."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=412, nombre='El bluesman que practicaba en un cementerio', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 68),
           texto='¡Dicen que le vendió el alma al diablo para tocar así! La verdad es mejor. Robert Johnson desapareció un tiempo, y volvió tocando como nadie. ¿El secreto? Un maestro, Ike Zimmerman, y horas de práctica… ¡en un cementerio! Ahí nadie se iba a quejar. ¿Vos dónde practicás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PÚBLICO CALLADITO", AC, m=38)
    B, cielo = (12, 14, 24), (38, 44, 84)
    tp.rect(28, 80, 452, 362, fill=cielo)
    for i in range(18):
        tp.circle(40 + (i * 173) % 404, 92 + (i * 71) % 116, 1.8 + 1.2 * abs(math.sin(t * 2 + i)), fill=(255, 244, 206))
    tp.circle(376, 132, 34, fill=(255, 240, 190))
    tp.circle(388, 124, 7, fill=(236, 214, 160))
    tp.circle(366, 144, 5, fill=(236, 214, 160))
    tp.poly(P.suave([(20 + 8, 362), (28, 296), (120, 272), (240, 286), (360, 268), (452, 292), (452, 362)], 1), fill=(44, 74, 60))
    tp.line([(66, 300), (72, 220), (58, 172)], 13, (26, 22, 30))
    for a, b, c, d in ((70, 236, 104, 196), (64, 200, 34, 176), (68, 220, 42, 210), (100, 200, 116, 176)):
        tp.line([(a, b), (c, d)], 6, (26, 22, 30))
    for x, y, s, r in ((132, 330, 0.9, -5), (330, 326, 1.0, 4), (414, 340, 0.86, -3)):
        f = P.giro(x, y, s, r)
        tp.poly([f(-26, 14), f(-26, -36)] + [f(26 * math.cos(math.radians(a)), -36 - 24 * math.sin(math.radians(a))) for a in range(180, -1, -20)] + [f(26, 14)], fill=(150, 158, 172), outline=B, w=4)
        tp.line([f(0, -46), f(0, -16)], 5, (96, 104, 120))
        tp.line([f(-10, -36), f(10, -36)], 5, (96, 104, 120))
    tp.rect(182, 306, 284, 346, fill=(128, 136, 152), outline=B, w=4, r=5)
    m = 3 * math.sin(t * 5)
    x, y = 234, 238 + m * 0.5
    tp.line([(222, 304), (196, 316), (190, 348)], 17, B)
    tp.line([(246, 304), (268, 318), (270, 348)], 17, B)
    tp.line([(222, 304), (196, 316), (190, 348)], 11, (60, 58, 70))
    tp.line([(246, 304), (268, 318), (270, 348)], 11, (60, 58, 70))
    tp.rect(x - 24, y + 14, x + 24, y + 74, fill=(70, 68, 84), outline=B, w=4, r=11)
    tp.poly([(x - 8, y + 16), (x + 8, y + 16), (x, y + 44)], fill=WHITE)
    tp.line([(x, y + 20), (x, y + 42)], 5, (200, 50, 50))
    tp.circle(x, y, 21, fill=(124, 80, 54), outline=B, w=4)
    for d in (-7, 7):
        tp.line([(x + d - 4, y - 1), (x + d + 4, y - 1)], 3, B)
    tp.line([(x - 6, y + 9), (x, y + 11), (x + 6, y + 8)], 3, B)
    tp.ellipse(x - 34, y - 20, x + 34, y - 6, fill=(96, 74, 56), outline=B, w=3)
    tp.poly([(x - 20, y - 13), (x - 17, y - 36), (x + 17, y - 36), (x + 20, y - 13)], fill=(96, 74, 56), outline=B, w=3)
    guitar(tp, x - 6, y + 64, 0.27, 66, "acustica")
    tp.line([(x + 20, y + 26), (x + 44, y + 50), (x + 58, y + 34)], 10, (70, 68, 84))
    tp.circle(x + 60, y + 32, 7, fill=(124, 80, 54))
    s = 8 * math.sin(t * 12)
    tp.line([(x - 20, y + 26), (x - 38, y + 52), (x - 8, y + 62 + s)], 10, (70, 68, 84))
    tp.circle(x - 6, y + 62 + s, 7, fill=(124, 80, 54))
    P.notas(tp, t, 270, 336, 200, 106, 3, AC, 0.8)
    if t % 3.4 > 2.2:
        for i, xx in enumerate((132, 330, 414)):
            tp.text(xx, 264 - 5 * abs(math.sin(t * 8 + i)), "¡BRAVO!", "arialblack", 13, (206, 214, 236))


SPEC = P.spec(
    412, "oro", "blues", ['NO LE VENDIÓ EL', 'ALMA AL DIABLO:', '¡PRACTICÓ!'], 'verdad', 'diablo', '¡ES UN MITO!',
    fondos=[(None, 106), ('secreto', 161), ('cementerio', 124)],
    poses=[(None, 'señala'), ('diablo', 'susto'), ('verdad', 'explica'), ('secreto', 'explica'), ('cementerio', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('verdad', 'secreto', 'SE FUE UN TIEMPO Y', 'VOLVIÓ HECHO UN CRACK'), ('secreto', 'cementerio', 'TUVO UN MAESTRO:', 'IKE ZIMMERMAN'), ('cementerio', 'Vos', 'PRACTICABA DE NOCHE', 'EN UN CEMENTERIO')],
    preg=('Vos', '¿Y vos', 'dónde practicás?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
