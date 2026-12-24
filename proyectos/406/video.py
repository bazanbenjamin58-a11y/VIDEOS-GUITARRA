"""406 El pedal que vale más que tu guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=406, nombre='El pedal que vale más que tu guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 68),
           texto='¡Este pedalcito vale más que tu guitarra! Se llama Klon Centaur. Bill Finnegan armó unos ocho mil, y tapó el circuito con una resina negra para que nadie lo copiara. Cuando dejó de hacerlos, el precio explotó: ¡más de cinco mil dólares! ¿Vos cuánto pagarías por un pedal?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿ORO? NO, UN PEDAL", AC, m=38)
    B, oro = (34, 24, 10), (226, 176, 62)
    sube, cae = t % 3.6 - 0.54, t % 3.6 - 0.18
    if TT:
        sube, cae = t - 0.2 if t < TT["l"] - 0.1 else t - TT["p"] + 0.1, t - TT["r"] + 0.1
    precio = int(230 + 4800 * smooth(min(1, max(0, sube / 1.4))))
    P.rayos(tp, 160, 224, 128, 146, 16, (120, 94, 40), t, 7)
    tp.rect(72, 92, 248, 358, fill=oro, outline=B, w=5, r=12)
    tp.rect(82, 102, 238, 348, outline=(250, 216, 120), w=3, r=8)
    for i, a in enumerate((-40, 20, 70)):
        x = 112 + i * 48
        q = math.radians(-90 + a + 14 * math.sin(t * 2 + i))
        tp.circle(x, 142, 20, fill=(120, 34, 36), outline=B, w=4)
        tp.line([(x, 142), (x + 16 * math.cos(q), 142 + 16 * math.sin(q))], 4, WHITE)
        tp.text(x, 178, ("GAIN", "TONO", "VOL")[i], "arialblack", 14, B)
    tp.line([(160 + 27 * math.cos(math.radians(a)), 232 - 30 * math.sin(math.radians(a))) for a in range(-52, 233, 12)], 15, (150, 104, 30))
    for a in (-30, 10, 50, 130, 170, 210):
        tp.circle(160 + 27 * math.cos(math.radians(a)), 232 - 30 * math.sin(math.radians(a)), 2.6, fill=(250, 216, 120))
    tp.circle(160, 312, 24, fill=(206, 212, 222), outline=B, w=4)
    tp.circle(160, 312, 14, fill=(236, 240, 246))
    tp.circle(212, 282, 8, fill=(255, 70, 50) if t % 0.8 < 0.5 else (120, 30, 24), outline=B, w=3)
    tp.rect(284, 92, 446, 214, fill=(40, 120, 74), outline=(20, 60, 40), w=4, r=8)
    for i in range(5):
        y = 108 + i * 22
        tp.line([(294, y), (330 + 20 * (i % 3), y), (346 + 20 * (i % 3), y + 12), (436, y + 12)], 3, (150, 214, 130))
    for x, y in ((312, 124), (372, 150), (414, 118), (330, 186), (420, 190)):
        tp.rect(x - 12, y - 7, x + 12, y + 7, fill=(214, 170, 110), outline=B, w=2, r=3)
    k = smooth(min(1, max(0, cae / 1.3)))
    Y = 92 + 122 * k
    if k > 0.02:
        tp.poly([(284, 92), (446, 92)] + [(446 - i * 13.5, Y - 7 + 10 * math.sin(i * 1.6 + 1)) if Y > 112 else (446 - i * 13.5, Y) for i in range(13)], fill=(18, 16, 20))
        tp.rect(300, 98, 320, 104, fill=(70, 66, 76), r=3)
    q = P.giro(366, 292, 1, -5 + 4 * math.sin(t * 4))
    tp.line([(300, 252), q(-66, 0)], 3, (200, 180, 140))
    tp.poly([q(-84, 0), q(-62, -42), q(80, -42), q(80, 42), q(-62, 42)], fill=(255, 246, 222), outline=B, w=5)
    tp.circle(*q(-64, 0), 7, fill=(32, 27, 20))
    tp.text(376, 274, "US$", "arialblack", 24, (150, 60, 30))
    tp.text(376, 306, "{:,}".format(precio).replace(",", "."), "arialblack", 38, (30, 120, 50) if precio < 5000 else (206, 40, 40))


SPEC = P.spec(
    406, "oro", "blues", ['ESTE PEDAL VALE', 'MÁS QUE TODA', 'TU GUITARRA'], 'llama', 'guitarra', '¡CARÍSIMO!',
    fondos=[(None, 87), ('resina', 111), ('precio', 83)],
    poses=[(None, 'señala'), ('guitarra', 'susto'), ('llama', 'explica'), ('resina', 'explica'), ('precio', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'resina', 'KLON CENTAUR: SE', 'HICIERON 8.000'), ('resina', 'precio', 'CIRCUITO TAPADO', 'CON RESINA NEGRA'), ('precio', 'Vos', 'HOY CUESTA MÁS DE', '5.000 DÓLARES')],
    preg=('Vos', '¿Cuánto', 'pagarías vos?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'l': 'llama', 'r': 'resina', 'p': 'precio'})
