"""622 Volare nació de un cuadro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=622, nombre='Volare nació de un cuadro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡Volare nació de un cuadro con un hombre de cara azul! El letrista Franco Migliacci miró una pintura de Marc Chagall y se imaginó pintado de azul, volando. Se lo contó a su amigo Domenico Modugno, y armaron la canción. Ganó Sanremo, y en mil novecientos cincuenta y nueve, el primer Grammy de la historia a la grabación del año. ¿La cantás conmigo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("v", "g"), 2.3)
    B = (26, 40, 90)
    P.tit(tp, w, ("UN CUADRO RARÍSIMO", "NEL BLU, DIPINTO…", "¡VOLARE, OH, OH!")[k], AC, m=46)
    s = math.sin(t * 2)
    AZ = (70, 130, 230)

    def volador(x, y, e, a):
        z = P.giro(x, y, e, a)
        for d in (-1, 1):
            tp.line([z(-26, d * 10), z(-66, d * 14 + 4 * s), z(-100, d * 18 - 4 * s)], 20 * e, B)
            tp.line([z(-26, d * 10), z(-66, d * 14 + 4 * s), z(-98, d * 18 - 4 * s)], 12 * e, (40, 70, 160))
        for d in (-1, 1):
            tp.line([z(24, d * 20), z(48, d * 52), z(84, d * 62 + 6 * s * d)], 18 * e, B)
            tp.line([z(24, d * 20), z(48, d * 52), z(82, d * 62 + 6 * s * d)], 11 * e, (240, 200, 80))
            tp.circle(*z(86, d * 62 + 6 * s * d), 8 * e, fill=AZ, outline=B, w=3)
        tp.poly(P.suave([z(-34, -20), z(20, -28), z(38, 0), z(20, 28), z(-34, 20)]), fill=(240, 200, 80), outline=B, w=5)
        tp.circle(*z(62, 0), 27 * e, fill=AZ, outline=B, w=5)
        tp.poly(P.suave([z(52, -26), z(84, -22), z(92, 0), z(84, 22), z(52, 26), z(74, 0)]), fill=(40, 34, 60), outline=B, w=3) if False else None
        c = z(62, 0)
        for d in (-1, 1):
            tp.circle(c[0] + d * 9 * e, c[1] - 4 * e, 3.4 * e, fill=B)
        tp.arc(c[0], c[1] + 4 * e, 10 * e, 20, 160, 3.4, B)
        tp.poly(P.suave([(c[0] - 27 * e, c[1] - 6 * e), (c[0] - 20 * e, c[1] - 28 * e), (c[0] + 4 * e, c[1] - 33 * e), (c[0] + 25 * e, c[1] - 20 * e), (c[0] + 27 * e, c[1] - 6 * e), (c[0] + 4 * e, c[1] - 18 * e)]), fill=(40, 34, 60), outline=B, w=3)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(238, 226, 206))
        tp.rect(56, 96, 424, 316, fill=(206, 160, 80), outline=B, w=6, r=4)
        tp.rect(76, 116, 404, 296, fill=(150, 190, 240), outline=B, w=4)
        for i, (x, h) in enumerate(((92, 50), (138, 70), (186, 44), (296, 62), (346, 48))):
            tp.rect(x, 294 - h, x + 44, 294, fill=((230, 120, 110), (240, 210, 130), (150, 190, 130))[i % 3], outline=B, w=3)
            tp.poly([(x - 4, 294 - h), (x + 22, 294 - h - 24), (x + 48, 294 - h)], fill=(120, 70, 100), outline=B, w=3)
        tp.circle(362, 148, 17, fill=(255, 240, 180), outline=B, w=3)
        volador(214, 176 + 5 * s, 0.86, -10 + 3 * s)
        tp.rect(166, 326, 314, 354, fill=(255, 250, 236), outline=B, w=3, r=4)
        tp.text(240, 340, "M. CHAGALL", "arialblack", 18, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(90, 170, 250) if k == 1 else (60, 110, 220))
        for i in range(5):
            u = (i / 5 + t * 0.07) % 1
            x, y = 418 - 356 * u, 118 + (i * 71) % 200
            for dx, r in ((-18, 13), (0, 19), (19, 13)):
                tp.circle(max(46, min(434, x + dx)), y, r, fill=(236, 246, 255))
        if k == 1:
            volador(214, 214 + 12 * s, 1.3, -14 + 5 * s)
            P.notas(tp, t, 60, 420, 306, 346, 6, WHITE, 0.8)
        else:
            volador(168, 192 + 10 * s, 1.06, -14 + 5 * s)
            x, y = 366, 226
            tp.rect(x - 46, y + 90, x + 46, y + 116, fill=(110, 70, 50), outline=B, w=4, r=4)
            tp.rect(x - 28, y + 66, x + 28, y + 90, fill=(214, 160, 60), outline=B, w=4)
            tp.poly([(x - 11, y + 66), (x + 11, y + 66), (x + 20, y + 26), (x - 20, y + 26)], fill=(240, 190, 80), outline=B, w=4)
            tp.poly([(x - 17, y + 28), (x + 17, y + 28), (x + 44, y - 54), (x - 44, y - 54)], fill=(255, 214, 100), outline=B, w=5)
            tp.ellipse(x - 44, y - 70, x + 44, y - 38, fill=(150, 104, 40), outline=B, w=5)
            tp.text(x, y - 98, "Nº 1", "arialblack", 34, WHITE)
            P.rayos(tp, 0, 0, 0, 0, 0, WHITE, t) if False else None
            tp.text(168, 332, "4 DE MAYO DE 1959", "arialblack", 21, (255, 226, 120))


SPEC = P.spec(
    622, "azul", "pop", ['VOLARE NACIÓ', 'DE UN HOMBRE', 'PINTADO DE AZUL'], 'El letrista', 'cara azul', '¿¡AZUL!?',
    fondos=[(None, 130), ('Se lo conto', 91), ('primer Grammy', 84)],
    poses=[(None, 'señala'), ('cara azul', 'susto'), ('El letrista', 'explica'), ('volando', 'festeja'), ('armaron', 'explica'), ('primer Grammy', 'festeja'), ('La cantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El letrista', 'Gano Sanremo', 'NEL BLU,', 'DIPINTO DI BLU'), ('Gano Sanremo', 'primer Grammy', '1958: GANÓ', 'SANREMO'), ('primer Grammy', 'La cantas', 'PRIMER GRAMMY', 'DE LA HISTORIA')],
    preg=('La cantas', '¿La cantás', 'conmigo?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'v': 'volando', 'g': 'primer Grammy'})
