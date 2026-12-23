"""266 Por qué se te pone la piel de gallina."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=266, nombre='Por qué se te pone la piel de gallina', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 58),
           texto='¿Se te pone la piel de gallina con una canción? ¡Es tu cerebro premiándote! En la universidad McGill midieron que libera dopamina, la misma sustancia que con una comida rica. ¡Y empieza antes de la mejor parte, porque la está esperando! ¿Con qué tema te pasa siempre?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DOPAMINA", COLOR)
    u = (t * 0.33) % 1
    def cur(q):
        return 0.12 + 0.34 * smooth(min(1, max(0, (q - 0.18) / 0.3))) + 0.54 * math.exp(-((q - 0.66) / 0.1) ** 2)
    e = cur(u)
    x, y = 130, 196
    c = P.lerp3((226, 150, 180), (255, 214, 110), min(1, e * 1.2))
    if e > 0.6:
        P.rayos(tp, x, y, 100, 116 + 10 * e, 16, (255, 224, 120), t, 6)
    for a, b, r in ((-46, -22, 36), (-14, -44, 38), (28, -40, 38), (56, -10, 34), (40, 22, 32), (-30, 16, 40), (6, 10, 44), (-60, 8, 26)):
        tp.circle(x + a, y + b, r + 4, fill=WHITE)
    tp.poly([(x + 14, y + 36), (x + 48, y + 34), (x + 38, y + 84), (x + 20, y + 84)], fill=c, outline=WHITE, w=4)
    for a, b, r in ((-46, -22, 36), (-14, -44, 38), (28, -40, 38), (56, -10, 34), (40, 22, 32), (-30, 16, 40), (6, 10, 44), (-60, 8, 26)):
        tp.circle(x + a, y + b, r, fill=c)
    d = tuple(int(v * 0.72) for v in c)
    for p in ([(-70, -14), (-48, -26), (-34, -12), (-16, -24)], [(-10, -70), (0, -50), (22, -56), (32, -36)], [(-40, 26), (-20, 14), (0, 26), (22, 12)], [(40, -12), (58, -22), (72, -8)], [(0, -16), (18, -8), (34, -18)]):
        tp.line([(x + a, y + b) for a, b in p], 5, d)
    tp.line([(250, 292), (450, 292)], 4, WHITE)
    tp.line([(250, 292), (250, 104)], 4, WHITE)
    xs = 250 + 0.66 * 196
    tp.rect(xs - 24, 106, xs + 24, 290, fill=(74, 48, 108))
    pts = [(250 + 196 * q / 40, 290 - 170 * cur(q / 40)) for q in range(41)]
    tp.line(pts, 4, (120, 96, 160))
    tp.line(pts[:max(2, int(u * 40) + 1)], 8, (255, 224, 120))
    tp.circle(250 + 196 * u, 290 - 170 * e, 12, fill=(255, 224, 120), outline=WHITE, w=3)
    tp.text(xs - 26, 320, "LA MEJOR PARTE", "arialblack", 18, WHITE)


SPEC = P.spec(
    266, "violeta", "lofi", ['¿PIEL DE GALLINA', 'CON UN TEMA? ES', 'TU CEREBRO'], 'McGill', 'cerebro', '¡ES TU CEREBRO!',
    fondos=[(None, 99), ('McGill', 111), ('antes', 127)],
    poses=[(None, 'señala'), ('cerebro', 'susto'), ('McGill', 'explica'), ('comida', 'festeja'), ('antes', 'explica'), ('Con que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('McGill', 'comida', 'TU CEREBRO', 'LIBERA DOPAMINA'), ('comida', 'antes', 'IGUAL QUE CON', 'UNA COMIDA RICA'), ('antes', 'Con que', 'EMPIEZA ANTES DE', 'LA MEJOR PARTE')],
    preg=('Con que', '¿Con qué tema', 'te pasa?'),
    lado='izq', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
