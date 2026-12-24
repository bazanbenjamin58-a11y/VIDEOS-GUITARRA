"""520 El anciano que rechazó el palacio."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=520, nombre='El anciano que rechazó el palacio', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 68),
           texto='¡Le ofrecieron vivir en el palacio, y dijo que no por sus oídos! Barzilai tenía ochenta años, y había ayudado a David en plena guerra. El rey lo invitó a Jerusalén, y él contestó: ¿acaso puedo oír todavía a los cantores? Y prefirió volver a su casa. ¿Qué canción no querés dejar de oír nunca?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.5)
    B = (52, 28, 22)
    P.tit(tp, w, "¡VUELVO A CASA!" if c > 0.5 else "¿LOS PUEDO OÍR?", (150, 40, 30), m=40)
    tp.rect(40, 82, 440, 360, fill=(252, 222, 170) if c <= 0.5 else (250, 196, 140))

    def viejo(x, y, s, mano, d=1):
        q = 2 * math.sin(t * 2.2)
        tp.line([(x - d * 44 * s, y), (x - d * 37 * s, y - 96 * s + q)], 8 * s, B)
        tp.line([(x - d * 43 * s, y - 2), (x - d * 37 * s, y - 95 * s + q)], 4 * s, (170, 110, 60))
        tp.poly(P.suave([(x - 32 * s, y - 2), (x - 27 * s, y - 80 * s), (x - 10 * s, y - 104 * s), (x + 12 * s, y - 104 * s), (x + 28 * s, y - 80 * s), (x + 33 * s, y - 2)]), fill=(86, 112, 156), outline=B, w=5)
        tp.poly([(x - 27 * s, y - 56 * s), (x + 29 * s, y - 56 * s), (x + 30 * s, y - 46 * s), (x - 28 * s, y - 46 * s)], fill=(224, 176, 80), outline=B, w=3)
        tp.line([(x - d * 22 * s, y - 84 * s), (x - d * 36 * s, y - 68 * s), (x - d * 37 * s, y - 88 * s + q)], 17 * s, B)
        tp.line([(x - d * 22 * s, y - 84 * s), (x - d * 36 * s, y - 68 * s), (x - d * 37 * s, y - 87 * s + q)], 10 * s, (86, 112, 156))
        tp.circle(x - d * 37 * s, y - 92 * s + q, 7 * s, fill=(222, 170, 130), outline=B, w=3)
        tp.circle(x, y - 128 * s + q, 25 * s, fill=(222, 170, 130), outline=B, w=4)
        tp.poly(P.suave([(x - 25 * s, y - 126 * s + q), (x - 21 * s, y - 100 * s + q), (x + d * 3 * s, y - 72 * s + q), (x + 21 * s, y - 100 * s + q), (x + 25 * s, y - 126 * s + q), (x + 9 * s, y - 115 * s + q), (x - 9 * s, y - 115 * s + q)]), fill=(240, 240, 240), outline=B, w=3)
        tp.poly(P.suave([(x - 28 * s, y - 134 * s + q), (x - 22 * s, y - 158 * s + q), (x + 22 * s, y - 158 * s + q), (x + 28 * s, y - 134 * s + q), (x, y - 142 * s + q)]), fill=(224, 176, 80), outline=B, w=4)
        for e in (-1, 1):
            tp.circle(x + e * 8 * s + d * 2, y - 127 * s + q, 2.8 * s, fill=B)
        if mano:
            tp.line([(x + d * 23 * s, y - 84 * s), (x + d * 48 * s, y - 100 * s), (x + d * 33 * s, y - 124 * s + q)], 17 * s, B)
            tp.line([(x + d * 23 * s, y - 84 * s), (x + d * 48 * s, y - 100 * s), (x + d * 34 * s, y - 123 * s + q)], 10 * s, (86, 112, 156))
            tp.arc(x + d * 27 * s, y - 126 * s + q, 13 * s, -80 if d > 0 else 100, 80 if d > 0 else 260, 7 * s, B)
            tp.arc(x + d * 27 * s, y - 126 * s + q, 13 * s, -80 if d > 0 else 100, 80 if d > 0 else 260, 4 * s, (222, 170, 130))
    if c <= 0.5:
        tp.rect(240, 336, 440, 360, fill=(204, 156, 116), outline=B, w=4)
        tp.rect(256, 312, 440, 338, fill=(224, 182, 140), outline=B, w=4)
        tp.rect(262, 150, 440, 314, fill=(176, 104, 76))
        tp.poly([(244, 144), (346, 94), (440, 134), (440, 154), (244, 154)], fill=(214, 120, 80), outline=B, w=4)
        for i, (x, ro) in enumerate(((300, (240, 236, 226)), (350, (196, 70, 60)), (398, (90, 140, 110)))):
            P.monigote(tp, x, 312, 0.86, ro, pelo=((60, 40, 30), (90, 56, 34), (34, 28, 30))[i], brazos=(30 + 10 * math.sin(t * 4 + i), 30 - 10 * math.sin(t * 4 + i)), boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)))
        for i in range(4):
            x = 266 + i * 54
            tp.rect(x, 154, x + 17, 313, fill=(248, 236, 212), outline=B, w=3)
        for i in range(5):
            u = (t * 0.32 + i / 5) % 1
            P.nota(tp, 268 - 112 * u, 176 + 14 * math.sin(u * 7 + i) + (i % 3) * 14 - 10, 1.0 - 0.78 * u, P.lerp3((190, 50, 40), (246, 206, 156), u))
        viejo(104, 354, 1.32, True)
    else:
        tp.circle(360, 160, 38, fill=(255, 226, 130))
        tp.poly([(40, 262)] + [(40 + i * 10, 236 - 24 * math.sin(i * 0.17 + 0.4)) for i in range(41)] + [(440, 262)], fill=(196, 150, 104))
        tp.rect(40, 258, 440, 360, fill=(150, 168, 92))
        tp.poly([(120, 360), (232, 360), (322, 286), (302, 286)], fill=(232, 200, 150))
        tp.rect(278, 206, 386, 292, fill=(250, 232, 200), outline=B, w=5)
        tp.rect(268, 196, 396, 210, fill=(214, 160, 110), outline=B, w=4)
        tp.rect(300, 236, 328, 292, fill=(255, 210, 110), outline=B, w=4)
        tp.rect(346, 228, 370, 252, fill=(255, 210, 110), outline=B, w=3)
        tp.line([(418, 312), (412, 240)], 13, (120, 84, 54))
        for x, y, r in ((400, 226, 22), (424, 216, 13), (412, 200, 20)):
            tp.circle(x, y, r, fill=(116, 146, 92))
        u = min(1, (t - TT["x"]) / 5.0) if TT else (t % 1.8) / 5
        viejo(118 + 74 * u, 352 - 16 * u + 3 * abs(math.sin(t * 5)), 1.1 - 0.2 * u, False, -1)
        for i in range(2):
            z = (t * 0.4 + i * 0.5) % 1
            P.nota(tp, 314 + 14 * math.sin(z * 6 + i), 190 - 80 * z, 0.7, (190, 60, 40))


SPEC = P.spec(
    520, "lacre", "folk", ['RECHAZÓ EL', 'PALACIO POR', 'SUS OÍDOS'], 'Barzilai', 'palacio', '¡DIJO QUE NO!',
    fondos=[(None, 164), ('guerra', 94), ('prefirio', 159)],
    poses=[(None, 'señala'), ('palacio', 'susto'), ('Barzilai', 'explica'), ('Jerusalen', 'explica'), ('cantores', 'festeja'), ('cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Barzilai', 'El rey', 'BARZILAI, 80 AÑOS,', 'AMIGO DE DAVID'), ('El rey', 'prefirio', '¿OIRÉ TODAVÍA', 'A LOS CANTORES?'), ('prefirio', 'cancion', '2 SAMUEL 19:', 'VOLVIÓ A SU CASA')],
    preg=('cancion', '¿Qué canción no', 'querés perder?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'prefirio'})
