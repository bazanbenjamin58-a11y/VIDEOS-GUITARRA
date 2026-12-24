"""411 La banda que se llama como su profe."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=411, nombre='La banda que se llama como su profe', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Lynyrd Skynyrd es el nombre de su profe de gimnasia! Se llamaba Leonard Skinner, y mandaba a los chicos a la dirección por tener el pelo largo. Para burlarse, la banda usó su nombre, mal escrito. Años después, el profe terminó amigo de ellos. ¿Qué profe te marcó?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡A LA DIRECCIÓN!", AC, m=40)
    B = (24, 34, 40)
    u = P.paso(t, TT, "x", dur=0.6)
    tp.rect(44, 82, 446, 186, fill=(40, 84, 66), outline=(150, 100, 60), w=8, r=6)
    a, b = "LEONARD SKINNER", "LYNYRD SKYNYRD"
    s = a if u < 0.5 else b
    e = 1 - 0.9 * math.sin(math.pi * min(1, max(0, u)))
    n = len(s)
    for i, c in enumerate(s):
        x = 245 + (i - (n - 1) / 2) * 25
        yel = c == "Y" and u >= 0.5
        tp.text(x, 128 + (5 * math.sin(t * 9 + i) if yel else 0), c, "arialblack", max(3, 30 * e), (255, 214, 80) if yel else (240, 244, 236))
    tp.text(245, 166, "EL PROFE" if u < 0.5 else "LA BANDA", "arialblack", 17, (170, 214, 180))
    tp.rect(60, 188, 116, 194, fill=(240, 240, 236))
    g = 14 * math.sin(t * 8)
    P.monigote(tp, 122, 356, 1.12, (214, 60, 50), pelo=(120, 90, 60), brazos=(14, 100 + g), boca=0.7 + 0.3 * math.sin(t * 11))
    y = 356 - 116 * 1.12
    tp.poly([(98, y - 8), (100, y - 26), (144, y - 26), (146, y - 8)], fill=(40, 70, 150), outline=B, w=3)
    tp.poly([(142, y - 14), (172, y - 8), (170, y - 3), (142, y - 6)], fill=(40, 70, 150), outline=B, w=3)
    tp.circle(122, y + 48, 8, fill=(220, 226, 234), outline=B, w=3)
    tp.line([(112, y + 24), (122, y + 42), (132, y + 24)], 3, B)
    for j, x in enumerate((282, 392)):
        c = ((60, 110, 180), (110, 80, 150))[j]
        h = 5 * math.sin(t * 3 + j * 2)
        py = 356 - 116 * 1.02
        pel = ((206, 150, 70), (84, 52, 36))[j]
        tp.poly(P.suave([(x - 24, py - 14), (x, py - 28), (x + 24, py - 14), (x + 32 + h, py + 30), (x + 24 + h, py + 62), (x, py + 54), (x - 24 + h, py + 62), (x - 32 + h, py + 30)]), fill=pel, outline=B, w=4)
        P.monigote(tp, x, 356, 1.02, c, pelo=pel, brazos=(16, 24))
    if t % 1.4 < 0.9:
        for j in range(3):
            tp.line([(182, 232 + j * 14), (204 + 8 * (j == 1), 226 + j * 20)], 5, (214, 60, 50))


SPEC = P.spec(
    411, "turquesa", "rock", ['LE PUSIERON A LA', 'BANDA EL NOMBRE', 'DE SU PROFE'], 'llamaba', 'gimnasia', '¡EL PROFE!',
    fondos=[(None, 107), ('Para', 96), ('despues', 110)],
    poses=[(None, 'señala'), ('gimnasia', 'susto'), ('llamaba', 'explica'), ('Para', 'festeja'), ('despues', 'explica'), ('Que profe', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llamaba', 'Para', 'LOS RETABA POR', 'EL PELO LARGO'), ('Para', 'despues', 'USARON SU NOMBRE', 'MAL ESCRITO'), ('despues', 'Que profe', 'EL PROFE TERMINÓ', 'AMIGO DE ELLOS')],
    preg=('Que profe', '¿Qué profe', 'te marcó?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'uso su nombre'})
