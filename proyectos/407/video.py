"""407 La catedral escondida en tu ampli."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=407, nombre='La catedral escondida en tu ampli', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 66),
           texto='¡Dentro de tu amplificador puede haber una catedral! Cuando un ampli tiene reverb, muchas veces adentro hay… resortes. El sonido entra por una punta, rebota ida y vuelta, y sale con eco. La idea nació para que un órgano casero sonara como en una iglesia. ¿El tuyo tiene resortes?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "RESORTES = ECO", AC)
    B = (20, 30, 28)
    tp.rect(30, 82, 450, 360, fill=(48, 40, 38), outline=B, w=5, r=14)
    tp.rect(44, 96, 436, 212, fill=(240, 214, 156), r=4)
    for i in range(5):
        x = 84 + i * 78
        tp.poly([(x - 30, 212), (x - 30, 152)] + [(x - 30 + 60 * k / 12, 152 - 46 * math.sin(math.pi * k / 12) ** 0.8) for k in range(1, 12)] + [(x + 30, 152), (x + 30, 212)], fill=(196, 150, 96))
        c = ((92, 160, 220), (226, 96, 80), (250, 200, 80), (110, 190, 110), (170, 120, 210))[i]
        g = 0.5 + 0.5 * math.sin(t * 3 - i)
        tp.poly([(x - 18, 200), (x - 18, 156)] + [(x - 18 + 36 * k / 10, 156 - 32 * math.sin(math.pi * k / 10) ** 0.8) for k in range(1, 10)] + [(x + 18, 156), (x + 18, 200)], fill=P.lerp3(c, WHITE, 0.4 * g), outline=(120, 84, 52), w=3)
        tp.line([(x, 124), (x, 200)], 3, (120, 84, 52))
        tp.line([(x - 18, 168), (x + 18, 168)], 3, (120, 84, 52))
    tp.rect(44, 224, 436, 348, fill=(26, 32, 36), r=8)
    u = (t * 0.55) % 1
    for j in range(3):
        y = 250 + j * 36
        pts = []
        for i in range(181):
            x = 92 + 296 * i / 180
            p = 0
            for r, k in ((0, 1.0), (1, 0.55)):
                q = u * 2 - r
                c = 92 + 296 * (q if r == 0 else 1 - q)
                if 0 <= q <= 1:
                    p += k * math.exp(-((x - c) / 26) ** 2)
            pts.append((x + 7 * p * math.sin(i * 1.0), y + (9 + 6 * p) * math.sin(i * 1.05)))
        tp.line(pts, 4, P.lerp3((186, 198, 206), (170, 240, 60), 0.35 + 0.5 * math.sin(t * 6 + j) ** 2 if u < 0.9 else 0))
    for x in (60, 390):
        tp.rect(x, 236, x + 30, 338, fill=(214, 164, 70), outline=B, w=4, r=5)
    k = max(0, 1 - u * 5)
    if k > 0:
        P.nota(tp, 76, 288, 0.9 + 0.3 * k, WHITE)
    for j in range(3):
        q = u * 2 - 0.9 - j * 0.28
        if 0 < q < 0.5:
            P.nota(tp, 404, 300 - 90 * q - 10 * j, 0.9 - 0.2 * j, P.lerp3(WHITE, (214, 164, 70), 0.25 * j))


SPEC = P.spec(
    407, "verde", "lofi", ['EN TU AMPLI HAY', 'ESCONDIDA UNA', 'CATEDRAL'], 'Cuando', 'catedral', '¡CATEDRAL!',
    fondos=[(None, 81), ('sonido', 87), ('idea', 108)],
    poses=[(None, 'señala'), ('catedral', 'susto'), ('Cuando', 'explica'), ('sonido', 'explica'), ('idea', 'festeja'), ('tuyo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cuando', 'sonido', 'ADENTRO HAY…', '¡RESORTES!'), ('sonido', 'idea', 'EL SONIDO REBOTA', 'IDA Y VUELTA'), ('idea', 'tuyo', 'NACIÓ PARA IMITAR', 'UNA IGLESIA')],
    preg=('tuyo', '¿El tuyo', 'tiene resortes?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
