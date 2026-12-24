"""575 El acordeón que le ganó al diablo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=575, nombre='El acordeón que le ganó al diablo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 68),
           texto='¡Cuenta la leyenda que este hombre venció al diablo con un acordeón! Francisco el Hombre volvía de noche en su burro, tocando por los caminos de La Guajira, cuando otro acordeón le contestó. ¡Era el diablo, y tocaba mejor! Entonces Francisco cantó el Credo al revés, y el diablo salió corriendo. ¿Conocías esta leyenda del vallenato?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("o", "c"), 2.3)
    B = (20, 14, 30)
    P.tit(tp, w, ("DE NOCHE Y EN BURRO", "¿QUIÉN ANDA AHÍ?", "¡PATITAS PARA QUÉ!")[k], AC, m=35)
    tp.rect(34, 82, 446, 360, fill=(46, 40, 96))
    tp.circle(372, 132, 33, fill=(255, 240, 200))
    for i in range(20):
        tp.circle(46 + (i * 89) % 390, 90 + (i * 47) % 130, 1.6 + 0.8 * abs(math.sin(t * 2 + i)), fill=(230, 226, 255))
    tp.poly([(34, 268), (120, 238), (210, 262), (310, 232), (446, 262), (446, 360), (34, 360)], fill=(70, 60, 110))
    tp.rect(34, 300, 446, 360, fill=(130, 90, 90))
    def cactus(x, y, s):
        for g, col in ((22, B), (14, (60, 130, 100))):
            tp.line([(x, y), (x, y - 74 * s)], g * s, col)
            tp.line([(x, y - 30 * s), (x - 24 * s, y - 30 * s), (x - 24 * s, y - 54 * s)], g * 0.8 * s, col)
            tp.line([(x, y - 40 * s), (x + 22 * s, y - 40 * s), (x + 22 * s, y - 62 * s)], g * 0.8 * s, col)
    def fuelle(x, y, s, a, c1, c2):
        q = (30 + 16 * a) * s
        tp.poly([(x - q, y - 24 * s), (x + q, y - 24 * s), (x + q, y + 24 * s), (x - q, y + 24 * s)], fill=(250, 240, 230), outline=B, w=3)
        for i in range(1, 8):
            tp.line([(x - q + 2 * q * i / 8, y - 24 * s), (x - q + 2 * q * i / 8, y + 24 * s)], 3, c2)
        for d in (-1, 1):
            tp.rect(x + d * q - 10 * s, y - 29 * s, x + d * q + 10 * s, y + 29 * s, fill=c1, outline=B, w=4, r=4)
            for i in range(3):
                tp.circle(x + d * q, y - 16 * s + i * 16 * s, 3.6 * s, fill=WHITE)
    cactus(64, 312, 0.9)
    a = math.sin(t * 4)
    if k < 2:
        bx = 150 + 4 * math.sin(t * 1.4)
        y = 336 - 3 * abs(math.sin(t * 4))
        for i, dx in enumerate((-46, -30, 34, 50)):
            q = 9 * math.sin(t * 4 + i * math.pi / 2) if k == 0 else 0
            tp.line([(bx + dx, y - 48), (bx + dx + q, 350)], 13, B)
            tp.line([(bx + dx, y - 48), (bx + dx + q, 348)], 7, (150, 136, 140))
        tp.ellipse(bx - 64, y - 88, bx + 64, y - 34, fill=(150, 136, 140), outline=B, w=5)
        tp.line([(bx + 46, y - 66), (bx + 80, y - 104)], 33, B)
        tp.line([(bx + 46, y - 66), (bx + 80, y - 104)], 24, (150, 136, 140))
        for d in (0, 13):
            tp.poly([(bx + 70 + d, y - 114), (bx + 66 + d, y - 154), (bx + 82 + d, y - 116)], fill=(150, 136, 140), outline=B, w=4)
        tp.ellipse(bx + 66, y - 126, bx + 122, y - 88, fill=(150, 136, 140), outline=B, w=5)
        tp.ellipse(bx + 100, y - 114, bx + 126, y - 88, fill=(206, 190, 190), outline=B, w=3)
        tp.circle(bx + 88, y - 112, 4.4, fill=B)
        tp.line([(bx - 62, y - 66), (bx - 82, y - 40 + 5 * a)], 6, B)
        P.monigote(tp, bx - 8, y - 48, 0.86, (240, 236, 226), pelo=(40, 30, 30), piel=(160, 110, 80), brazos=(40, 40), boca=0.6 if k == 0 else 0.2, borde=B)
        tp.ellipse(bx - 44, y - 164, bx + 28, y - 150, fill=(236, 206, 140), outline=B, w=4)
        tp.ellipse(bx - 26, y - 180, bx + 10, y - 154, fill=(236, 206, 140), outline=B, w=4)
        fuelle(bx - 8, y - 88, 0.72, a, (206, 60, 60), (206, 60, 60))
        P.notas(tp, t, 70, 220, 170, 116, 3, (255, 214, 110), 0.9)
    if k == 1:
        x, y = 366, 346
        for r_ in (74, 60):
            tp.circle(x, y - 84, r_ + 4 * a, fill=(120, 40, 70) if r_ > 70 else (170, 50, 66))
        P.monigote(tp, x, y, 1.04, (150, 26, 40), pelo=(40, 14, 24), piel=(226, 74, 60), brazos=(44, 44), boca=0.8, borde=B)
        for d in (-1, 1):
            tp.poly([(x + d * 10, y - 142), (x + d * 24, y - 146), (x + d * 25, y - 172)], fill=(250, 236, 200), outline=B, w=3)
        fuelle(x, y - 52, 0.86, -a, (40, 20, 30), (150, 26, 40))
        P.notas(tp, t * 1.4, 290, 440, 170, 120, 3, (255, 110, 90), 1.0)
    if k == 2:
        u = ((t - TT["c"]) if TT else (t % 2.3)) / 1.6
        x = min(470, 250 + 190 * max(0, u - 0.25))
        s = math.sin(t * 6)
        P.figura(tp, 134, 350, 1.02, (240, 236, 226), pelo=(40, 30, 30), piel=(160, 110, 80), brazos=(44, 44), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(240, 236, 226), sombrero=(236, 206, 140), borde=B)
        fuelle(134, 268, 0.92, a, (206, 60, 60), (206, 60, 60))
        if x < 416:
            P.monigote(tp, x, 344 - 8 * abs(s), 0.86, (150, 26, 40), pelo=(40, 14, 24), piel=(226, 74, 60), brazos=(130, 130), boca=-0.9, borde=B)
            for d in (-1, 1):
                tp.poly([(x + d * 8, 224 - 8 * abs(s)), (x + d * 20, 221 - 8 * abs(s)), (x + d * 21, 199 - 8 * abs(s))], fill=(250, 236, 200), outline=B, w=3)
        for i in range(5):
            q = min(420, x - 46 - i * 26)
            if q > 214:
                tp.circle(q, 340 - (i % 2) * 6, 13 - i * 1.6, fill=(226, 206, 206))
        for i, l in enumerate("OERC"):
            v_ = (t * 0.6 + i * 0.2) % 1
            tp.text(200 + i * 40 + 14 * v_, 150 + (i % 2) * 24 - 10 * v_, l, "arialblack", 34, (255, 226, 120))


SPEC = P.spec(
    575, "violeta", "folk", ['LE GANÓ AL', 'DIABLO CON UN', 'ACORDEÓN'], 'Francisco', 'diablo', '¡AL DIABLO!',
    fondos=[(None, 94), ('contesto', 85), ('Credo', 157)],
    poses=[(None, 'señala'), ('diablo', 'susto'), ('Francisco', 'explica'), ('contesto', 'explica'), ('Credo', 'festeja'), ('Conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Francisco', 'contesto', 'FRANCISCO EL HOMBRE,', 'LA GUAJIRA'), ('contesto', 'Credo', 'LE CONTESTÓ', 'OTRO ACORDEÓN'), ('Credo', 'Conocias', '¡EL CREDO', 'AL REVÉS!')],
    preg=('Conocias', '¿Conocías esta', 'leyenda?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'contesto', 'c': 'Credo'})
