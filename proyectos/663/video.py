"""663 La guitarra con forma de pera."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=663, nombre='La guitarra con forma de pera', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 74),
           texto='¡Esta guitarra tiene forma de pera y doce cuerdas! Es la guitarra portuguesa, la del fado. Las cuerdas van de a dos, y se afina con un abanico de tornillos. ¿Y hay una sola? ¡No, hay dos! La de Lisboa suena más brillante, y termina en un caracol. La de Coímbra es más grave, y termina en una lágrima. ¿Con cuál te quedás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "l"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡PERA CON CUERDAS!", "¡QUÉ ABANICO!", "¿CUÁL ES CUÁL?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def pera(z, c, c2):
        tp.poly(P.suave([z(0, 92), z(56, 74), z(76, 26), z(64, -18), z(34, -52), z(13, -78), z(-13, -78), z(-34, -52), z(-64, -18), z(-76, 26), z(-56, 74)]), fill=c, outline=B, w=6)
        tp.circle(*z(0, 2), 25, fill=(60, 34, 24), outline=c2, w=6)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 226, 190))
        z = P.giro(150, 232, 0.94, 84)
        pera(z, (222, 160, 84), (120, 60, 40))
        tp.poly([z(-13, -60), z(13, -60), z(11, -214), z(-11, -214)], fill=(70, 40, 30), outline=B, w=4)
        for i in range(8):
            y = -84 - i * 16
            tp.line([z(-12, y), z(12, y)], 2, (220, 200, 160))
        tp.poly([z(-12, -214), z(12, -214), z(34, -254), z(-34, -254)], fill=(222, 190, 100), outline=B, w=4)
        for i in range(6):
            tp.circle(*z(-28 + i * 11.2, -262), 4.6, fill=(222, 190, 100), outline=B, w=2)
        tp.rect(*(lambda a, b: (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))(z(-22, 48), z(22, 55)), fill=(70, 40, 30))
        for i in range(12):
            x = -11 + (i // 2) * 4.2 + (i % 2) * 1.6
            v_ = 1.4 * math.sin(t * 30 + i)
            tp.line([z(x + v_, 50), z(x * 0.8, -214)], 1.1, (250, 250, 240))
        x, y = 392, 316
        tp.poly(P.suave([(x, y + 26), (x + 24, y + 14), (x + 27, y - 6), (x + 13, y - 24), (x + 8, y - 42), (x - 8, y - 42), (x - 13, y - 24), (x - 27, y - 6), (x - 24, y + 14)]), fill=(190, 210, 80), outline=B, w=4)
        tp.line([(x, y - 44), (x + 5, y - 58)], 5, (110, 70, 40))
        tp.poly([(x + 5, y - 52), (x + 26, y - 62), (x + 20, y - 46)], fill=(90, 160, 80), outline=B, w=2)
        tp.text(332, 320, "=", "arialblack", 44, (200, 60, 40))
        P.notas(tp, t, 90, 300, 124, 150, 4, (200, 60, 40), 0.8)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(120, 60, 50))
        C = (245, 356)
        for i in range(12):
            q = math.radians(-90 + (i - 5.5) * 5.4)
            tp.line([(245 + (i - 5.5) * 7, 356), (C[0] + 190 * math.cos(q) * 1.0, C[1] + 176 * math.sin(q))], 2.4, (240, 236, 220))
        P0 = [(C[0] + r * math.cos(math.radians(a)), C[1] + r * math.sin(math.radians(a))) for r, a in [(228, -128 + i * 4) for i in range(20)] + [(132, -52 - i * 4) for i in range(20)]]
        tp.poly(P0, fill=(226, 190, 90), outline=B, w=6)
        h = int(t * 1.6) % 12
        for i in range(12):
            q = math.radians(-90 + (i - 5.5) * 6.0)
            a_ = (C[0] + 150 * math.cos(q), C[1] + 150 * math.sin(q))
            b_ = (C[0] + 214 * math.cos(q), C[1] + 214 * math.sin(q))
            c_ = (C[0] + 246 * math.cos(q), C[1] + 246 * math.sin(q))
            tp.line([a_, b_], 9, (120, 84, 40))
            tp.line([a_, b_], 4, (250, 236, 180))
            u = 0.2 + 0.6 * (0.5 + 0.5 * math.sin(i * 2.1 + (t * 1.6 if i == h else 0)))
            tp.circle(a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u, 5.5, fill=(200, 60, 40), outline=B, w=2)
            tp.circle(*c_, 10.5, fill=(255, 226, 130) if i == h else (226, 190, 90), outline=B, w=3)
            g = t * 6 if i == h else i
            tp.line([(c_[0] - 7 * math.cos(g), c_[1] - 7 * math.sin(g)), (c_[0] + 7 * math.cos(g), c_[1] + 7 * math.sin(g))], 3, B)
        tp.text(94, 336, "12", "arialblack", 38, (255, 226, 140))
        tp.text(394, 336, "6 × 2", "arialblack", 26, (255, 226, 140))
    else:
        for i, (x0, c, n) in enumerate(((44, (255, 214, 150), "LISBOA"), (245, (170, 206, 226), "COÍMBRA"))):
            tp.rect(x0, 82, x0 + 201, 360, fill=c)
            x = x0 + 100
            tp.poly([(x - 15, 316), (x + 15, 316), (x + 13, 262), (x - 13, 262)], fill=(70, 40, 30), outline=B, w=4)
            tp.poly([(x - 14, 264), (x + 14, 264), (x + 44, 206), (x - 44, 206)], fill=(226, 190, 90), outline=B, w=5)
            for j in range(6):
                tp.circle(x - 40 + j * 16, 198, 7, fill=(250, 226, 140), outline=B, w=3)
            tp.poly([(x - 13, 194), (x + 13, 194), (x + 9, 164), (x - 9, 164)], fill=(150, 90, 56), outline=B, w=4)
            if i == 0:
                S = [(x + (4 + 3.7 * a) * math.cos(a - 0.6), 136 + (4 + 3.7 * a) * math.sin(a - 0.6)) for a in [j * 0.3 for j in range(32)]]
                tp.circle(x, 136, 40, fill=(190, 124, 76), outline=B, w=5)
                tp.line(S, 6, B)
            else:
                q = 1 + 0.03 * s
                tp.poly([(x, 92), (x - 21 * q, 134), (x + 21 * q, 134)], fill=(190, 124, 76), outline=B, w=5)
                tp.circle(x, 146, 25 * q, fill=(190, 124, 76), outline=B, w=5)
                tp.poly([(x, 101), (x - 17 * q, 138), (x + 17 * q, 138)], fill=(190, 124, 76))
                tp.ellipse(x - 13, 142, x - 3, 158, fill=(226, 170, 120))
            tp.text(x, 338, n, "arialblack", 25, B)
        tp.line([(245, 82), (245, 360)], 5, WHITE)


SPEC = P.spec(
    663, "turquesa", "milonga", ['¿GUITARRA CON', 'FORMA DE', 'PERA?'], 'Es la', 'de pera', '¿¡DE PERA!?',
    fondos=[(None, 98), ('Las cuerdas', 80), ('Y hay una', 100)],
    poses=[(None, 'señala'), ('de pera', 'susto'), ('Es la', 'explica'), ('Las cuerdas', 'explica'), ('Y hay una', 'susto'), ('La de Lisboa', 'explica'), ('lagrima', 'festeja'), ('Con cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es la', 'Las cuerdas', 'LA GUITARRA', 'DEL FADO'), ('Las cuerdas', 'Y hay una', 'DOCE CUERDAS', 'DE A PARES'), ('Y hay una', 'Con cual', '¿LISBOA O', 'COÍMBRA?')],
    preg=('Con cual', '¿Con cuál', 'te quedás?'),
    lado='izq', transicion='persiana', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Las cuerdas', 'l': 'La de Lisboa'})
