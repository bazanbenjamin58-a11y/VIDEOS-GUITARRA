"""301 El riff que sigue las piñas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=301, nombre='El riff que sigue las piñas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 62),
           texto='¡Este riff copia los golpes de una pelea! Stallone quería un tema de Queen para Rocky tres, pero no consiguió el permiso. Entonces llamó a Survivor. Ellos miraron la película, y pusieron cada acorde justo con una piña. ¡Eye of the Tiger fue número uno! ¿Lo usás para entrenar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡PUM! ¡PUM! ¡PUM!", AC)
    c = t % 1.9
    g = max([0] + [1 - abs(c - q) / 0.13 for q in (0.12, 0.72, 0.98, 1.24)])
    k = smooth(max(0, min(1, g)))
    sx = 7 * k * math.sin(t * 70)
    tp.rect(306 + sx + 10 * k, 132, 446 + sx + 10 * k, 344, fill=(62, 56, 60), outline=TINTA, w=6, r=12)
    tp.rect(318 + sx + 10 * k, 144, 434 + sx + 10 * k, 332, fill=(206, 188, 150), r=6)
    for dy in (192, 284):
        tp.circle(376 + sx + 10 * k, dy, 40 + 5 * k, fill=(54, 50, 54), outline=TINTA, w=5)
        tp.circle(376 + sx + 10 * k, dy, 16 + 5 * k, fill=(150, 144, 150))
    x = 128 + 92 * k
    y = 238
    tp.line([(46, y + 34), (x - 74, y + 14)], 40, (190, 140, 104))
    tp.rect(x - 86, y - 36, x - 36, y + 48, fill=WHITE, outline=TINTA, w=5, r=8)
    tp.line([(x - 60, y - 32), (x - 60, y + 44)], 5, COLOR)
    tp.ellipse(x - 58, y - 66, x + 66, y + 56, fill=(214, 40, 48), outline=TINTA, w=6)
    tp.ellipse(x - 30, y - 74, x + 40, y - 20, fill=(236, 74, 76), outline=TINTA, w=5)
    tp.line([(x + 30, y - 30), (x + 48, y - 6), (x + 50, y + 16)], 6, (250, 150, 150))
    if k > 0.35:
        e = []
        for i in range(18):
            r = (58 if i % 2 == 0 else 30) * (0.7 + 0.4 * k)
            q = i * math.pi / 9
            e.append((290 + r * math.cos(q), 128 + r * math.sin(q)))
        tp.poly(e, fill=(255, 220, 70), outline=TINTA, w=5)
        tp.text(290, 128, "¡PUM!", "arialblack", 20, (190, 30, 40))


SPEC = P.spec(
    301, "naranja", "epica", ['ESTE RIFF COPIA', 'LOS GOLPES DE', 'UNA PELEA'], 'Stallone', 'golpes', '¡PIÑAS!',
    fondos=[(None, 140), ('Entonces', 104), ('Eye', 117)],
    poses=[(None, 'señala'), ('golpes', 'susto'), ('Stallone', 'explica'), ('Entonces', 'explica'), ('Eye', 'festeja'), ('Lo usas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Stallone', 'Entonces', 'QUERÍA UN TEMA', 'DE QUEEN'), ('Entonces', 'Eye', 'UN ACORDE', 'POR CADA PIÑA'), ('Eye', 'Lo usas', 'EYE OF THE TIGER:', 'NÚMERO UNO')],
    preg=('Lo usas', '¿Lo usás', 'para entrenar?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
