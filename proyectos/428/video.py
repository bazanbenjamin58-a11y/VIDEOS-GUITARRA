"""428 El instrumento que salió de un barril."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=428, nombre='El instrumento que salió de un barril', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 64),
           texto='¡Con un barril de petróleo vacío inventaron un instrumento! En Trinidad prohibieron los tambores, y los músicos empezaron a golpear lo que había: latas, tapas y barriles. Descubrieron que cada abolladura daba una nota distinta. ¡Así nació el steelpan, el instrumento nacional del país! ¿Con qué harías música vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "UN BARRIL QUE CANTA", AC, m=37)
    B = (44, 34, 40)
    tp.rect(28, 80, 452, 362, fill=(255, 226, 150))
    tp.rect(28, 300, 452, 362, fill=(250, 200, 120))
    tp.poly([(28, 300)] + [(28 + i * 21.2, 262 + 4 * math.sin(i * 0.8 + t * 2)) for i in range(21)] + [(452, 300)], fill=(70, 190, 200))
    for x, s in ((414, 1), (62, -1)):
        tp.line([(x, 300), (x - 6 * s, 220), (x - 16 * s, 150)], 11, (150, 100, 60))
        for a in (200, 235, 275, 315, 345):
            q = math.radians(a + 5 * math.sin(t * 2 + a))
            x0, y0 = x - 16 * s, 150
            p = [(x0 + r * math.cos(q) , y0 + r * math.sin(q) + (r / 46) ** 2 * 16) for r in (0, 16, 32, 48)]
            p = [(min(450, max(30, a_)), max(84, b_)) for a_, b_ in p]
            tp.line(p, 9, (60, 160, 90))
    cx, cy, rx, ry = 240, 220, 142, 86
    tp.poly([(cx - rx, cy), (cx + rx, cy), (cx + rx, cy + 62), (cx - rx, cy + 62)], fill=(60, 110, 180), outline=B, w=5)
    tp.ellipse(cx - rx, cy + 62 - 22, cx + rx, cy + 62 + 22, fill=(60, 110, 180), outline=B, w=5)
    tp.poly([(cx - rx + 3, cy), (cx + rx - 3, cy), (cx + rx - 3, cy + 60), (cx - rx + 3, cy + 60)], fill=(60, 110, 180))
    tp.text(cx, cy + 84 - 14, "", "arialblack", 12, WHITE)
    tp.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, fill=(226, 232, 240), outline=B, w=6)
    tp.ellipse(cx - rx + 14, cy - ry + 10, cx + rx - 14, cy + ry - 8, fill=(196, 206, 220))
    zonas = [(math.radians(-90 + i * 60 + 30), 0.68) for i in range(6)] + [(math.radians(45 + i * 90), 0.26) for i in range(4)]
    beat = t * 4
    act = (0, 3, 6, 2, 5, 8, 1, 4, 7, 9)[int(beat) % 10]
    f = beat % 1
    for i, (a, r) in enumerate(zonas):
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
        s = 34 if i < 6 else 17
        on = i == act
        c = ((255, 120, 70), (255, 200, 60), (120, 200, 100), (80, 170, 230), (180, 120, 220), (240, 110, 160))[i % 6]
        e = max(0, 1 - f * 1.4) if on else 0
        tp.ellipse(x - s - 4 * e, y - s * 0.62 - 3 * e, x + s + 4 * e, y + s * 0.62 + 3 * e, fill=P.lerp3((216, 224, 236), c, 0.35 + 0.65 * e), outline=(130, 144, 166), w=3)
        if on:
            hx, hy = x, y - 40 * min(1, f * 2.2)
            d = 1 if x > cx else -1
            tp.line([(hx, hy), (hx + d * 62, hy - 50)], 9, B)
            tp.line([(hx, hy), (hx + d * 62, hy - 50)], 5, (206, 156, 96))
            tp.circle(hx, hy, 12, fill=(236, 80, 60), outline=B, w=3)
            if f < 0.85:
                P.nota(tp, x - d * 26, y - 30 - 44 * f, 0.85 * (1 - f * 0.5), (222, 70, 40))
    tp.rect(186, 314, 294, 340, fill=WHITE, outline=B, w=3, r=5)
    tp.text(240, 327, "PETRÓLEO", "arialblack", 16, B)
    tp.line([(180, 340), (300, 314)], 6, (222, 50, 40))


SPEC = P.spec(
    428, "naranja", "reggae", ['HICIERON MÚSICA', 'CON UN BARRIL', 'DE PETRÓLEO'], 'Trinidad', 'petroleo', '¡UN BARRIL!',
    fondos=[(None, 92), ('golpear', 100), ('Descubrieron', 98)],
    poses=[(None, 'señala'), ('petroleo', 'susto'), ('Trinidad', 'explica'), ('golpear', 'explica'), ('Descubrieron', 'festeja'), ('Con que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Trinidad', 'golpear', 'PROHIBIERON', 'LOS TAMBORES'), ('golpear', 'Descubrieron', 'GOLPEABAN LATAS', 'Y BARRILES'), ('Descubrieron', 'Con que', 'CADA ABOLLADURA,', 'UNA NOTA')],
    preg=('Con que', '¿Con qué harías', 'música vos?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
