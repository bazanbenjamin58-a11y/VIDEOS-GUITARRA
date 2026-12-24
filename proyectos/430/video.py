"""430 Tocó la guitarra mientras lo operaban."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=430, nombre='Tocó la guitarra mientras lo operaban', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Le operaban el cerebro, y él tocaba la guitarra! Musa Manzini, músico sudafricano de jazz, estaba despierto, con su guitarra, en plena cirugía. ¿Para qué? Para que los médicos vieran que no tocaban la parte que mueve los dedos. ¡Y la operación salió bien! ¿Vos te animarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "QUIRÓFANO CON SOLO", AC, m=38)
    B = (14, 18, 28)
    tp.rect(28, 80, 452, 362, fill=(196, 232, 236))
    for i in range(1, 9):
        tp.line([(28 + i * 47, 80), (28 + i * 47, 362)], 2, (176, 216, 222))
    for i in range(1, 6):
        tp.line([(28, 80 + i * 47), (452, 80 + i * 47)], 2, (176, 216, 222))
    tp.line([(196, 80), (196, 100)], 8, (140, 156, 170))
    tp.poly([(150, 112), (242, 112), (300, 262), (96, 262)], fill=(228, 248, 240))
    tp.poly([(146, 116), (160, 98), (232, 98), (246, 116)], fill=(230, 236, 242), outline=B, w=4)
    for j in range(3):
        tp.circle(168 + j * 28, 115, 8, fill=(255, 246, 180))
    tp.rect(292, 92, 444, 208, fill=(20, 28, 44), outline=B, w=5, r=8)
    x, y = 336, 142
    tp.poly(P.suave([(x - 32, y + 6), (x - 28, y - 18), (x - 6, y - 30), (x + 18, y - 26), (x + 34, y - 8), (x + 32, y + 12), (x + 14, y + 20), (x - 14, y + 20)]), fill=(240, 160, 176), outline=WHITE, w=3)
    for d in ((-14, -14), (4, -10), (-4, 6), (16, 4)):
        tp.arc(x + d[0], y + d[1], 8, 20, 220, 3, (200, 100, 124))
    k = 0.5 + 0.5 * math.sin(t * 9)
    tp.circle(x + 6, y - 20, 7 + 3 * k, fill=P.lerp3((255, 214, 80), WHITE, k))
    tp.text(412, 122, "DEDOS", "arialblack", 14, (255, 214, 80))
    tp.text(412, 146, "OK", "arialblack", 27, (90, 230, 130))
    pts = []
    for i in range(35):
        u = (i / 12 - t * 1.3) % 1
        pts.append((300 + i * 4, 186 - 16 * math.exp(-((u - 0.5) / 0.05) ** 2) + 8 * math.exp(-((u - 0.62) / 0.05) ** 2)))
    tp.line(pts, 4, (90, 230, 130))
    tp.rect(60, 306, 420, 326, fill=(140, 200, 210), outline=B, w=4, r=8)
    tp.rect(220, 326, 250, 362, fill=(150, 164, 178), outline=B, w=4)
    tp.poly(P.suave([(176, 306), (182, 272), (230, 262), (330, 270), (408, 284), (412, 306)], 5), fill=(92, 184, 176), outline=B, w=4)
    tp.rect(92, 286, 150, 308, fill=WHITE, outline=B, w=4, r=10)
    tp.circle(132, 266, 27, fill=(132, 86, 58), outline=B, w=4)
    tp.poly([(106, 262)] + [(132 + 28 * math.cos(math.radians(a)), 266 + 28 * math.sin(math.radians(a))) for a in range(190, 300, 12)] + [(142, 250), (120, 264)], fill=(120, 200, 230), outline=B, w=3)
    tp.circle(142, 262, 3.4, fill=B)
    tp.circle(155, 264, 3.2, fill=B)
    tp.line([(140, 277), (148, 281), (156, 276)], 3.4, WHITE)
    m = 5 * math.sin(t * 13)
    guitar(tp, 224, 268, 0.33, 74, "acustica")
    tp.line([(180, 288), (196, 306), (224, 278 + m)], 15, B)
    tp.line([(180, 288), (196, 306), (224, 278 + m)], 10, (132, 86, 58))
    tp.circle(226, 276 + m, 9, fill=(132, 86, 58), outline=B, w=3)
    tp.line([(196, 270), (270, 236), (316, 246)], 14, B)
    tp.line([(196, 270), (270, 236), (316, 246)], 9, (132, 86, 58))
    tp.circle(318, 246 + m * 0.3, 9, fill=(132, 86, 58), outline=B, w=3)
    P.monigote(tp, 64, 312, 1.0, (70, 170, 160), brazos=(20, 112 + m))
    tp.poly([(42, 192), (44, 172), (84, 172), (86, 192)], fill=(50, 140, 134), outline=B, w=3)
    tp.rect(48, 198, 80, 214, fill=WHITE, outline=B, w=2, r=4)
    P.notas(tp, t, 196, 280, 226, 124, 3, (222, 80, 60), 0.75)


SPEC = P.spec(
    430, "cian", "blues", ['LE OPERABAN EL', 'CEREBRO… ¡Y ÉL', 'TOCABA!'], 'Musa', 'guitarra', '¡DESPIERTO!',
    fondos=[(None, 111), ('despierto', 78), ('medicos', 87)],
    poses=[(None, 'señala'), ('guitarra', 'susto'), ('Musa', 'explica'), ('despierto', 'explica'), ('medicos', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Musa', 'despierto', 'MUSA MANZINI,', 'MÚSICO DE JAZZ'), ('despierto', 'medicos', 'DESPIERTO EN PLENA', 'OPERACIÓN'), ('medicos', 'Vos', 'ASÍ CUIDABAN LA', 'ZONA DE LOS DEDOS')],
    preg=('Vos', '¿Vos te', 'animarías?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
