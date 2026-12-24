"""665 El cantito del Mundial era un rock."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=665, nombre='El cantito del Mundial era un rock', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 76),
           texto='¡El cantito más famoso del Mundial era un rock de los sesenta! Se llama Bad Moon Rising, y es de Creedence. Y la letra original no es de fiesta: ¡anuncia terremotos y huracanes! En dos mil catorce, la hinchada argentina le cambió la letra y lo cantó por todo Brasil. ¿Y la banda? ¡El bajista lo celebró! ¿Te lo acordás entero?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("h", "m"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("LUNA MALA, 1969", "¡QUÉ FIESTA!", "¡DALE, DALE!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(36, 40, 84))
        for i in range(14):
            tp.circle(44 + (i * 73) % 396, 94 + (i * 41) % 120, 2, fill=WHITE)
        y = 178 - 10 * math.sin(t * 1.2)
        tp.circle(330, y, 74, fill=(255, 226, 130), outline=B, w=6)
        for a, b, r in ((364, 148, 10), (298, 226, 12), (372, 206, 7)):
            tp.circle(a, y + b - 178, r, fill=(236, 200, 100))
        for d in (-1, 1):
            tp.line([(330 + d * 38, y - 28), (330 + d * 12, y - 12)], 8, B)
            tp.circle(330 + d * 24, y, 7, fill=B)
        tp.poly([(300, y + 26), (330, y + 18), (360, y + 26), (350, y + 40), (310, y + 40)], fill=(150, 40, 50), outline=B, w=4)
        tp.poly([(28, 300), (120, 270), (230, 292), (340, 266), (452, 290), (452, 360), (28, 360)], fill=(24, 60, 60))
        P.disco(tp, 130, 214, 74, (230, 120, 50), t, 0.5)
        tp.text(130, 322, "CREEDENCE", "arialblack", 27, WHITE)
    elif k == 1:
        q = 4 * math.sin(t * 30)
        tp.rect(28, 82, 452, 360, fill=(90, 100, 124))
        for i in range(3):
            tp.ellipse(40 + i * 130, 84 + (i % 2) * 8, 200 + i * 110, 136, fill=(60, 66, 90))
        for i in range(8):
            r = 58 - i * 6.4
            x = 118 + 8 * math.sin(t * 5 + i * 0.7)
            tp.ellipse(x - r, 134 + i * 21, x + r, 154 + i * 21, fill=((190, 200, 220), (160, 172, 196))[i % 2], outline=B, w=3)
        tp.poly([(28, 318), (200, 318), (224, 340), (250, 312), (276, 338), (300, 318), (452, 318), (452, 360), (28, 360)], fill=(120, 90, 60))
        tp.line([(200, 318), (224, 340), (250, 312), (276, 338), (300, 318)], 5, B)
        z = P.giro(352 + q, 316, 1, 5 * math.sin(t * 17))
        tp.poly([z(-46, 0), z(46, 0), z(46, -66), z(-46, -66)], fill=(250, 214, 150), outline=B, w=5)
        tp.poly([z(-60, -62), z(60, -62), z(0, -112)], fill=(200, 70, 60), outline=B, w=5)
        tp.poly([z(-12, 0), z(12, 0), z(12, -36), z(-12, -36)], fill=(120, 70, 50), outline=B, w=4)
        for d in (-29, 29):
            tp.poly([z(d - 9, -30), z(d + 9, -30), z(d + 9, -50), z(d - 9, -50)], fill=(170, 220, 240), outline=B, w=3)
        if int(t * 5) % 3:
            tp.poly([(252, 128), (228, 184), (246, 184), (232, 234), (274, 168), (254, 168), (272, 128)], fill=(255, 226, 90), outline=B, w=4)
        tp.text(352, 172 - 0 * s, "¡AAAH!", "arialblack", 25, WHITE)
    else:
        tp.rect(28, 82, 452, 360, fill=(80, 170, 100))
        for f in range(3):
            y0 = 196 + f * 62
            tp.rect(28, y0 - 16, 452, 360 if f == 2 else y0 + 60, fill=((60, 80, 130), (70, 92, 146), (80, 104, 160))[f])
            for i in range(8):
                x = 56 + i * 53 + (f % 2) * 18
                if x > 436:
                    continue
                y = y0 - 10 * abs(math.sin(t * 5 + i * 0.9 + f))
                c = (((130, 196, 240), WHITE)[(i + f) % 2])
                for d in (-1, 1):
                    tp.line([(x + d * 12, y + 14), (x + d * 19, y - 20)], 9, B)
                    tp.line([(x + d * 12, y + 14), (x + d * 19, y - 20)], 5, ((244, 206, 170), (190, 134, 96), (120, 78, 56))[(i * 2 + f) % 3])
                tp.rect(x - 15, y + 8, x + 15, min(358, y + 52), fill=c, outline=B, w=3, r=7 if f < 2 else 3)
                if c == WHITE:
                    tp.rect(x - 4, y + 12, x + 4, min(356, y + 50), fill=(130, 196, 240))
                tp.circle(x, y - 4, 13, fill=((244, 206, 170), (190, 134, 96), (120, 78, 56))[(i * 2 + f) % 3], outline=B, w=3)
                tp.ellipse(x - 5, y - 1, x + 5, y + 7, fill=(120, 30, 40))
        a = 7 * math.sin(t * 3)
        tp.line([(52, 170), (52, 90)], 6, B)
        tp.poly([(55, 92), (120, 92 + a), (186, 92 - a), (186, 150 - a), (120, 150 + a), (55, 150)], fill=WHITE, outline=B, w=4)
        for y0 in (92, 131):
            tp.poly([(55, y0), (120, y0 + a), (186, y0 - a), (186, y0 + 19 - a), (120, y0 + 19 + a), (55, y0 + 19)], fill=(130, 196, 240))
        tp.circle(120, 121 + a, 8, fill=(255, 206, 70), outline=(200, 140, 30), w=2)
        P.notas(tp, t, 230, 430, 126, 170, 5, WHITE, 0.8)


SPEC = P.spec(
    665, "azul", "rock", ['EL CANTITO DEL', 'MUNDIAL ERA', 'UN ROCK'], 'Se llama', 'famoso', '¿¡UN ROCK!?',
    fondos=[(None, 103), ('Y la letra', 96), ('En dos mil', 92)],
    poses=[(None, 'señala'), ('famoso', 'susto'), ('Se llama', 'explica'), ('terremotos', 'susto'), ('En dos mil', 'festeja'), ('Y la banda', 'explica'), ('lo celebro', 'festeja'), ('Te lo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'Y la letra', 'CREEDENCE,', 'AÑO 1969'), ('Y la letra', 'En dos mil', '¡AVISABA UNA', 'CATÁSTROFE!'), ('En dos mil', 'Te lo', 'BRASIL 2014:', 'LETRA NUEVA')],
    preg=('Te lo', '¿Te lo acordás', 'entero?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'h': 'Y la letra original', 'm': 'En dos mil'})
