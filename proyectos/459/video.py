"""459 La orquesta de elefantes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=459, nombre='La orquesta de elefantes', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡Hay una orquesta de elefantes, y ya grabó tres discos! En Tailandia, un compositor y un cuidador les hicieron instrumentos gigantes: tambores, xilofones, gongs. Las personas solo les marcan cuándo empezar y cuándo parar. ¡El resto lo improvisan ellos, con la trompa! ¿Irías a verlos en vivo?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SOLO DE TROMPA", AC, m=41)
    B, gr, gr2 = (50, 42, 50), (156, 164, 184), (128, 136, 158)
    tp.rect(28, 80, 452, 362, fill=(255, 232, 170))
    for x, h in ((60, 150), (240, 120), (416, 160)):
        tp.line([(x, 320), (x + 6, 320 - h)], 13, (150, 104, 60))
        for a in range(190, 351, 32):
            q = math.radians(a + 4 * math.sin(t * 2 + a))
            p = [(x + 6 + r * math.cos(q), 320 - h + r * math.sin(q) + (r / 40) ** 2 * 11) for r in (0, 16, 30, 44)]
            tp.line([(min(449, max(31, c)), max(84, d)) for c, d in p], 9, (90, 170, 80))
    tp.rect(28, 316, 452, 362, fill=(200, 170, 100))
    b = t * 3.4
    def ele(x, y, s, d, k):
        f = (b + k * 0.5) % 1
        g = abs(math.sin(math.pi * f))
        z = lambda p, q: (x + d * p * s, y + q * s)
        for p in (-58, -26, 14, 44):
            tp.rect(min(z(p, 0)[0], z(p + 22, 0)[0]), z(0, -44)[1], max(z(p, 0)[0], z(p + 22, 0)[0]), y, fill=gr2 if p in (-26, 44) else gr, outline=B, w=4, r=7 * s)
        tp.poly(P.suave([z(-70, -60), z(-60, -108), z(-10, -122), z(50, -110), z(68, -70), z(56, -34), z(-54, -34)]), fill=gr, outline=B, w=5)
        tp.line([z(-68, -80), z(-84, -58 + 8 * math.sin(t * 5))], 5, B)
        tp.circle(*z(72, -106), 38 * s, fill=gr, outline=B, w=5)
        o = 6 * math.sin(t * 3 + k)
        tp.poly(P.suave([z(58, -132), z(26 - o, -140), z(12 - o, -108), z(26 - o, -76), z(54, -80)]), fill=gr2, outline=B, w=4)
        tp.poly(P.suave([z(50, -122), z(33 - o, -126), z(25 - o, -108), z(33 - o, -90), z(50, -94)]), fill=(236, 176, 176))
        tp.circle(*z(84, -112), 4 * s + 1, fill=B)
        tp.line([z(80, -124), z(92, -122)], 3, B)
        tip = z(136, -58 - 46 * g)
        tr = P.suave([z(98, -104), z(124, -88), z(130, -60), z(122, -52 - 20 * g), tip], 5) if False else [z(96, -104), z(116, -92), z(126, -76), z(130, -66 - 20 * g), tip]
        tp.line(tr, 25 * s, B)
        tp.line(tr, 17 * s, gr)
        tp.poly([z(92, -84), z(104, -70), z(118, -74), z(100, -90)], fill=WHITE, outline=B, w=2)
        fin = z(166, -40 - 62 * g)
        tp.line([tip, fin], 8, B)
        tp.line([tip, fin], 4, (206, 156, 96))
        tp.circle(*fin, 11 * s, fill=(226, 60, 60), outline=B, w=3)
        return f, fin
    f, p = ele(98, 352, 0.92, 1, 0)
    tp.poly([(204, 322), (290, 322), (278, 356), (216, 356)], fill=(196, 60, 50), outline=B, w=5)
    tp.ellipse(204, 308, 290, 336, fill=P.lerp3((250, 236, 204), WHITE, 1 - f), outline=B, w=5)
    tp.line([(212, 344), (282, 344)], 5, (250, 200, 80))
    for d in range(2):
        if f < 0.6:
            tp.arc(247, 318, 46 + 20 * d + 24 * f, 214, 326, 4, P.lerp3((220, 70, 40), (255, 232, 170), f / 0.6))
    g, p = ele(398, 300, 0.62, -1, 1)
    for i in range(6):
        on = i == int(b) * 2 % 6 and g < 0.6
        tp.rect(300 + i * 25, 306 + i, 321 + i * 25, 352 - i * 3, fill=(255, 206, 80) if on else (190, 120, 60), outline=B, w=3, r=3)
    P.notas(tp, t, 214, 320, 262, 100, 5, (220, 90, 30), 0.85)


SPEC = P.spec(
    459, "naranja", "folk", ['ESTA ORQUESTA', 'TOCA CON', 'LA TROMPA'], 'Tailandia', 'elefantes', '¡ELEFANTES!',
    fondos=[(None, 133), ('tambores', 85), ('improvisan', 123)],
    poses=[(None, 'señala'), ('elefantes', 'susto'), ('Tailandia', 'explica'), ('tambores', 'explica'), ('improvisan', 'festeja'), ('Irias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tailandia', 'tambores', 'THAI ELEPHANT', 'ORCHESTRA'), ('tambores', 'improvisan', 'INSTRUMENTOS', 'GIGANTES'), ('improvisan', 'Irias', 'ELLOS ELIGEN', 'QUÉ TOCAR')],
    preg=('Irias', '¿Irías a', 'verlos?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
