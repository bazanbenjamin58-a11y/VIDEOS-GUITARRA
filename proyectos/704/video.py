"""704 La canción que dura mil años."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=704, nombre='La canción que dura mil años', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 84),
           texto='¡Hay una canción que dura mil años! Se llama Longplayer y arrancó con el año dos mil. La inventó Jem Finer, de los Pogues: son grabaciones de cuencos tibetanos que una computadora va mezclando, y ninguna combinación se repite. Suena ahora, en un faro de Londres. Y termina el último segundo del año dos mil novecientos noventa y nueve. ¿Te quedás hasta el final?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "f"), 2.3)
    B = (24, 40, 76)
    P.tit(tp, w, ("RECIÉN EMPIEZA", "NUNCA SE REPITE", "¿FALTA MUCHO?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(190, 214, 250))
        tp.rect(120, 90, 360, 356, fill=(40, 50, 90), outline=B, w=7, r=24)
        tp.rect(136, 106, 344, 248, fill=(110, 90, 190), r=12)
        tp.ellipse(170, 214, 310, 238, fill=(80, 62, 150))
        tp.poly(P.suave([(176, 158), (188, 206), (216, 226), (264, 226), (292, 206), (304, 158)]), fill=(240, 190, 90), outline=B, w=5)
        tp.ellipse(174, 142, 306, 172, fill=(190, 130, 60), outline=B, w=5)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            for a in (0, 180):
                tp.arc(240, 178, 74 + 20 * u, a - 24, a + 24, 5, (230, 220, 255))
        tp.text(240, 268, "LONGPLAYER", "arialblack", 21, WHITE)
        tp.rect(144, 290, 336, 300, fill=(90, 104, 150), r=5)
        tp.rect(144, 290, 150, 300, fill=(90, 220, 255), r=3)
        tp.circle(150, 295, 9, fill=WHITE, outline=B, w=3)
        tp.text(142, 320, "AÑO 27", "arialblack", 16, WHITE, anchor="lm")
        tp.text(338, 320, "1000", "arialblack", 16, WHITE, anchor="rm")
        for d in (-1, 1):
            tp.rect(240 + d * 6 - 4, 312, 240 + d * 6 + 4, 336, fill=WHITE)
        P.notas(tp, t, 58, 100, 310, 140, 2, (40, 100, 210), 0.8)
        P.notas(tp, t + 1.3, 384, 428, 310, 140, 2, (40, 100, 210), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(50, 40, 90))
        C = ((240, 190, 90), (230, 150, 80), (250, 214, 130))
        n = 0
        for r, m, e in ((112, 11, 0.55), (58, 6, 0.7)):
            for i in range(m):
                q = i * 6.283 / m + t * (0.18 if r > 80 else -0.26)
                x, y = 240 + 1.62 * r * math.cos(q), 224 + r * math.sin(q)
                on = (int(t * 2.4) * 5 + int(t * 2.4 / 3) * 3 + n * 7) % 17 in (0, 4, 9)
                h = 30 * e
                if on:
                    tp.circle(x, y, 44 * e, fill=(110, 90, 190))
                tp.poly([(x - 32 * e, y - 8 * e), (x - 24 * e, y + 16 * e), (x - 10 * e, y + 25 * e), (x + 10 * e, y + 25 * e), (x + 24 * e, y + 16 * e), (x + 32 * e, y - 8 * e)], fill=(255, 240, 170) if on else C[n % 3], outline=B, w=4)
                tp.ellipse(x - 33 * e, y - 18 * e, x + 33 * e, y + 3 * e, fill=(170, 110, 60), outline=B, w=3)
                n += 1
        tp.rect(206, 198, 274, 250, fill=(30, 36, 60), outline=(150, 200, 255), w=5, r=8)
        tp.text(240, 224, ("♪♫", "♫♪♪", "♩♪")[int(t * 2) % 3], "arialblack", 24, (120, 230, 160))
    else:
        tp.rect(28, 82, 452, 360, fill=(40, 60, 120))
        for i in range(20):
            tp.circle(34 + (i * 157.3 + (i * i * 31.7) % 97) % 410, 88 + (i * 61.9) % 150, 2.6, fill=WHITE)
        tp.rect(28, 316, 452, 360, fill=(30, 90, 150))
        tp.poly([(40, 330), (86, 306), (250, 306), (292, 330)], fill=(120, 104, 110), outline=B, w=5)
        q = 0.5 * math.sin(t * 0.9)
        for d in (0, 1):
            a = q + d * 3.1416
            tp.poly([(min(452, max(28, u)), v_) for u, v_ in ((120, 142), (120 + 300 * math.cos(a - 0.14), 142 + 60 * math.sin(a - 0.14)), (120 + 300 * math.cos(a + 0.14), 142 + 60 * math.sin(a + 0.14)))], fill=(120, 140, 190))
        tp.poly([(88, 312), (98, 170), (142, 170), (152, 312)], fill=WHITE, outline=B, w=6)
        for i in range(2):
            y = 206 + i * 52
            tp.poly([(98 - (y - 170) * 0.07, y), (142 + (y - 170) * 0.07, y), (142 + (y - 144) * 0.07, y + 26), (98 - (y - 144) * 0.07, y + 26)], fill=(220, 70, 70), outline=B, w=3)
        tp.rect(102, 124, 138, 170, fill=(255, 236, 140), outline=B, w=5)
        tp.poly([(94, 126), (120, 94), (146, 126)], fill=(220, 70, 70), outline=B, w=5)
        P.notas(tp, t, 160, 214, 178, 130, 2, (255, 236, 140), 0.6)
        P.figura(tp, 224, 318, 0.72, (110, 170, 120), pelo=(240, 240, 244), brazos=(18, 26), codos=(16, 60), boca=-0.2, falda=None, largo=False, pant=(90, 80, 110), borde=B)
        y = 318 - 150 * 0.72
        tp.poly(P.suave([(224 - 21, y), (224 - 24, y + 52), (224 + 4 * s, y + 104), (224 + 24, y + 52), (224 + 21, y), (224, y + 9)]), fill=(240, 240, 244), outline=B, w=4)
        tp.rect(306, 176, 438, 302, fill=WHITE, outline=B, w=6, r=8)
        tp.rect(306, 176, 438, 208, fill=(220, 70, 70), outline=B, w=6, r=8)
        tp.text(372, 194, "DICIEMBRE", "arialblack", 16, WHITE)
        tp.text(372, 254, "2999", "arialblack", 42, B)


SPEC = P.spec(
    704, "azul", "lofi", ['ESTA CANCIÓN', 'DURA', '¡MIL AÑOS!'], 'Se llama', 'mil anos', '¿¡MIL AÑOS!?',
    fondos=[(None, 105), ('La invento', 126), ('Y termina', 113)],
    poses=[(None, 'señala'), ('mil anos', 'susto'), ('Se llama', 'explica'), ('La invento', 'explica'), ('ninguna', 'susto'), ('Suena ahora', 'festeja'), ('Y termina', 'explica'), ('Te quedas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llama', 'La invento', 'LONGPLAYER,', 'DESDE EL AÑO 2000'), ('La invento', 'Suena ahora', 'CUENCOS QUE NUNCA', 'SE REPITEN IGUAL'), ('Suena ahora', 'Te quedas', 'EN UN FARO,', 'HASTA EL 2999')],
    preg=('Te quedas', '¿Te quedás hasta', 'el final?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'La inventó', 'f': 'Suena ahora'})
