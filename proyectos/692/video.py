"""692 El disco de rock hecho en un sótano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=692, nombre='El disco de rock hecho en un sótano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 78),
           texto='¡Uno de los debuts más vendidos del rock se grabó casi entero en un sótano! Tom Scholz era ingeniero: trabajaba en una fábrica de cámaras, y con el sueldo armó un estudio en casa. Las discográficas lo rechazaron seis años. En mil novecientos setenta y seis salió Boston, con More Than a Feeling: ¡más de diecisiete millones de copias! ¿Qué grabarías en tu cuarto?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (80, 40, 16)
    P.tit(tp, w, ("ABAJO DE LA CASA", "NO, NO Y NO", "¡A LAS NUBES!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 210, fill=(60, 70, 130))
        tp.circle(396, 116, 17, fill=(255, 240, 190))
        for i in range(12):
            tp.circle(44 + (i * 83.7) % 390, 90 + (i * 29.3) % 80, 2, fill=WHITE)
        tp.poly([(120, 150), (240, 88), (360, 150)], fill=(200, 80, 60), outline=B, w=6)
        tp.rect(136, 148, 344, 212, fill=(250, 226, 180), outline=B, w=6)
        for x in (160, 290):
            tp.rect(x, 160, x + 34, 192, fill=(110, 130, 170), outline=B, w=4)
        tp.rect(226, 164, 256, 212, fill=(130, 76, 50), outline=B, w=4)
        tp.rect(28, 208, 452, 360, fill=(120, 80, 60))
        tp.rect(28, 208, 452, 220, fill=(90, 160, 80))
        for i in range(12):
            tp.ellipse(36 + (i * 97.3) % 60 + (360 if i % 2 else 0) * 0.98, 236 + (i * 31.7) % 110, 48 + (i * 97.3) % 60 + (360 if i % 2 else 0) * 0.98 - 4, 243 + (i * 31.7) % 110, fill=(90, 58, 44))
        tp.rect(104, 224, 376, 352, fill=(255, 220, 150), outline=B, w=6)
        tp.line([(240, 226), (240, 238)], 4, B)
        tp.circle(240, 244, 8, fill=(255, 250, 200), outline=B, w=3)
        P.figura(tp, 178, 350, 0.56, (70, 130, 170), pelo=(130, 90, 50), brazos=(18, 18), codos=(0, 0), boca=0.8, falda=None, largo=False, pant=(70, 80, 120), guita="electrica", borde=B)
        tp.rect(270, 290, 366, 348, fill=(110, 116, 130), outline=B, w=5)
        for i in range(2):
            tp.circle(296 + i * 44, 272, 19, fill=(60, 60, 72), outline=B, w=4)
            q = t * 3
            for j in range(3):
                tp.line([(296 + i * 44, 272), (296 + i * 44 + 15 * math.cos(q + j * 2.09), 272 + 15 * math.sin(q + j * 2.09))], 3, (200, 206, 220))
        for i in range(6):
            tp.line([(282 + i * 14, 302), (282 + i * 14, 336)], 3, B)
            y = 319 + 11 * math.sin(t * 1.4 + i * 1.3)
            tp.rect(278 + i * 14, y - 4, 286 + i * 14, y + 4, fill=(255, 190, 80), outline=B, w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(230, 214, 200))
        n = min(6, 1 + int(P.tramo(t, TT, "d", 2.6, 2.8) * 6))
        for i in range(6):
            x, y = 120 + (i % 3) * 122, 152 + (i // 3) * 108
            q = P.giro(x, y, 1, (-5, 4, -3, 5, -4, 3)[i])
            tp.poly([q(-50, -38), q(50, -38), q(50, 38), q(-50, 38)], fill=WHITE, outline=B, w=5)
            for j in range(4):
                tp.line([q(-38, -24 + j * 13), q(38 - (j % 2) * 18, -24 + j * 13)], 3, (190, 180, 176))
            if i < n:
                tp.poly([q(-40, -4), q(40, -18), q(43, 6), q(-37, 20)], fill=(220, 50, 40), outline=B, w=3)
                tp.text(q(1, 1)[0], q(1, 1)[1], "NO", "arialblack", 21, WHITE)
        tp.text(240, 336, "AÑO %d" % n, "arialblack", 27, (200, 80, 20))
    else:
        tp.rect(28, 82, 452, 360, fill=(40, 40, 90))
        for i in range(26):
            tp.circle(36 + (i * 137.7) % 410, 88 + (i * 61.3) % 260, 1.6 + (i % 3) * 0.6, fill=WHITE)
        y = 212 + 7 * math.sin(t * 2.2)
        x = 172
        for i in range(5):
            q = 10 * abs(math.sin(t * 9 + i))
            a = (i - 2) * 24
            tp.poly([(x + a - 11, y + 66), (x + a + 11, y + 66), (x + a * 1.3, min(356, y + 104 + q + (2 - abs(i - 2)) * 12))], fill=(255, 150, 60))
            tp.poly([(x + a - 6, y + 66), (x + a + 6, y + 66), (x + a * 1.2, min(350, y + 88 + q))], fill=(255, 230, 120))
        P.disco(tp, x, y, 76, (240, 90, 50), t, 1.0)
        tp.ellipse(x - 116, y + 34, x + 116, y + 74, fill=(200, 206, 220), outline=B, w=6)
        for i in range(7):
            tp.circle(x - 84 + i * 28, y + 54, 7, fill=((255, 220, 90), (255, 110, 90))[(i + int(t * 5)) % 2], outline=B, w=3)
        n = 17.0 * min(1, P.tramo(t, TT, "n", 2.6, 2.8) * 1.25)
        tp.text(350, 170, "%d" % round(n), "arialblack", 66, (255, 220, 90))
        tp.text(350, 226, "MILLONES", "arialblack", 26, WHITE)
        tp.text(350, 258, "DE COPIAS", "arialblack", 23, WHITE)


SPEC = P.spec(
    692, "naranja", "rock", ['UN SÓTANO,', '17 MILLONES', 'DE DISCOS'], 'Tom', 'un sotano', '¿¡EN UN SÓTANO!?',
    fondos=[(None, 96), ('Las disco', 87), ('En mil nov', 103)],
    poses=[(None, 'señala'), ('un sotano', 'susto'), ('Tom', 'explica'), ('con el sueldo', 'explica'), ('Las disco', 'susto'), ('En mil nov', 'explica'), ('diecisiete', 'festeja'), ('Que grabarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tom', 'Las disco', 'INGENIERO DE DÍA,', 'MÚSICO DE NOCHE'), ('Las disco', 'En mil nov', 'SEIS AÑOS', 'DE RECHAZOS'), ('En mil nov', 'Que grabarias', 'BOSTON, 1976:', '17 MILLONES')],
    preg=('Que grabarias', '¿Qué grabarías', 'en tu cuarto?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Las disco', 'n': 'En mil nov'})
