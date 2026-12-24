"""699 El pianista que gobernó un país."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=699, nombre='El pianista que gobernó un país', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 82),
           texto='¡Este pianista llegó a primer ministro! Ignacy Paderewski llenaba teatros en todo el mundo, pero su país, Polonia, no existía en el mapa: se lo habían repartido tres imperios. En la Primera Guerra dio más de trescientos conciertos, y en cada uno hablaba de Polonia. En mil novecientos diecinueve gobernó el país renacido y firmó el Tratado de Versalles. ¿A qué músico votarías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "m"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¿Y POLONIA?", "¡Y OTRA COSA MÁS!", "FIRME AQUÍ")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def pade(x, y, e, **o):
        P.figura(tp, x, y, e, (56, 50, 64), pelo=(224, 170, 90), falda=None, largo=False, pant=(56, 50, 64), borde=B, **o)
        h = y - 162 * e
        for i in range(9):
            q = math.pi + i * math.pi / 8
            tp.circle(x + 33 * e * math.cos(q), h - 8 * e + 32 * e * math.sin(q), 14 * e, fill=(224, 170, 90), outline=B, w=3 * e)
        tp.ellipse(x - 28 * e, h - 30 * e, x + 28 * e, h - 2 * e, fill=(224, 170, 90))
        tp.poly(P.suave([(x - 15 * e, h + 13 * e), (x, h + 8 * e), (x + 15 * e, h + 13 * e), (x + 8 * e, h + 17 * e), (x, h + 14 * e), (x - 8 * e, h + 17 * e)]), fill=(224, 170, 90), outline=B, w=2 * e)
        tp.poly([(x, y - 121 * e), (x - 14 * e, y - 129 * e), (x - 14 * e, y - 113 * e)], fill=WHITE, outline=B, w=3 * e)
        tp.poly([(x, y - 121 * e), (x + 14 * e, y - 129 * e), (x + 14 * e, y - 113 * e)], fill=WHITE, outline=B, w=3 * e)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(170, 210, 230))
        a = 3 * math.sin(t * 2)
        tp.poly([(40, 130), (120, 104), (214, 128), (236, 206), (204, 262), (150, 300), (40, 330)], fill=(226, 180, 120), outline=B, w=5)
        tp.poly([(214, 128), (300, 92), (440, 100), (440, 260), (330, 246), (286, 200), (236, 206)], fill=(150, 190, 130), outline=B, w=5)
        tp.poly([(204, 262), (236, 206), (286, 200), (330, 246), (440, 260), (440, 360), (110, 360), (150, 300)], fill=(210, 150, 160), outline=B, w=5)
        tp.poly([(246 + u, 206 + v_) for u, v_ in ((-42, -22), (-16, -38), (18, -34), (44, -14), (38, 20), (10, 32), (-26, 24))], fill=(255, 246, 222))
        tp.text(110, 210, "ALEMANIA", "arialblack", 17, B)
        tp.text(370, 168, "RUSIA", "arialblack", 20, B)
        tp.text(306, 320, "AUSTRIA", "arialblack", 19, B)
        x, y = 246, 206
        pts = [(-42, -22), (-16, -38), (18, -34), (44, -14), (38, 20), (10, 32), (-26, 24)]
        n = len(pts)
        for i in range(n):
            p0, p1 = pts[i], pts[(i + 1) % n]
            for j in range(3):
                u0, u1 = j / 3 + 0.04, j / 3 + 0.2
                tp.line([(x + p0[0] + (p1[0] - p0[0]) * u0, y + p0[1] + (p1[1] - p0[1]) * u0), (x + p0[0] + (p1[0] - p0[0]) * u1, y + p0[1] + (p1[1] - p0[1]) * u1)], 6, (200, 40, 40))
        tp.text(x, y - 2 + a, "¿?", "arialblack", 40, (200, 40, 40))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(120, 40, 50))
        tp.poly([(130, 82), (210, 82), (290, 346), (50, 346)], fill=(180, 90, 80))
        tp.rect(40, 326, 440, 360, fill=(110, 60, 46))
        tp.poly([(236, 232), (420, 232), (434, 258), (434, 280), (236, 280)], fill=(40, 34, 42), outline=B, w=6)
        tp.poly([(256, 228), (424, 228), (440, 158), (290, 148)], fill=(60, 52, 62), outline=B, w=6)
        tp.line([(350, 230), (344, 180)], 6, B)
        P.teclado(tp, 232, 256, 330, 278, 8, [], (255, 206, 70), B)
        for x in (252, 416):
            tp.line([(x, 280), (x, 350)], 12, B)
        pade(158, 352, 1.0, brazos=(24, 112 + 10 * s), codos=(40, 20), boca=1.0)
        for q in (4, 0):
            tp.rect(206 - q, 94 - q, 350 + q, 138 + q, fill=B if q else WHITE, r=12)
        tp.poly([(214, 128), (204, 156), (238, 136)], fill=WHITE)
        tp.line([(212, 140), (204, 156), (236, 141)], 4, B)
        tp.rect(224, 104, 262, 116, fill=WHITE, outline=B, w=3)
        tp.rect(224, 116, 262, 128, fill=(220, 40, 60), outline=B, w=3)
        tp.text(306, 116, "¡LIBRE!", "arialblack", 19, B)
    else:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 160))
        for i in range(3):
            tp.poly([(76 + i * 128, 262)] + [(76 + i * 128 + 36 + 36 * math.cos(q), 150 - 36 * math.sin(q)) for q in [math.pi - j * math.pi / 10 for j in range(11)]] + [(148 + i * 128, 262)], fill=(200, 226, 240), outline=(200, 150, 70), w=6)
        pade(186, 350, 1.02, brazos=(24, 40), codos=(30, 50), boca=0.7)
        tp.rect(40, 292, 440, 360, fill=(150, 80, 56), outline=B, w=6)
        tp.rect(40, 292, 440, 306, fill=(190, 120, 80), outline=B, w=4)
        z = P.giro(286, 286, 1, 0)
        tp.poly([(218, 298), (232, 256), (372, 256), (358, 298)], fill=(255, 250, 232), outline=B, w=5)
        for i in range(3):
            tp.line([(246 - i * 3, 266 + i * 9), (350 - i * 3, 266 + i * 9)], 2.6, (170, 160, 150))
        q = 14 * math.sin(t * 5)
        tp.line([(286 + q, 284), (322 + q, 226)], 8, B)
        tp.poly(P.suave([(300 + q, 262), (308 + q, 226), (342 + q, 186), (344 + q, 214), (322 + q, 248)]), fill=WHITE, outline=B, w=4)
        tp.circle(280 + q * 0.4, 262, 12, fill=(244, 206, 170), outline=B, w=4)
        tp.line([(398, 292), (398, 170)], 7, B)
        for i, c in enumerate((WHITE, (220, 40, 60))):
            a = [(398 - j * 6, 172 + i * 21 + 3 * math.sin(t * 4 + j * 0.8)) for j in range(9)]
            tp.poly(a + [(u, v_ + 21) for u, v_ in a[::-1]], fill=c, outline=B, w=3)


SPEC = P.spec(
    699, "lacre", "vals", ['DE PIANISTA', 'A PRIMER', 'MINISTRO'], 'Ignacy', 'primer ministro', '¿¡UN PIANISTA!?',
    fondos=[(None, 91), ('En la Primera', 97), ('En mil nov', 107)],
    poses=[(None, 'señala'), ('primer ministro', 'susto'), ('Ignacy', 'explica'), ('no existia', 'susto'), ('En la Primera', 'explica'), ('En mil nov', 'festeja'), ('firmo', 'explica'), ('A que musico', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ignacy', 'En la Primera', 'POLONIA NO ESTABA', 'EN EL MAPA'), ('En la Primera', 'En mil nov', '300 CONCIERTOS', 'POR SU PAÍS'), ('En mil nov', 'A que musico', 'PRIMER MINISTRO,', 'AÑO 1919')],
    preg=('A que musico', '¿A qué músico', 'votarías?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'En la Primera', 'm': 'En mil nov'})
