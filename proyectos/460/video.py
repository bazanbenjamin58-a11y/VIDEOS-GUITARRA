"""460 La partitura que pide cañones."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=460, nombre='La partitura que pide cañones', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡Esta música tiene cañones en la partitura! Chaikovski escribió la Obertura 1812 para festejar que Rusia frenó a Napoleón. En el final anotó dieciséis cañonazos, y muchas orquestas los hacen de verdad, al aire libre. ¡Y a él no le gustaba su propia obra! ¿Qué instrumento loco sumarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡PUM! EN LA MENOR", AC, m=37)
    B = (58, 32, 18)
    tp.rect(40, 84, 440, 356, fill=(190, 214, 230))
    tp.poly([(40, 290), (110, 250), (190, 282), (280, 244), (360, 280), (440, 254), (440, 300), (40, 300)], fill=(150, 176, 130))
    tp.rect(40, 292, 440, 356, fill=(196, 170, 110))
    c = (t % 1.7) / 1.7
    r = 16 * max(0, 1 - c / 0.25) if c < 0.25 else 0
    z = P.giro(302 + r, 262, 1, -14)
    tp.poly(P.suave([z(56, -26), z(74, -8), z(74, 12), z(54, 28)], 3), fill=(70, 72, 84), outline=B, w=4)
    tp.circle(*z(78, 2), 9, fill=(70, 72, 84), outline=B, w=4)
    tp.poly([z(-92, -17), z(56, -27), z(56, 27), z(-92, 19)], fill=(90, 94, 110), outline=B, w=5)
    tp.poly([z(-100, -23), z(-84, -23), z(-84, 25), z(-100, 25)], fill=(70, 72, 84), outline=B, w=4)
    tp.line([z(-20, -23), z(-20, 24)], 7, (70, 72, 84))
    tp.line([z(-70, -10), z(40, -16)], 5, (150, 156, 176))
    tp.poly([(306 + r, 270), (410 + r * 0.6, 336), (384 + r * 0.6, 340), (292 + r, 292)], fill=(140, 86, 46), outline=B, w=4)
    tp.circle(316 + r, 306, 38, fill=(170, 110, 60), outline=B, w=5)
    tp.circle(316 + r, 306, 27, fill=(206, 180, 120), outline=B, w=3)
    for i in range(8):
        q = i * math.pi / 4 + r * 0.03
        tp.line([(316 + r, 306), (316 + r + 28 * math.cos(q), 306 + 28 * math.sin(q))], 5, (140, 86, 46))
    tp.circle(316 + r, 306, 8, fill=B)
    m = z(-108, 1)
    if c < 0.7:
        u = c / 0.7
        for i, (a, e) in enumerate(((0, 1), (22, 0.8), (-24, 0.8), (8, 0.62), (-10, 0.55))):
            q = math.radians(194 + a)
            d = (24 + 78 * u) * (1 if i < 3 else 1.5)
            R = (15 + 22 * u) * e * (1 - 0.55 * max(0, u - 0.6) / 0.4)
            x, y = m[0] + d * math.cos(q), m[1] + d * math.sin(q) - 26 * u
            if x - R > 44 and y - R > 88:
                tp.circle(x, y, R, fill=P.lerp3((255, 252, 246), (214, 226, 234), u), outline=(176, 180, 186), w=3)
        if u < 0.3:
            P.rayos(tp, m[0] - 10, m[1] - 2, 12, 40, 9, (255, 170, 40), 0, 8)
            tp.circle(m[0] - 8, m[1] - 2, 15, fill=(255, 220, 90))
        x, y = m[0] - 36 - 60 * u, m[1] - 40 - 74 * u
        if x > 60 and y - 30 > 84:
            P.nota(tp, x, y, 1.0 - 0.4 * u, AC)
    an = 40 + 60 * math.sin(t * 2 * math.pi / 1.7)
    P.monigote(tp, 84, 352, 1.06, (36, 34, 46), pelo=(206, 206, 212), brazos=(40 + an * 0.4, 70 + an * 0.7), pant=(36, 34, 46))
    y = 352 - 116 * 1.06
    tp.poly(P.suave([(66, y + 6), (102, y + 6), (98, y + 24), (84, y + 30), (70, y + 24)]), fill=(206, 206, 212), outline=B, w=2)
    q = math.radians(70 + an * 0.7)
    tp.rect(166, 300, 238, 350, fill=(255, 250, 236), outline=B, w=4, r=4)
    n = int(t / 1.7) % 16 + 1
    tp.text(202, 315, "CAÑÓN", "arialblack", 14, B)
    tp.text(202, 334, "%d / 16" % n, "arialblack", 17, AC)


SPEC = P.spec(
    460, "lacre", "epica", ['ESTA MÚSICA', 'SE TOCA CON', 'CAÑONES'], 'Chaikovski', 'canones', '¡CAÑONES!',
    fondos=[(None, 132), ('Napoleon', 112), ('libre', 116)],
    poses=[(None, 'señala'), ('canones', 'susto'), ('Chaikovski', 'explica'), ('Napoleon', 'explica'), ('canonazos', 'festeja'), ('Que instrumento', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Chaikovski', 'final', 'OBERTURA 1812,', 'DE CHAIKOVSKI'), ('final', 'gustaba', '16 CAÑONAZOS', 'ESCRITOS'), ('gustaba', 'Que instrumento', '¡NO LE GUSTABA', 'SU PROPIA OBRA!')],
    preg=('Que instrumento', '¿Qué instrumento', 'sumarías?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
