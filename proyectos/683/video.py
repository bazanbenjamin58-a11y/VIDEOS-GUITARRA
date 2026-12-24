"""683 La sinfonía de la ciudad sitiada."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=683, nombre='La sinfonía de la ciudad sitiada', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 78),
           texto='¡Esta sinfonía se tocó en una ciudad sin comida! Leningrado, agosto de mil novecientos cuarenta y dos: casi un año sitiada. De la orquesta de la radio quedaban quince músicos. Buscaron soldados que supieran tocar, y muchos se desmayaban en los ensayos. ¡Y tocaron entera la Séptima de Shostakóvich! La radio la pasó para todos: hasta para el enemigo. ¿Qué música te da fuerza?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "r"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("SOLO QUINCE", "¡UNO MÁS, MAESTRO!", "¡QUE ESCUCHEN TODOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def nieve(n):
        for i in range(n):
            x = 34 + (i * 157.3 + (i * i * 31.7) % 97 + 9 * math.sin(t + i)) % 412
            y = 86 + (i * 89.7 + (i * i * 17.3) % 71 + t * 40) % 268
            tp.circle(x, y, 3, fill=WHITE)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(130, 150, 184))
        for i, (x, h) in enumerate(((60, 120), (116, 160), (316, 150), (372, 110))):
            tp.rect(x, 340 - h, x + 50, 340, fill=(100, 112, 144), outline=B, w=4)
            for a in range(int(h / 32)):
                for b in range(2):
                    tp.rect(x + 9 + b * 20, 350 - h + a * 32, x + 20 + b * 20, 366 - h + a * 32, fill=(60, 70, 100))
            tp.poly([(x - 4, 342 - h), (x + 54, 342 - h), (x + 46, 334 - h), (x + 4, 334 - h)], fill=WHITE)
        tp.rect(178, 214, 304, 340, fill=(120, 130, 160), outline=B, w=4)
        tp.poly([(178, 214), (190, 170), (241, 146), (292, 170), (304, 214)], fill=(214, 180, 90), outline=B, w=5)
        tp.line([(241, 146), (241, 108)], 6, B)
        tp.rect(28, 336, 452, 360, fill=(230, 238, 248))
        for i in range(15):
            x = 52 + i * 27
            tp.circle(x, 306, 10, fill=(244, 206, 170), outline=B, w=3)
            tp.poly([(x - 11, 340), (x - 8, 318), (x + 8, 318), (x + 11, 340)], fill=((70, 80, 120), (110, 70, 80), (80, 100, 90))[i % 3], outline=B, w=3)
        nieve(26)
        tp.text(241, 246, "15", "arialblack", 44, WHITE)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 160, 160))
        tp.rect(28, 326, 452, 360, fill=(120, 96, 90))
        P.figura(tp, 98, 352, 0.94, (60, 64, 84), pelo=(90, 80, 76), brazos=(60, 110), codos=(30, 20), boca=0.0, falda=None, largo=False, pant=(50, 54, 72), lentes=True, borde=B)
        a = 12 * math.sin(t * 3)
        tp.line([(158, 206), (186, 176 + a)], 4, WHITE)
        c = 5 * math.sin(t * 1.6)
        P.figura(tp, 250, 352, 0.92, (90, 104, 80), pelo=(60, 44, 36), brazos=(-115, 98), codos=(-5, 70), boca=0.1, falda=None, largo=False, pant=(80, 92, 70), panio=None, sombrero=(90, 104, 80), borde=B)
        P.trompeta(tp, 250 + 99, 352 - 149, 0.6, (240, 200, 90), B, -7 + 0.4 * c)
        z = P.giro(384, 344, 1, 0)
        tp.ellipse(334, 318, 414, 348, fill=(110, 70, 80), outline=B, w=5)
        tp.circle(424, 326, 20, fill=(244, 206, 170), outline=B, w=5)
        tp.poly([(414, 308), (438, 308), (445, 326), (438, 340), (434, 318)], fill=(90, 60, 40), outline=B, w=3)
        tp.line([(411, 326), (420, 326)], 3, B)
        for i in range(4):
            q = t * 3 + i * 1.57
            tp.poly([(400 + 32 * math.cos(q) + d, 292 + 10 * math.sin(q) + e_) for d, e_ in ((0, -6), (2, -2), (6, 0), (2, 2), (0, 6), (-2, 2), (-6, 0), (-2, -2))], fill=(255, 220, 90), outline=B, w=2)
        P.notas(tp, t, 330, 440, 126, 250, 4, (40, 70, 160), 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 90, 140))
        tp.rect(28, 326, 452, 360, fill=(226, 234, 246))
        nieve(18)
        tp.line([(130, 330), (130, 146)], 13, B)
        tp.line([(130, 330), (130, 146)], 6, (150, 160, 180))
        for d in (-1, 1):
            tp.poly([(130 + d * 8, 146), (130 + d * 58, 116), (130 + d * 58, 186), (130 + d * 8, 158)], fill=(190, 198, 214), outline=B, w=5)
            for i in range(3):
                u = (t * 1.0 + i / 3) % 1
                if d > 0 or u < 0.3:
                    tp.arc(130 + d * 58, 150, 14 + 54 * u, -46 if d > 0 else 134, 46 if d > 0 else 226, 5, (255, 220, 110))
        for i in range(4):
            x = 54 + i * 34 + (24 if i > 1 else 0)
            P.monigote(tp, x, 350, 0.42, ((200, 70, 80), (80, 140, 190), (220, 160, 70), (110, 160, 110))[i], (70, 50, 40), (244, 206, 170), brazos=(30, 30), boca=1, borde=B, pant=(60, 60, 90))
        for i in range(5):
            tp.poly(P.suave([(290 + a + (i % 2) * 14, 318 - i * 16 + b) for a, b in ((-18, 0), (-12, -8), (12, -8), (18, 0), (12, 8), (-12, 8))]), fill=(190, 160, 110), outline=B, w=3)
        for i, x in enumerate((358, 412)):
            tp.poly([(x - 20, 350), (x - 16, 312), (x + 16, 312), (x + 20, 350)], fill=(110, 116, 110), outline=B, w=4)
            tp.circle(x, 294, 17, fill=(244, 206, 170), outline=B, w=4)
            tp.poly([(x - 21, 292), (x - 17, 274), (x, 268), (x + 17, 274), (x + 21, 292)], fill=(90, 96, 92), outline=B, w=4)
            for d in (-1, 1):
                tp.circle(x + d * 6, 297, 2.4, fill=B)
            tp.ellipse(x - 4, 302, x + 4, 308, fill=B)
        P.notas(tp, t, 210, 430, 126, 236, 6, (255, 220, 110), 0.9)


SPEC = P.spec(
    683, "azul", "epica", ['SINFONÍA EN', 'UNA CIUDAD', 'SIN COMIDA'], 'Leningrado', 'sin comida', '¿¡SIN COMIDA!?',
    fondos=[(None, 101), ('Buscaron', 148), ('La radio la', 117)],
    poses=[(None, 'señala'), ('sin comida', 'susto'), ('Leningrado', 'explica'), ('quince musicos', 'susto'), ('Buscaron', 'explica'), ('entera', 'festeja'), ('La radio la', 'explica'), ('Que musica', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Leningrado', 'Buscaron', 'LENINGRADO, 1942:', 'QUEDABAN QUINCE'), ('Buscaron', 'La radio la', 'TOCARON CASI', 'SIN FUERZAS'), ('La radio la', 'Que musica', 'LA ESCUCHÓ', 'TODA LA CIUDAD')],
    preg=('Que musica', '¿Qué música', 'te da fuerza?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Buscaron', 'r': 'La radio la'})
