"""568 Lo que quiere decir Kumbaya."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=568, nombre='Lo que quiere decir Kumbaya', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 72),
           texto='¿Sabés qué quiere decir Kumbaya? ¡Vení para acá! Sale de come by here, una frase en inglés, dicha con el acento de los afroamericanos de la costa de Georgia. Era un ruego a Dios: Señor, acercate. La grabación más antigua que se conoce es de mil novecientos veintiséis, en un cilindro de cera. ¿La cantaste en algún fogón?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "g"), 2.6) and 1
    B = (28, 40, 40)
    P.tit(tp, w, "CILINDRO DE CERA" if k else "KUM-BA-YA = VENÍ ACÁ", AC, m=36)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(30, 46, 86))
        for i in range(18):
            tp.circle(40 + (i * 71) % 400, 92 + (i * 43) % 80, 1.6 + abs(math.sin(t * 2 + i)), fill=(240, 240, 210))
        for x, e in ((58, 1.0), (108, 0.8), (376, 0.85), (424, 1.05)):
            for i in range(3):
                q = (36 - i * 8) * e
                if x - q > 24 and x + q < 456:
                    tp.poly([(max(28, x - q), 250 - i * 34 * e), (min(452, x + q), 250 - i * 34 * e), (x, 196 - i * 34 * e)], fill=(24, 74, 70))
        tp.rect(28, 246, 452, 360, fill=(50, 84, 66))
        tp.ellipse(130, 286, 350, 356, fill=(214, 130, 70))
        tp.ellipse(160, 296, 320, 350, fill=(246, 176, 90))
        for d in (-1, 1):
            tp.line([(240 - d * 36, 340), (240 + d * 36, 318)], 13, B)
            tp.line([(240 - d * 36, 340), (240 + d * 36, 318)], 7, (140, 88, 56))
        for e, col in ((1.0, (240, 96, 50)), (0.72, (255, 160, 60)), (0.42, (255, 232, 140))):
            f = 6 * math.sin(t * 11 + e * 5)
            tp.poly(P.suave([(240 - 30 * e, 326), (240 - 33 * e, 296), (240 - 14 * e, 276), (240 - 8 * e + f, 326 - 100 * e), (240 + 12 * e, 282), (240 + 32 * e, 300), (240 + 30 * e, 326)]), fill=col)
        s = math.sin(t * 2.6)
        for i, (x, ro, pe, pi_, g) in enumerate(((78, (240, 170, 80), (60, 40, 34), (238, 194, 158), None), (146, (220, 90, 90), (30, 24, 26), (120, 80, 58), None), (334, (110, 180, 220), (190, 130, 60), (244, 204, 170), None), (402, (170, 130, 210), (34, 28, 30), (150, 104, 76), None))):
            P.figura(tp, x + 4 * s, 346, 0.68, ro, pelo=pe, piel=pi_, brazos=(60 + 8 * s, 60 - 8 * s), codos=(30, 30), boca=0.3 + 0.6 * abs(math.sin(t * 4 + i * 0.4)), falda="corta" if i % 2 else None, largo=i % 2 == 1, pant=(60, 66, 90), gira=3 * s, borde=B)
        n = int(t * 2.2) % 3
        for i, l in enumerate(("KUM", "BA", "YA")):
            tp.text(150 + i * 90, 122 - (7 if i == n else 0), l, "arialblack", 36 if i == n else 29, (255, 224, 110) if i == n else WHITE)
    else:
        tp.rect(28, 82, 452, 360, fill=(236, 214, 176))
        for i in range(7):
            tp.line([(28, 100 + i * 34), (452, 100 + i * 34)], 2, (224, 198, 156))
        tp.rect(28, 310, 452, 360, fill=(150, 98, 64), outline=B, w=4)
        tp.rect(70, 252, 290, 314, fill=(170, 104, 60), outline=B, w=5, r=6)
        tp.rect(84, 264, 276, 302, fill=(196, 130, 80), outline=B, w=3, r=4)
        tp.text(180, 283, "AÑO 1926", "arialblack", 24, (255, 236, 190))
        tp.line([(112, 252), (112, 214)], 9, B)
        tp.line([(244, 252), (244, 214)], 9, B)
        tp.rect(120, 186, 236, 236, fill=(240, 196, 90), outline=B, w=5, r=9)
        for i in range(13):
            x = 126 + ((i * 8.6 + t * 22) % 106)
            tp.line([(x, 189), (x, 233)], 2, (204, 150, 60))
        a = t * 5
        tp.line([(244, 212), (268, 212), (268 + 15 * math.cos(a), 212 + 15 * math.sin(a))], 7, B)
        tp.circle(268 + 15 * math.cos(a), 212 + 15 * math.sin(a), 7, fill=(206, 80, 60), outline=B, w=2)
        nx = 136 + (t * 9) % 84
        tp.line([(nx, 187), (nx + 12, 164), (nx + 40, 156)], 7, B)
        tp.poly([(nx + 34, 148), (nx + 34, 164), (min(438, nx + 180), 224), (min(438, nx + 180), 96)], fill=(230, 160, 70), outline=B, w=5)
        tp.ellipse(min(438, nx + 180) - 15, 96, min(438, nx + 180) + 10, 224, fill=(120, 70, 44), outline=B, w=4)
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            P.nota(tp, 380 + 30 * u + 0, 300 - 40 * u, 0.9, (60, 130, 100)) if i == 9 else None
        P.notas(tp, t, 330, 440, 236, 306, 4, (40, 120, 90), 0.9)


SPEC = P.spec(
    568, "verde", "reggae", ['TODOS CANTAN', 'KUMBAYA…', '¿QUÉ DICE?'], 'come by', 'Veni para', '¡VENÍ!',
    fondos=[(None, 93), ('Georgia', 112), ('grabacion', 89)],
    poses=[(None, 'señala'), ('Veni para', 'susto'), ('come by', 'explica'), ('ruego', 'explica'), ('grabacion', 'festeja'), ('cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('come by', 'ruego', 'KUMBAYA =', 'COME BY HERE'), ('ruego', 'grabacion', 'UN RUEGO: «SEÑOR,', 'ACERCATE»'), ('grabacion', 'cantaste', 'LA MÁS ANTIGUA:', 'AÑO 1926')],
    preg=('cantaste', '¿La cantaste', 'en un fogón?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'grabacion'})
