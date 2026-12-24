"""563 La música de los Simpson nació en un auto."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=563, nombre='La música de los Simpson nació en un auto', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¡La música de los Simpson se compuso adentro de un auto! Danny Elfman salió de la reunión con el creador, y manejando de vuelta la inventó entera. La grabó ese mismo día. Dice que las tres notas cantadas del principio le pagaron veinticinco años de seguro médico. ¿Dónde se te ocurren a vos las ideas?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "n"), 2.2)
    B = (24, 48, 40)
    P.tit(tp, w, ("MANEJANDO A CASA…", "¡YA LA TENGO!", "TRES NOTITAS")[k], AC, m=38)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(160, 220, 246))
        for i in range(4):
            x = 28 + ((i * 130 - t * 14) % 520) - 50
            if 60 < x < 420:
                for dx, r_ in ((-22, 13), (0, 20), (22, 14)):
                    tp.circle(x + dx, 116 + (i % 2) * 24, r_, fill=WHITE)
        for i in range(8):
            x = (i * 92 - t * 120) % 640 - 90
            a, b_ = max(28, x), min(452, x + 74)
            if b_ - a > 6:
                h = 40 + (i * 37) % 46
                tp.rect(a, 262 - h, b_, 268, fill=((250, 190, 110), (240, 150, 150), (170, 200, 240))[i % 3], outline=B, w=3)
        tp.rect(28, 266, 452, 360, fill=(110, 116, 130))
        for i in range(6):
            x = (i * 92 - t * 240) % 552 - 50
            a, b_ = max(32, x), min(448, x + 46)
            if b_ > a:
                tp.line([(a, 336), (b_, 336)], 6, (250, 230, 130))
        b = 1.6 * math.sin(t * 26)
        y = 300 + b
        tp.poly(P.suave([(96, y + 14), (90, y - 14), (110, y - 34), (166, y - 42), (200, y - 86), (300, y - 88), (336, y - 40), (384, y - 30), (394, y - 2), (386, y + 14)]), fill=(236, 84, 70), outline=B, w=5)
        tp.poly([(186, y - 44), (210, y - 76), (248, y - 77), (248, y - 44)], fill=(214, 240, 250), outline=B, w=4)
        tp.poly([(258, y - 44), (258, y - 77), (292, y - 76), (320, y - 44)], fill=(214, 240, 250), outline=B, w=4)
        tp.circle(284, y - 52, 15, fill=(238, 194, 158), outline=B, w=3)
        tp.arc(284, y - 55, 13, 190, 350, 7, (180, 70, 40))
        tp.circle(289, y - 52, 2, fill=B)
        tp.ellipse(290, y - 48, 296, y - 40 + 2 * math.sin(t * 9), fill=(120, 40, 40))
        for x in (148, 334):
            tp.circle(x, y + 16, 24, fill=(40, 42, 54), outline=B, w=3)
            tp.circle(x, y + 16, 12, fill=(230, 232, 238))
            tp.line([(x - 10 * math.cos(t * 12), y + 16 - 10 * math.sin(t * 12)), (x + 10 * math.cos(t * 12), y + 16 + 10 * math.sin(t * 12))], 3, (120, 126, 140))
        P.notas(tp, t, 236, 400, 210, 120, 6, (40, 130, 90), 1.0)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 170))
        tp.rect(28, 316, 452, 360, fill=(180, 126, 84))
        tp.rect(222, 142, 436, 288, fill=(96, 100, 116), outline=B, w=5, r=10)
        for i, x in enumerate((282, 376)):
            tp.circle(x, 196, 40, fill=(226, 228, 232), outline=B, w=4)
            for j in range(3):
                a = t * 4 + j * 2.094
                tp.circle(x + 22 * math.cos(a), 196 + 22 * math.sin(a), 9, fill=(96, 100, 116), outline=B, w=2)
            tp.circle(x, 196, 8, fill=B)
        tp.line([(300, 232), (329, 256), (358, 232)], 4, (120, 70, 40))
        for i in range(3):
            tp.rect(246 + i * 30, 262, 270 + i * 30, 276, fill=((230, 70, 60), (240, 240, 240), (110, 200, 120))[i], outline=B, w=2, r=3)
        tp.text(384, 268, "GRABANDO", "arialblack", 13, (255, 120, 100) if math.sin(t * 6) > 0 else (140, 144, 156))
        tp.rect(210, 288, 446, 306, fill=(140, 90, 56), outline=B, w=4)
        for x in (226, 430):
            tp.line([(x, 306), (x, 356)], 9, B)
        s = math.sin(t * 6)
        P.figura(tp, 118, 352, 1.02, (90, 130, 190), pelo=(190, 84, 46), brazos=(120 + 14 * s, 60), codos=(24, 20), boca=0.9, falda=None, largo=False, pant=(60, 66, 90), borde=B)
        P.notas(tp, t, 150, 216, 100, 210, 3, (206, 70, 50), 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(170, 226, 250))
        for x, y, e in ((108, 132, 1.0), (366, 120, 1.15), (250, 158, 0.8)):
            x += 8 * math.sin(t * 0.7 + x)
            for dx, dy, r_ in ((-34, 6, 18), (-12, -6, 24), (16, -4, 22), (38, 8, 16)):
                tp.circle(x + dx * e, y + dy * e, r_ * e, fill=WHITE)
        n = min(2, int((t - TT["n"]) / 0.32)) if TT else int(t * 1.6) % 3
        for i in range(3):
            x = 118 + i * 122
            on = i <= n
            y = (252, 216, 236)[i] - (7 * abs(math.sin(t * 5 + i)) if on else 0)
            tp.circle(x, y, 45, fill=(255, 210, 70) if on else (200, 226, 236), outline=B, w=5)
            P.nota(tp, x - 8, y + 16, 1.35, B if on else (150, 180, 196))
        tp.rect(70, 310, 410, 350, fill=WHITE, outline=B, w=4, r=12)
        tp.text(240, 330, "SEGURO MÉDICO: 25 AÑOS", "arialblack", 18, (206, 60, 44))


SPEC = P.spec(
    563, "verde", "pop", ['LA MÚSICA DE', 'LOS SIMPSON', 'NACIÓ EN UN AUTO'], 'Danny', 'auto', '¡EN EL AUTO!',
    fondos=[(None, 106), ('grabo', 87), ('tres notas', 99)],
    poses=[(None, 'señala'), ('auto', 'susto'), ('Danny', 'explica'), ('grabo', 'explica'), ('seguro', 'festeja'), ('ocurren', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Danny', 'grabo', 'DANNY ELFMAN,', 'CAMINO A SU CASA'), ('grabo', 'tres notas', 'LA GRABÓ', 'ESE MISMO DÍA'), ('tres notas', 'Donde se', '3 NOTAS = 25 AÑOS', 'DE SEGURO MÉDICO')],
    preg=('Donde se', '¿Dónde se te', 'ocurren las ideas?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'grabo', 'n': 'tres notas'})
