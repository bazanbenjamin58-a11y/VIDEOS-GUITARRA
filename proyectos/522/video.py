"""522 Los músicos que vivían en el templo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=522, nombre='Los músicos que vivían en el templo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡Estos músicos vivían en el templo, y su único trabajo era cantar! Eran levitas, jefes de familia, y tenían sus habitaciones ahí adentro. Los libraban de cualquier otra tarea, porque de día y de noche les tocaba la música. Lo cuenta Primero de Crónicas nueve. ¿Vos agarrarías el turno de la madrugada?')


def dibujo(tp, w, h, t, ki):
    B = (26, 34, 58)
    an = t * 1.05 + 1.2
    luz = max(0, min(1, 0.5 + 1.6 * math.sin(an)))
    P.tit(tp, w, "DE DÍA…" if luz > 0.5 else "…Y DE NOCHE", AC, m=44)
    tp.rect(28, 82, 452, 362, fill=P.lerp3((30, 36, 84), (150, 212, 246), luz))
    if luz < 0.6:
        for i in range(24):
            tp.circle(36 + (i * 71) % 408, 90 + (i * 37) % 130, 1.6 + (i + int(t * 3)) % 3 * 0.5, fill=P.lerp3((250, 250, 220), (150, 212, 246), luz))
    for q, col in ((0, (255, 214, 80)), (math.pi, (236, 236, 226))):
        x, y = 240 - 176 * math.cos(an + q), 296 - 178 * math.sin(an + q)
        if y < 270:
            if q == 0:
                tp.circle(x, max(108, y), 22, fill=col)
            else:
                tp.circle(x, max(106, y), 20, fill=col)
                tp.circle(x + 8, max(100, y - 6), 15, fill=P.lerp3((30, 36, 84), (150, 212, 246), luz))
    tp.rect(28, 330, 452, 362, fill=P.lerp3((90, 84, 110), (222, 198, 160), luz))
    # el templo con las habitaciones
    pie = P.lerp3((150, 140, 160), (250, 238, 212), luz)
    tp.rect(66, 200, 414, 340, fill=pie, outline=B, w=5)
    tp.rect(56, 188, 424, 204, fill=P.lerp3((130, 120, 140), (232, 212, 174), luz), outline=B, w=4)
    tp.rect(176, 132, 304, 340, fill=pie, outline=B, w=5)
    tp.rect(166, 120, 314, 138, fill=P.lerp3((130, 120, 140), (232, 212, 174), luz), outline=B, w=4)
    for i in range(8):
        tp.rect(170 + i * 18, 108, 180 + i * 18, 121, fill=(240, 190, 80), outline=B, w=2)
    tp.rect(206, 214, 274, 340, fill=(150, 92, 50), outline=B, w=4)
    tp.line([(240, 216), (240, 338)], 3, B)
    for d in (-1, 1):
        tp.circle(240 + d * 9, 282, 4, fill=(250, 210, 90))
    tp.rect(190, 146, 290, 200, fill=(255, 220, 120), outline=B, w=4)
    P_ = ((104, 262), (150, 262), (330, 262), (376, 262), (214, 178), (266, 178))
    for i, (x, y) in enumerate(P_):
        if y > 200:
            tp.poly([(x - 18, y + 38), (x - 18, y - 16)] + [(x - 18 * math.cos(math.pi * q / 8), y - 16 - 18 * math.sin(math.pi * q / 8)) for q in range(9)] + [(x + 18, y + 38)], fill=(255, 220, 120), outline=B, w=4)
        g = abs(math.sin(t * 4.4 + i * 0.9))
        yy = y + 6 - 2 * g
        tp.poly([(x - 14, y + 36 if y > 200 else 198), (x - 11, yy + 12), (x + 11, yy + 12), (x + 14, y + 36 if y > 200 else 198)], fill=((240, 240, 246), (90, 140, 210), (200, 90, 80))[i % 3])
        tp.circle(x, yy, 11, fill=((214, 160, 118), (236, 190, 150), (170, 114, 78))[(i + 1) % 3], outline=B, w=3)
        tp.poly(P.suave([(x - 12, yy - 1), (x - 9, yy - 12), (x + 9, yy - 12), (x + 12, yy - 1), (x, yy - 5)]), fill=((70, 100, 180), (230, 230, 236), (120, 70, 50))[i % 3])
        tp.ellipse(x - 3.4, yy + 4 - 3 * g, x + 3.4, yy + 5 + 3 * g, fill=(120, 24, 40))
        u = (t * 0.6 + i * 0.37) % 1
        if u < 0.92:
            P.nota(tp, x + (10 if x > 240 else -10) + 7 * math.sin(u * 7), y - 30 - 58 * u, 0.62, P.lerp3((255, 226, 130), AC, luz))


SPEC = P.spec(
    522, "azul", "lofi", ['VIVÍAN EN EL', 'TEMPLO SOLO', 'PARA CANTAR'], 'levitas', 'unico', '¡SOLO CANTAR!',
    fondos=[(None, 153), ('dia', 162), ('Primero', 124)],
    poses=[(None, 'señala'), ('unico', 'susto'), ('levitas', 'explica'), ('libraban', 'explica'), ('noche', 'festeja'), ('agarrarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('levitas', 'libraban', 'LEVITAS, JEFES', 'DE FAMILIA'), ('libraban', 'Lo cuenta', 'LIBRES DE TODA', 'OTRA TAREA'), ('Lo cuenta', 'agarrarias', '1 CRÓNICAS 9:33,', 'DE DÍA Y DE NOCHE')],
    preg=('agarrarias', '¿Turno de la', 'madrugada?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
