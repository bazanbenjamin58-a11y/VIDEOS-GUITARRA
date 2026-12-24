"""581 La cajita musical tiene un peine adentro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=581, nombre='La cajita musical tiene un peine adentro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 72),
           texto='¡La cajita musical tiene un peine adentro! Hace más de doscientos años, un relojero de Ginebra, Antoine Favre, quería meter música en un reloj, pero las campanitas ocupaban mucho lugar. Entonces las cambió por un peine de acero: cada diente es una nota, y un cilindro con púas los hace sonar. ¿En tu casa había una?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "p"), 2.6) and 1
    B = (60, 36, 24)
    P.tit(tp, w, "CADA DIENTE, UNA NOTA" if k else "¿CÓMO SUENA?", AC, m=36)
    if not k:
        tp.rect(40, 82, 440, 360, fill=(236, 200, 190))
        tp.rect(40, 324, 440, 360, fill=(170, 110, 80))
        s = math.sin(t * 1.6)
        tp.poly([(124, 238), (356, 238), (374, 108), (106, 108)], fill=(150, 60, 70), outline=B, w=6)
        tp.poly([(140, 228), (340, 228), (354, 120), (126, 120)], fill=(200, 226, 236), outline=B, w=4)
        a = t * 2.4
        x, y = 240, 236
        c = math.cos(a)
        tp.ellipse(x - 26, y - 8, x + 26, y + 8, fill=(250, 226, 160), outline=B, w=3)
        tp.line([(x, y), (x + 2, y - 46)], 8, B)
        tp.line([(x, y), (x + 2, y - 46)], 4, (244, 204, 170))
        tp.line([(x + 2, y - 44), (x + 20 * c, y - 26), (x + 4 * c, y - 14)], 6, (244, 204, 170))
        tp.poly(P.suave([(x - 40, y - 46), (x - 12, y - 62), (x + 12, y - 62), (x + 40, y - 46), (x, y - 38)]), fill=(250, 160, 180), outline=B, w=3)
        tp.poly([(x - 11, y - 58), (x + 11, y - 58), (x + 9, y - 82), (x - 9, y - 82)], fill=(250, 160, 180), outline=B, w=3)
        for d in (-1, 1):
            tp.line(P.suave([(x + d * 9, y - 80), (x + d * 24 * abs(c) + d * 4, y - 100), (x + d * 3, y - 118)]), 6, (244, 204, 170))
        tp.circle(x, y - 94, 11, fill=(244, 204, 170), outline=B, w=3)
        tp.arc(x, y - 96, 9, 180, 360, 6, (90, 50, 36))
        tp.circle(x, y - 108, 5, fill=(90, 50, 36), outline=B, w=2)
        tp.rect(104, 238, 376, 338, fill=(190, 80, 84), outline=B, w=6, r=8)
        tp.rect(122, 256, 358, 320, fill=(150, 60, 70), outline=(250, 206, 110), w=4, r=5)
        P.corazon(tp, 240, 288, 15, (250, 206, 110))
        z = t * 4
        tp.line([(376, 288), (394, 288), (394 + 14 * math.cos(z), 288 + 14 * math.sin(z))], 7, B)
        tp.circle(394 + 14 * math.cos(z), 288 + 14 * math.sin(z), 7, fill=(250, 206, 110), outline=B, w=2)
        P.notas(tp, t, 60, 110, 120, 240, 3, (170, 60, 60), 0.9)
        P.notas(tp, t + 1.4, 376, 426, 120, 230, 3, (170, 60, 60), 0.9)
    else:
        tp.rect(40, 82, 440, 360, fill=(90, 60, 56))
        tp.rect(58, 268, 422, 346, fill=(214, 160, 80), outline=B, w=5, r=6)
        for x in (72, 408):
            tp.rect(x - 10, 276, x + 10, 338, fill=(170, 120, 60), outline=B, w=3, r=3)
        cor = (t * 0.55) % 1
        for r in range(9):
            q = ((r + cor * 1.0) % 9) / 9
            an = math.pi * q
            y = 307 - 36 * math.cos(an)
            for i in range(9):
                if (i * 5 + r * 7) % 4 == 0:
                    e = math.sin(an)
                    tp.circle(99 + i * 35, y, 3 + 3 * e, fill=(250, 236, 200), outline=B, w=1.5)
        for i in range(9):
            x = 99 + i * 35
            arr = max(0, 1 - ((t * 1.7 + i * 0.37) % 1.4) / 0.4)
            am = 5 * arr * math.sin(t * 60)
            tp.poly([(x - 13, 128), (x + 13, 128), (x + 8 + am, 262 - 9 * arr), (x - 8 + am, 262 - 9 * arr)], fill=(255, 226, 120) if arr > 0.1 else (210, 218, 228), outline=B, w=3)
            tp.text(x, 146, ("DO", "RE", "MI", "FA", "SOL", "LA", "SI", "DO", "RE")[i], "arialblack", 11.5, B)
        tp.rect(70, 98, 410, 130, fill=(180, 190, 204), outline=B, w=5, r=4)
        tp.text(240, 114, "PEINE DE ACERO", "arialblack", 18, B)
        P.notas(tp, t, 90, 400, 176, 236, 3, (255, 236, 170), 0.8)


SPEC = P.spec(
    581, "lacre", "vals", ['ESTA CAJITA', 'ESCONDE UN', 'PEINE'], 'doscientos', 'peine', '¡UN PEINE!',
    fondos=[(None, 114), ('Ginebra', 101), ('cada diente', 107)],
    poses=[(None, 'señala'), ('peine', 'susto'), ('doscientos', 'explica'), ('campanitas', 'explica'), ('cilindro', 'festeja'), ('En tu casa', 'señala')],
    dibujo=dibujo,
    tarjetas=[('doscientos', 'Entonces', 'ANTOINE FAVRE,', 'RELOJERO, 1796'), ('Entonces', 'cilindro', 'UN DIENTE,', 'UNA NOTA'), ('cilindro', 'En tu casa', 'LAS PÚAS LEVANTAN', 'LOS DIENTES')],
    preg=('En tu casa', '¿En tu casa', 'había una?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'cada diente'})
