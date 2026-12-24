"""702 El hit con botellas de leche."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=702, nombre='El hit con botellas de leche', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 80),
           texto='¡En Sweet Dreams hay botellas de leche tocando! El dúo Eurythmics estaba lleno de deudas y grababa en un altillo. Para el medio del tema querían un sonido raro. Agarraron botellas, les fueron echando agua hasta que cada una dio la nota justa, y les pegaron con palitos. Ese tema llegó al número uno en Estados Unidos. ¿Qué cosa de tu cocina suena bien?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "u"), 2.3)
    B = (30, 50, 60)
    P.tit(tp, w, ("SIN UN PESO", "AFINANDO CON AGUA", "¡DISCO DE LECHE!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def botella(x, y, e, agua, col=(120, 200, 230), on=False, ang=0):
        z = P.giro(x, y, e, ang)
        forma = [z(-22, 0), z(-25, -8), z(-25, -74), z(-20, -92), z(-12, -108), z(-12, -126), z(12, -126), z(12, -108), z(20, -92), z(25, -74), z(25, -8), z(22, 0)]
        tp.poly(forma, fill=(236, 248, 250), outline=B, w=5 * e)
        h = 6 + 66 * agua
        tp.poly([z(-21, -4), z(-21, -h), z(21, -h), z(21, -4)], fill=col)
        tp.line([z(-14, -70), z(-14, -40)], 5 * e, WHITE)
        tp.poly([z(-15, -122), z(-15, -134), z(15, -134), z(15, -122)], fill=(255, 220, 110) if on else (230, 90, 90), outline=B, w=4 * e)

    def annie(x, y, e, **o):
        P.figura(tp, x, y, e, (50, 50, 66), pelo=(240, 120, 50), falda=None, largo=False, pant=(50, 50, 66), borde=B, **o)
        h = y - 190 * e
        tp.poly(P.suave([(x - 31 * e, h + 16 * e), (x - 28 * e, h - 10 * e), (x, h - 20 * e), (x + 28 * e, h - 10 * e), (x + 31 * e, h + 16 * e), (x + 16 * e, h + 4 * e), (x - 16 * e, h + 4 * e)]), fill=(240, 120, 50), outline=B, w=3 * e)

    def dave(x, y, e, **o):
        P.figura(tp, x, y, e, (120, 80, 160), pelo=(110, 70, 44), barba=(110, 70, 44), falda=None, largo=False, pant=(60, 70, 100), lentes=True, borde=B, **o)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(206, 160, 120))
        tp.poly([(44, 82), (150, 82), (44, 210)], fill=(166, 116, 84))
        tp.poly([(446, 82), (340, 82), (446, 210)], fill=(166, 116, 84))
        tp.rect(44, 330, 446, 360, fill=(150, 100, 74))
        tp.circle(245, 124, 30, fill=(160, 214, 240), outline=B, w=6)
        tp.line([(245, 94), (245, 154)], 4, B)
        tp.line([(215, 124), (275, 124)], 4, B)
        tp.rect(184, 258, 306, 334, fill=(80, 84, 100), outline=B, w=6, r=6)
        for d in (-1, 1):
            c = (245 + d * 30, 286)
            tp.circle(*c, 20, fill=(230, 230, 236), outline=B, w=4)
            for i in range(3):
                q = t * 3 + i * 2.09
                tp.line([c, (c[0] + 15 * math.cos(q), c[1] + 15 * math.sin(q))], 4, B)
        for i in range(5):
            tp.rect(200 + i * 20, 314, 212 + i * 20, 326, fill=((230, 80, 80), (250, 200, 90))[(i + int(t * 4)) % 2])
        annie(116, 352, 0.94, brazos=(20, 34), codos=(30, 70), boca=-0.4)
        dave(376, 352, 0.94, brazos=(34, 20), codos=(70, 30), boca=-0.4)
        tp.text(116, 122, "¿PLATA?", "arialblack", 21, B)
        tp.text(384, 122, "CERO", "arialblack", 23, (200, 50, 50))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(190, 236, 226))
        tp.rect(44, 316, 446, 360, fill=(180, 120, 80), outline=B, w=5)
        u = (t * 1.6) % 5
        for i in range(5):
            on = int(u) == i
            botella(96 + i * 60, 318, 1.0, 0.95 - i * 0.2, on=on)
            if on:
                P.rayos(tp, 96 + i * 60, 184, 12, 26, 7, (230, 90, 60), t, 5)
        f = u % 1
        i = int(u)
        x = 96 + i * 60 + (60 * smooth(max(0, (f - 0.55) / 0.45)) if i < 4 else -240 * smooth(max(0, (f - 0.55) / 0.45)))
        y = 226 - 34 * (1 - abs(1 - 2 * f)) if f > 0.12 else 226
        tp.line([(x + 14, y - 4), (x + 84, y - 70)], 13, B)
        tp.line([(x + 14, y - 4), (x + 84, y - 70)], 7, (240, 200, 130))
        tp.circle(x + 14, y - 4, 12, fill=(230, 90, 90), outline=B, w=4)
        tp.circle(x + 84, y - 70, 14, fill=(244, 206, 170), outline=B, w=4)
        tp.text(106, 112, "GRAVE", "arialblack", 20, B)
        tp.text(388, 112, "AGUDO", "arialblack", 20, B)
        P.notas(tp, t, 384, 428, 300, 160, 2, (0, 120, 130), 0.7)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 130))
        for i in range(12):
            q = i * math.pi / 6 + t * 0.25
            tp.poly([(min(446, max(44, a)), min(360, max(82, b))) for a, b in ((245, 220), (245 + 330 * math.cos(q), 220 + 330 * math.sin(q)), (245 + 330 * math.cos(q + 0.26), 220 + 330 * math.sin(q + 0.26)))], fill=(255, 238, 180))
        for x, h, c, n in ((132, 44, (190, 200, 210), "2"), (358, 30, (220, 160, 110), "3"), (245, 78, (250, 190, 60), "1")):
            tp.rect(x - 54, 360 - h, x + 54, 360, fill=c, outline=B, w=5)
            tp.text(x, 360 - h / 2 + 1, n, "arialblack", 30 if h > 40 else 22, B)
        botella(245, 282 - 7 * abs(math.sin(t * 5)), 1.1, 0.7, col=(255, 252, 244), on=True)
        for d in (-1, 1):
            tp.circle(245 + d * 9, 232 - 7 * abs(math.sin(t * 5)), 4, fill=B)
        tp.arc(245, 240 - 7 * abs(math.sin(t * 5)), 9, 20, 160, 4, B)
        annie(132, 316, 0.72, brazos=(150, 60), codos=(10, 30), boca=1.0)
        dave(358, 330, 0.72, brazos=(60, 150), codos=(30, 10), boca=1.0)
        for i in range(18):
            x = 52 + (i * 157.3) % 386
            tp.rect(x, 88 + (i * 71.3 + t * 80) % 262, x + 8, 94 + (i * 71.3 + t * 80) % 262, fill=((230, 80, 90), (60, 160, 200), (120, 190, 90))[i % 3])


SPEC = P.spec(
    702, "turquesa", "pop", ['ESTE HIT TIENE', 'BOTELLAS', 'DE LECHE'], 'El duo', 'botellas de leche', '¿¡BOTELLAS!?',
    fondos=[(None, 86), ('El duo', 114), ('Ese tema', 103)],
    poses=[(None, 'señala'), ('botellas de leche', 'susto'), ('El duo', 'explica'), ('Agarraron', 'explica'), ('cada una', 'festeja'), ('Ese tema', 'festeja'), ('Que cosa', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El duo', 'Agarraron', 'EURYTHMICS,', 'EN UN ALTILLO'), ('Agarraron', 'Ese tema', 'MÁS AGUA =', 'OTRA NOTA'), ('Ese tema', 'Que cosa', 'NÚMERO UNO EN', 'ESTADOS UNIDOS')],
    preg=('Que cosa', '¿Qué cosa de tu', 'cocina suena bien?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Agarraron', 'u': 'Ese tema'})
