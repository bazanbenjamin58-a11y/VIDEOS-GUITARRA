"""634 La mujer escondida detrás del guitarrista."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=634, nombre='La mujer escondida detrás del guitarrista', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 72),
           texto='¡Detrás de este guitarrista hay una mujer escondida! Es El viejo guitarrista, de Picasso, que lo pintó con veintidós años. Le sacaron radiografías, y abajo aparecieron una mujer joven y hasta un animal: dos cuadros que tapó. ¿Y viste el detalle? Todo está pintado de azul… ¡menos la guitarra! Es lo único que tiene color. ¿Qué te hace sentir?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "d"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("EL VIEJO GUITARRISTA", "¡HAY ALGUIEN ATRÁS!", "SOLO ELLA TIENE COLOR")[k], AC, m=42)
    s = math.sin(t * 2.0)

    def viejo(x, y, e, fondo, piel, ropa, lin, gui):
        z = lambda a, b: (x + a * e, y + b * e)
        tp.poly([z(-78, -118), z(78, -118), z(78, 118), z(-78, 118)], fill=fondo)
        tp.poly(P.suave([z(-56, 100), z(-60, 30), z(-52, -36), z(-20, -74), z(24, -66), z(50, -30), z(54, 30), z(40, 70), z(66, 104)]), fill=ropa, outline=lin, w=4 * e)
        tp.poly([z(-60, 112), z(-50, 74), z(10, 60), z(64, 92), z(66, 112)], fill=ropa, outline=lin, w=3 * e)
        q = P.giro(*z(4, 22), 0.44 * e, 0)
        g = P.giro(*z(2, 26), e, 52)
        for px_, py_, r in ((0, 14, 34), (0, -20, 26)):
            tp.circle(*g(px_, py_), r * e + 3 * e, fill=lin)
        tp.poly([g(-7, -110), g(7, -110), g(7, -30), g(-7, -30)], fill=gui[1], outline=lin, w=2.5 * e)
        for px_, py_, r in ((0, 14, 34), (0, -20, 26)):
            tp.circle(*g(px_, py_), r * e, fill=gui[0])
        tp.circle(*g(0, -10), 11 * e, fill=lin)
        for i in range(4):
            tp.line([g(-4 + i * 2.7, -106), g(-6 + i * 4, 28)], 1.4 * e, (240, 230, 210))
        tp.line([z(-46, -30), z(-62, 24), z(-16, 40 + 3 * s)], 15 * e, lin)
        tp.line([z(-46, -30), z(-62, 24), z(-16, 40 + 3 * s)], 10 * e, piel)
        tp.line([z(46, -26), z(68, -8), z(62, -36)], 14 * e, lin)
        tp.line([z(46, -26), z(68, -8), z(62, -36)], 9 * e, piel)
        c = P.giro(*z(-22, -72), e, -58)
        tp.ellipse(c(0, 0)[0] - 27 * e, c(0, 0)[1] - 22 * e, c(0, 0)[0] + 27 * e, c(0, 0)[1] + 22 * e, fill=piel, outline=lin, w=4 * e)
        tp.poly(P.suave([z(-10, -92), z(4, -80), z(6, -60), z(-6, -54), z(-4, -74), z(-16, -84)]), fill=(214, 224, 236), outline=lin, w=2.5 * e)
        tp.line([z(-40, -72), z(-32, -69)], 3 * e, lin)
        tp.poly(P.suave([z(-46, -62), z(-34, -50), z(-20, -52), z(-30, -34), z(-44, -44)]), fill=(214, 224, 236), outline=lin, w=2.5 * e)
    tp.rect(28, 82, 452, 360, fill=(232, 236, 244))
    if k == 0:
        tp.rect(140, 90, 340, 354, fill=(200, 160, 90), outline=B, w=6)
        viejo(240, 222, 1.02, (70, 120, 180), (150, 190, 220), (50, 86, 140), B, ((196, 130, 70), (150, 92, 50)))
        tp.text(396, 178, "PICASSO", "arialblack", 17, B)
        tp.text(396, 204, "1903-1904", "arialblack", 14, B)
        for i, x in enumerate((66, 104)):
            P.notas(tp, t + i, x - 20, x + 10, 160, 280, 2, (60, 110, 180), 0.8)
    elif k == 1:
        tp.rect(140, 90, 340, 354, fill=(40, 44, 60), outline=B, w=6)
        viejo(240, 222, 1.02, (30, 40, 62), (70, 86, 112), (46, 58, 84), (20, 26, 44), ((84, 96, 120), (70, 82, 106)))
        a = 0.5 + 0.5 * math.sin(t * 3)
        c = tuple(int(q) for q in P.lerp3((96, 116, 150), (214, 232, 250), a))
        tp.arc(262, 146, 32, 0, 360, 4, c)
        tp.line(P.suave([(228, 178), (226, 134), (244, 108), (280, 106), (300, 134), (300, 184)])[:-6], 5, c)
        for d in (-1, 1):
            tp.line([(262 + d * 12 - 5, 142), (262 + d * 12 + 5, 142)], 4, c)
        tp.arc(262, 152, 9, 20, 160, 3, c)
        tp.line([(262, 178), (262, 196), (220, 214), (212, 260)], 4, c)
        tp.line([(262, 196), (306, 214), (314, 260)], 4, c)
        for y in range(4):
            yy = 100 + ((y * 66 + t * 50) % 246)
            tp.line([(146, yy), (334, yy)], 2, (120, 220, 250))
        tp.text(396, 160, "RAYOS X", "arialblack", 20, AC)
        tp.line([(388, 184), (330, 166)], 6, AC)
        tp.poly([(334, 156), (316, 160), (330, 176)], fill=AC)
        tp.rect(40, 150, 126, 300, fill=(200, 206, 220), outline=B, w=5, r=8)
        tp.rect(52, 164, 114, 206, fill=(60, 200, 160), outline=B, w=3)
        for i in range(6):
            tp.circle(62 + (i % 3) * 21, 230 + (i // 3) * 24, 7, fill=((240, 90, 80), (255, 206, 90), (90, 170, 240))[i % 3], outline=B, w=2)
    else:
        tp.rect(140, 90, 340, 354, fill=(200, 160, 90), outline=B, w=6)
        viejo(240, 222, 1.02, (70, 120, 180), (150, 190, 220), (50, 86, 140), B, ((250, 150, 60), (190, 110, 50)))
        P.rayos(tp, 238, 250, 50, 62, 14, (255, 214, 90), t, 6)
        tp.line([(400, 146), (400, 224), (316, 246)], 8, AC)
        tp.poly([(322, 230), (296, 250), (326, 262)], fill=AC)
        tp.text(400, 124, "¡COLOR!", "arialblack", 20, AC)
        tp.text(84, 150, "TODO", "arialblack", 24, (60, 110, 180))
        tp.text(84, 182, "AZUL", "arialblack", 28, (60, 110, 180))
        P.corazon(tp, 84, 240 + 5 * s, 16, (60, 110, 180))


SPEC = P.spec(
    634, "azul", "vals", ['ATRÁS DE ESTE', 'GUITARRISTA HAY', 'UNA MUJER'], 'Es El viejo', 'escondida', '¿¡DÓNDE!?',
    fondos=[(None, 114), ('Le sacaron', 111), ('Y viste', 80)],
    poses=[(None, 'señala'), ('escondida', 'susto'), ('Es El viejo', 'explica'), ('Le sacaron', 'explica'), ('mujer joven', 'susto'), ('Y viste', 'explica'), ('menos la', 'festeja'), ('Que te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es El viejo', 'Le sacaron', 'PICASSO,', '22 AÑOS'), ('Le sacaron', 'Y viste', 'RAYOS X: ABAJO', 'HABÍA UNA MUJER'), ('Y viste', 'Que te', 'TODO AZUL MENOS', 'LA GUITARRA')],
    preg=('Que te', '¿Qué te hace', 'sentir?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Le sacaron', 'd': 'Y viste'})
