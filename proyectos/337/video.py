"""337 El poema que no era para la banda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=337, nombre='El poema que no era para la banda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 70),
           texto='¡La balada más famosa de los Red Hot Chili Peppers no era para la banda! Anthony Kiedis la tenía como un poema, en su cuaderno. El productor Rick Rubin la encontró, y le dijo: mostrásela a los demás. Se las cantó, y salieron corriendo a buscar sus instrumentos. ¿Qué hay en tu cuaderno?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "UNDER THE BRIDGE", AC, m=36)
    tp.ellipse(292, 84, 352, 144, fill=(255, 214, 120))
    for i, (x, a) in enumerate(((60, 74), (100, 104), (142, 66), (180, 92), (222, 58), (262, 84), (304, 62), (344, 98), (390, 70))):
        tp.rect(x, 262 - a, x + 34, 262, fill=(196, 170, 176))
        for k in range(int(a // 24)):
            if (i * 3 + k * 5 + int(t * 1.5)) % 4:
                tp.rect(x + 7, 262 - a + 10 + k * 22, x + 14, 262 - a + 20 + k * 22, fill=(255, 238, 180))
                tp.rect(x + 20, 262 - a + 10 + k * 22, x + 27, 262 - a + 20 + k * 22, fill=(255, 238, 180))
    tp.rect(46, 226, 452, 246, fill=(120, 70, 74), outline=TINTA, w=4)
    arco = [(82, 356)] + [(250 - 148 * math.cos(q), 356 - 104 * math.sin(q)) for q in [i * math.pi / 16 for i in range(17)]] + [(418, 356)]
    tp.poly([(46, 244), (452, 244), (452, 356)] + arco[::-1] + [(46, 356)], fill=(160, 100, 98), outline=TINTA, w=4)
    f = P.giro(250, 312, 1, 4 * math.sin(t * 2))
    tp.poly([f(-62, -34), f(0, -28), f(62, -34), f(62, 34), f(0, 40), f(-62, 34)], fill=(255, 250, 236), outline=TINTA, w=4)
    tp.line([f(0, -28), f(0, 40)], 4, TINTA)
    n = (t * 5) % 12
    for i in range(8):
        k = max(0, min(1, n - i))
        x0 = -53 if i < 4 else 9
        y0 = -20 + (i % 4) * 14
        if k > 0:
            tp.line([f(x0, y0), f(x0 + (42 - (i * 11) % 14) * k, y0 + 2)], 4, (90, 100, 170))
    P.corazon(tp, 250, 262 + 3 * math.sin(t * 5), 10, AC)
    P.notas(tp, t, 120, 380, 218, 118, 3, TINTA, 0.7)


SPEC = P.spec(
    337, "rojo", "rock", ['ESTA BALADA NO', 'ERA PARA LOS', 'RED HOT'], 'Anthony', 'banda', '¡NO ERA!',
    fondos=[(None, 89), ('El productor', 87), ('Se las canto', 96)],
    poses=[(None, 'señala'), ('banda', 'susto'), ('Anthony', 'explica'), ('El productor', 'explica'), ('Se las canto', 'festeja'), ('Que hay', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Anthony', 'El productor', 'UN POEMA EN', 'SU CUADERNO'), ('El productor', 'Se las canto', 'RICK RUBIN:', 'MOSTRÁSELA'), ('Se las canto', 'Que hay', 'ASÍ NACIÓ', 'UNDER THE BRIDGE')],
    preg=('Que hay', '¿Qué hay en', 'tu cuaderno?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
