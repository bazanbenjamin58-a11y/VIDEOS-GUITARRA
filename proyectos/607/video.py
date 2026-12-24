"""607 El coro de una sola palabra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=607, nombre='El coro de una sola palabra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 76),
           texto='¡El coro más corto de la Biblia tiene una sola palabra! Cuando David llevó el arca a Jerusalén, los músicos cantaron un salmo larguísimo. ¿Y el pueblo? Al final contestó todo junto: ¡amén! En hebreo es como decir: así es, estoy de acuerdo. Primera de Crónicas dieciséis. ¿Vos sos de los que cantan todo, o de los que dicen amén?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "h"), 2.3)
    B = (28, 40, 40)
    P.tit(tp, w, ("¿YA TERMINÓ?", "¡AMÉÉÉN!", "AMÉN = «ASÍ ES»")[k], AC, m=46)
    s = math.sin(t * 3)
    if k == 2:
        tp.rect(28, 82, 452, 360, fill=(250, 236, 200))
        P.rayos(tp, 240, 222, 104, 134, 20, (240, 214, 150), t, 11)
        z = P.giro(240, 222, 1 + 0.03 * s, -3)
        tp.poly([z(-150, -84), z(150, -84), z(150, 84), z(-150, 84)], fill=(60, 140, 90), outline=B, w=6)
        tp.text(*z(0, -34), "AMÉN", "arialblack", 60, (255, 236, 150))
        tp.text(*z(0, 28), "«ASÍ ES»", "arialblack", 29, WHITE)
        tp.text(*z(0, 62), "ESTOY DE ACUERDO", "arialblack", 18, (200, 240, 210))
        return
    tp.rect(28, 82, 452, 360, fill=(250, 220, 160))
    tp.poly([(28, 250), (140, 214), (300, 240), (452, 206), (452, 360), (28, 360)], fill=(222, 184, 120), outline=B, w=4)
    if k == 0:
        P.figura(tp, 104, 318, 0.98, (70, 120, 180), pelo=(60, 40, 30), brazos=(30, 56), codos=(80, 60), boca=0.4 + 0.5 * abs(s), falda="larga", largo=False, faja=(240, 214, 130), barba=(60, 40, 30), borde=B)
        P.lira(tp, 144, 238, 0.56, (214, 150, 80), B, ang=8, t=t)
        n = 7
        for i in range(n):
            u = (t * 0.25 + i / n) % 1
            x, y = 176 + 250 * u, 150 + 26 * math.sin(u * 9 + t)
            P.nota(tp, x, y + 10, 0.9, ((206, 70, 60), (60, 110, 170), (40, 130, 80))[i % 3])
        for i in range(5):
            x = 216 + i * 50
            P.monigote(tp, x, 356, 0.7, ((190, 90, 70), (90, 140, 110), (150, 100, 160), (220, 170, 80), (100, 120, 170))[i], pelo=((60, 40, 30), (110, 80, 50), (40, 30, 30))[i % 3], brazos=(18, 18), boca=0.0 if i != 2 else 0.9, borde=B)
        tp.text(330, 218, "Z…", "arialblack", 24 + 3 * s, (120, 100, 90))
    else:
        for f_ in range(3):
            for i in range(8 - f_ % 2):
                x, y = 60 + (f_ % 2) * 26 + i * 52, 236 + f_ * 58
                P.monigote(tp, x, y - 5 * abs(math.sin(t * 6 + i * 0.4)), 0.7, ((190, 90, 70), (90, 140, 110), (150, 100, 160), (220, 170, 80), (100, 120, 170))[(i + f_) % 5], pelo=((60, 40, 30), (110, 80, 50), (40, 30, 30))[(i + f_) % 3], brazos=(150, 150), boca=0.95, borde=B)
        z = P.giro(240, 128, 1 + 0.08 * abs(math.sin(t * 6)), -3)
        tp.poly([z(-104, -30), z(104, -30), z(104, 30), z(-104, 30)], fill=(255, 226, 100), outline=B, w=5)
        tp.text(*z(0, 0), "¡AMÉN!", "arialblack", 42, (190, 50, 40))


SPEC = P.spec(
    607, "verde", "folk", ['EL CORO DE', 'UNA SOLA', 'PALABRA'], 'David', 'palabra', '¿¡UNA SOLA!?',
    fondos=[(None, 164), ('larguisimo', 94), ('hebreo', 107)],
    poses=[(None, 'señala'), ('palabra', 'susto'), ('David', 'explica'), ('amen', 'festeja'), ('hebreo', 'explica'), ('Vos sos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('David', 'Al final', 'UN SALMO', 'LARGUÍSIMO'), ('Al final', 'Primera', 'TODOS JUNTOS:', '¡AMÉN!'), ('Primera', 'Vos sos', '1 CRÓNICAS 16:36,', 'LO CUENTA')],
    preg=('Vos sos', '¿Cantás todo o', 'decís amén?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'contesto', 'h': 'en hebreo'})
