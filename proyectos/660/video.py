"""660 El teclado con una orquesta adentro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=660, nombre='El teclado con una orquesta adentro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 80),
           texto='¡Este teclado tiene una orquesta grabada adentro! Se llama Mellotron, y es de los años sesenta: sin chips ni computadora. Debajo de cada tecla hay una cinta con una nota de verdad: violines, coros, flautas. Apretás, y la cinta corre. Pero ojo: a los ocho segundos se termina, ¡y hay que soltar! Las flautas de Strawberry Fields salen de ahí. ¿Las reconocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("o", "f"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("UNA CINTA POR TECLA", "¡SE ACABA!", "¡ESAS FLAUTAS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(240, 226, 206))
        tp.rect(52, 98, 428, 346, fill=(120, 74, 50), outline=B, w=6, r=8)
        tp.rect(66, 168, 414, 334, fill=(50, 36, 60), outline=B, w=4)
        h = int(t * 1.7) % 8
        N = ("VIOLÍN", "CORO", "FLAUTA", "CHELO", "VIOLÍN", "CORO", "FLAUTA", "CHELO")
        for i in range(8):
            x = 74 + i * 42
            d = 9 if i == h else 0
            tp.rect(x, 112 + d, x + 38, 164 + d, fill=(255, 226, 120) if i == h else (252, 248, 238), outline=B, w=4, r=4)
            tp.rect(x + 11, 176, x + 27, 300, fill=(150, 90, 60), outline=B, w=2)
            o = (t * 60) % 20 if i == h else 0
            for j in range(6):
                y = 180 + j * 20 + o
                if y < 296:
                    tp.line([(x + 13, y), (x + 25, y)], 3, (196, 136, 96))
            tp.circle(x + 19, 314, 13, fill=(200, 206, 220), outline=B, w=3)
            a = t * 6 if i == h else 0
            tp.line([(x + 19 - 9 * math.cos(a), 314 - 9 * math.sin(a)), (x + 19 + 9 * math.cos(a), 314 + 9 * math.sin(a))], 3, B)
            if i == h:
                tp.rect(x + 3, 192, x + 35, 206, fill=(255, 90, 90), outline=B, w=3)
        x = 74 + h * 42 + 19
        xx = min(376, max(104, x))
        tp.rect(xx - 48, 226, xx + 48, 258, fill=WHITE, outline=B, w=4, r=6)
        tp.text(xx, 242, N[h], "arialblack", 20, (150, 50, 160))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(60, 36, 90))
        r_ = min(1, P.tramo(t, TT, "o", 2.4, 3.0) * 1.2)
        n = 8 - int(8 * r_)
        tp.text(146, 170, str(n), "arialblack", 104, (255, 90, 110) if n < 3 else (255, 226, 120))
        tp.text(146, 236, "SEGUNDOS", "arialblack", 21, WHITE)
        tp.rect(66, 268, 226, 300, fill=(40, 24, 60), outline=WHITE, w=4, r=6)
        tp.rect(71, 273, 71 + 150 * (1 - r_), 295, fill=(255, 90, 110) if n < 3 else (120, 230, 150))
        for x, q in ((290, 1 - r_), (400, r_)):
            R = 20 + 26 * q
            tp.circle(x, 142, R, fill=(150, 90, 60), outline=B, w=4)
            tp.circle(x, 142, 13, fill=(220, 224, 236), outline=B, w=3)
            for i in range(3):
                a = t * 5 + i * 2.09
                tp.line([(x, 142), (x + 12 * math.cos(a), 142 + 12 * math.sin(a))], 3, B)
        tp.line([(290, 142 + 20 + 26 * (1 - r_)), (320, 200), (370, 200), (400, 142 + 20 + 26 * r_)], 5, (196, 136, 96))
        tp.rect(330, 190, 360, 214, fill=(255, 90, 90), outline=B, w=4, r=3)
        tp.rect(262, 250, 428, 336, fill=(24, 18, 30), outline=B, w=4)
        for i in range(5):
            d = 6 if i == 2 and r_ < 0.97 else 0
            tp.rect(268 + i * 31, 254 + d, 268 + i * 31 + 29, 330 + d * 0.5, fill=(255, 226, 120) if d else (252, 248, 238), outline=B, w=3, r=3)
        tp.text(345, 234, "¡SOLTÁ!", "arialblack", 21 + 3 * s, (255, 226, 120))
    else:
        tp.rect(34, 82, 446, 360, fill=(150, 210, 170))
        tp.poly([(34, 300), (90, 276), (150, 266), (210, 276), (270, 282), (340, 262), (400, 268), (446, 284), (446, 360), (34, 360)], fill=(100, 170, 110))
        for i, (x, y, e) in enumerate(((84, 316, 0.9), (398, 320, 1.0), (330, 338, 0.7), (150, 340, 0.7))):
            z = P.giro(x, y, e, 6 * math.sin(t * 2 + i))
            tp.poly([z(0, 30), z(-22, 10), z(-26, -10), z(-14, -22), z(14, -22), z(26, -10), z(22, 10)], fill=(226, 50, 70), outline=B, w=4)
            tp.poly([z(-20, -22), z(-8, -16), z(0, -20), z(8, -16), z(20, -22), z(8, -32), z(0, -28), z(-8, -32)], fill=(70, 150, 80), outline=B, w=3)
            for a, b in ((-10, -6), (8, -8), (-4, 8), (12, 6), (0, -14)):
                tp.circle(*z(a, b), 2, fill=(255, 226, 150))
        for i, (x, y, a, c) in enumerate(((236, 236, -24, (214, 220, 236)), (236, 176, -14, (255, 214, 110)))):
            z = P.giro(x, y + 4 * math.sin(t * 2.4 + i), 1, a)
            tp.poly([z(-140, -10), z(140, -10), z(140, 10), z(-140, 10)], fill=c, outline=B, w=5)
            tp.line([z(-104, -10), z(-104, 10)], 4, B)
            tp.ellipse(z(-122, 0)[0] - 7, z(-122, 0)[1] - 5, z(-122, 0)[0] + 7, z(-122, 0)[1] + 5, fill=B)
            for j in range(7):
                q = z(-60 + j * 28, 0)
                tp.circle(*q, 7 if (int(t * 5) + j) % 7 else 5, fill=(240, 244, 250) if j % 2 else B, outline=B, w=3)
        P.notas(tp, t, 60, 150, 124, 210, 3, (150, 50, 160), 1.0)
        P.notas(tp, t + 1, 330, 430, 190, 250, 3, (150, 50, 160), 0.9)


SPEC = P.spec(
    660, "violeta", "rock", ['TIENE UNA', 'ORQUESTA', 'ADENTRO'], 'Se llama', 'orquesta', '¿¡ADENTRO!?',
    fondos=[(None, 87), ('Pero ojo', 111), ('Las flautas', 120)],
    poses=[(None, 'señala'), ('orquesta', 'susto'), ('Se llama', 'explica'), ('Debajo de', 'explica'), ('Pero ojo', 'susto'), ('soltar', 'susto'), ('Las flautas', 'festeja'), ('Las reconoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'Pero ojo', 'MELLOTRON: UNA', 'CINTA POR TECLA'), ('Pero ojo', 'Las flautas', 'CADA NOTA DURA', '8 SEGUNDOS'), ('Las flautas', 'Las reconoces', 'STRAWBERRY FIELDS,', 'LAS FLAUTAS')],
    preg=('Las reconoces', '¿Las', 'reconocés?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'Pero ojo', 'f': 'Las flautas de'})
