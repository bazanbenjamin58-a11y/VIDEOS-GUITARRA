"""705 El instrumento de diez cuerdas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=705, nombre='El instrumento de diez cuerdas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 80),
           texto='¡La Biblia nombra un instrumento de diez cuerdas! Se llama decacordio: deca es diez, y cordio, cuerdas. Está en el Salmo noventa y dos, para alabar a la mañana y a la noche. En hebreo se dice asor, que significa, simplemente: diez. ¿Y qué forma tenía? Los estudiosos todavía lo discuten. ¡Cuatro cuerdas más que tu guitarra! ¿Te animarías a afinarlo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "f"), 2.3)
    B = (80, 40, 20)
    P.tit(tp, w, ("DECACORDIO", "DE DÍA Y DE NOCHE", "¿Y QUÉ FORMA TENÍA?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    oro = (246, 196, 90)

    def lira(x, y, e, n, on=-1, num=False):
        z = P.giro(x, y, e, 0)
        for d in (-1, 1):
            pts = [z(d * 60, -30), z(d * 84, -100), z(d * 78, -160), z(d * 92, -204)]
            tp.line(P.suave(pts)[:-6], 27 * e, B)
            tp.line(P.suave(pts)[:-6], 17 * e, oro)
        tp.line([z(-104, -186), z(104, -186)], 24 * e, B)
        tp.line([z(-104, -186), z(104, -186)], 14 * e, (200, 120, 60))
        tp.poly(P.suave([z(-78, -46), z(0, -56), z(78, -46), z(86, -6), z(50, 24), z(0, 30), z(-50, 24), z(-86, -6)]), fill=(220, 140, 70), outline=B, w=6 * e)
        for i in range(n):
            u = -58 + 116 * i / (n - 1)
            a = 4 * math.sin(t * 40) if i == on else 0
            tp.line([z(u, -180), z(u + a, -90), z(u, 4)], (6 if i == on else 4) * e, (210, 50, 40) if i == on else (255, 250, 230))
            if num and i == on:
                q = z(u, -212)
                tp.text(q[0], q[1], str(i + 1), "arialblack", 30 * e, (210, 50, 40))
        tp.line([z(-62, 4), z(62, 4)], 9 * e, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 170))
        lira(240, 330, 1.0, 10, int(t * 3) % 10, True)
        P.notas(tp, t, 58, 112, 310, 140, 2, (210, 80, 40), 0.9)
        P.notas(tp, t + 1.2, 370, 424, 310, 140, 2, (210, 80, 40), 0.9)
    elif k == 1:
        tp.rect(28, 82, 240, 360, fill=(255, 206, 130))
        tp.rect(240, 82, 452, 360, fill=(44, 50, 104))
        for i in range(12):
            q = i * math.pi / 6 + t * 0.4
            tp.line([(92 + 38 * math.cos(q), 132 + 38 * math.sin(q)), (92 + 48 * math.cos(q), 132 + 48 * math.sin(q))], 6, (250, 170, 50))
        tp.circle(92, 132, 30, fill=(255, 226, 90), outline=(240, 160, 40), w=5)
        tp.circle(396, 130, 30, fill=(255, 246, 210))
        tp.circle(410, 122, 27, fill=(44, 50, 104))
        for i, (x, y) in enumerate(((270, 100), (318, 130), (350, 98), (280, 168), (432, 178), (344, 176))):
            tp.circle(x, y, 2.6 + 1.2 * math.sin(t * 4 + i), fill=(255, 250, 220))
        tp.rect(28, 326, 240, 360, fill=(180, 190, 100))
        tp.rect(240, 326, 452, 360, fill=(40, 70, 90))
        P.figura(tp, 240, 350, 1.08, (220, 90, 60), pelo=(50, 36, 30), brazos=(30, 56), codos=(80, 60), boca=1.0, falda="larga", largo=False, barba=(50, 36, 30), faja=(250, 200, 90), panio=(250, 236, 200), borde=B)
        P.lira(tp, 288, 256, 0.66, oro, B, ang=8, t=t)
        P.notas(tp, t, 120, 176, 250, 130, 2, (200, 70, 40), 0.8)
        P.notas(tp, t + 1.1, 336, 420, 310, 210, 2, (255, 220, 120), 0.8)
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 232, 200))
        for i, (x, a) in enumerate(((94, "¿ASÍ?"), (240, "¿ASÍ?"), (386, "¿O ASÍ?"))):
            on = int(t * 1.5) % 3 == i
            tp.rect(x - 64, 90, x + 64, 236, fill=(255, 214, 120) if on else WHITE, outline=B, w=5, r=10)
            tp.text(x, 106, a, "arialblack", 17, (200, 60, 40) if on else B)
        lira(94, 214, 0.45, 10)
        x = 240
        tp.poly([(x - 46, 224), (x - 40, 128), (x - 26, 122), (x + 46, 224)], fill=oro, outline=B, w=5)
        tp.poly([(x - 33, 211), (x - 29, 146), (x + 18, 211)], fill=(255, 250, 230), outline=B, w=3)
        for i in range(10):
            u = i / 9
            tp.line([(x - 32 + 46 * u, 210), (x - 30 + 41 * u, 149 + 54 * u)], 2.4, (120, 70, 40))
        x = 386
        tp.poly([(x - 50, 220), (x - 38, 126), (x + 38, 126), (x + 50, 220)], fill=(220, 140, 70), outline=B, w=5)
        tp.circle(x, 184, 13, fill=(110, 60, 36), outline=B, w=3)
        for i in range(10):
            tp.line([(x - 40 + 80 * i / 9, 214), (x - 32 + 64 * i / 9, 132)], 2.4, (255, 250, 230))
        P.figura(tp, 240, 357, 0.55, (90, 120, 160), pelo=(236, 232, 226), brazos=(56, 152), codos=(36, 52), boca=-0.2, falda=None, largo=False, lentes=True, borde=B)
        tp.text(110, 304, "¿¿¿???", "arialblack", 32 + 2 * s, (200, 60, 40))
        tp.text(372, 304, "MMM…", "arialblack", 32, B)


SPEC = P.spec(
    705, "naranja", "folk", ['LA BIBLIA NOMBRA', 'UN INSTRUMENTO', 'DE 10 CUERDAS'], 'Se llama', 'diez cuerdas', '¿¡DIEZ!?',
    fondos=[(None, 150), ('Esta en', 153), ('Y que forma', 107)],
    poses=[(None, 'señala'), ('diez cuerdas', 'susto'), ('Se llama', 'explica'), ('Esta en', 'festeja'), ('En hebreo', 'explica'), ('Y que forma', 'susto'), ('Cuatro cuerdas', 'festeja'), ('Te animarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'Esta en', 'DECA = DIEZ,', 'CORDIO = CUERDAS'), ('Esta en', 'Y que forma', 'SALMO 92:', 'DE DÍA Y DE NOCHE'), ('Y que forma', 'Te animarias', 'NADIE SABE BIEN', 'QUÉ FORMA TENÍA')],
    preg=('Te animarias', '¿Te animarías a', 'afinarlo?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'Está en', 'f': 'Y qué forma'})
