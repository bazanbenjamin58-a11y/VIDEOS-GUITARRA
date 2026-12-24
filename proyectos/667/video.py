"""667 Se robaron la guitarra de Vermeer."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=667, nombre='Se robaron la guitarra de Vermeer', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 70),
           texto='¡Se robaron una guitarra que no suena! Es La guitarrista, un cuadro de Vermeer. Londres, mil novecientos setenta y cuatro: rompieron una ventana a mazazos y se la llevaron. Pasaron diez semanas. ¿Dónde apareció? ¡En el patio de una iglesia! Un poco húmeda, pero sana. Y hoy cuelga en la misma casa de siempre. ¿Qué harías si te roban la guitarra?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "d"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("NO SUENA, PERO VALE", "¡SE LA LLEVARON!", "¡ACÁ ESTÁ!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cuadro(x, y, e, a, lleno=True):
        z = P.giro(x, y, e, a)
        tp.poly([z(-92, -106), z(92, -106), z(92, 106), z(-92, 106)], fill=(214, 160, 70), outline=B, w=5 * e)
        tp.poly([z(-82, -96), z(82, -96), z(82, 96), z(-82, 96)], fill=(170, 116, 40))
        tp.poly([z(-74, -88), z(74, -88), z(74, 88), z(-74, 88)], fill=(150, 140, 120) if lleno else (60, 40, 36), outline=B, w=3 * e)
        if not lleno:
            return z
        tp.poly([z(6, -80), z(60, -80), z(60, -36), z(6, -36)], fill=(190, 150, 80), outline=B, w=2 * e)
        tp.poly([z(11, -75), z(55, -75), z(55, -41), z(11, -41)], fill=(110, 150, 130))
        tp.poly([z(-70, 88), z(-62, 30), z(-44, 2), z(-22, -6), z(0, 2), z(20, 34), z(30, 88)], fill=(236, 190, 60), outline=B, w=4 * e)
        tp.poly([z(-46, 6), z(-22, -4), z(2, 6), z(-8, 18), z(-34, 18)], fill=(250, 246, 236), outline=B, w=3 * e)
        tp.circle(*z(-22, -36), 25 * e, fill=(244, 208, 176), outline=B, w=4 * e)
        tp.poly([z(-48, -34), z(-46, -56), z(-22, -66), z(2, -56), z(4, -34), z(-6, -48), z(-38, -48)], fill=(110, 66, 40), outline=B, w=3 * e)
        for d in (-1, 1):
            for j in range(3):
                tp.circle(*z(-22 + d * 27, -36 + j * 11), 6 * e, fill=(110, 66, 40), outline=B, w=2 * e)
            tp.circle(*z(-22 + d * 9, -36), 2.6 * e, fill=B)
        tp.arc(*z(-22, -30), 9 * e, 20, 160, 3 * e, (170, 60, 50))
        g = P.giro(*z(-26, 48), e, 64 + a)
        tp.poly([g(-5, -20), g(5, -20), g(5, -96), g(-5, -96)], fill=(80, 46, 30), outline=B, w=2 * e)
        tp.poly([g(-8, -94), g(8, -94), g(6, -114), g(-6, -114)], fill=(80, 46, 30), outline=B, w=2 * e)
        tp.poly(P.suave([g(0, 32), g(20, 24), g(22, 6), g(13, -7), g(15, -20), g(0, -28), g(-15, -20), g(-13, -7), g(-22, 6), g(-20, 24)]), fill=(224, 166, 96), outline=B, w=3 * e)
        tp.circle(*g(0, -4), 7 * e, fill=(80, 46, 30))
        for c in (-60, 12):
            tp.circle(*z(*((-56, 46) if c < 0 else (10, 42))), 7 * e, fill=(244, 208, 176), outline=B, w=2 * e)
        return z
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(120, 60, 56))
        for i in range(9):
            tp.line([(62 + i * 45, 82), (62 + i * 45, 330)], 4, (134, 72, 66))
        tp.rect(40, 330, 440, 360, fill=(90, 50, 40))
        cuadro(240, 214, 1.06, 1.2 * s)
        for x in (76, 404):
            tp.line([(x, 330), (x, 270)], 6, (214, 160, 70))
            tp.circle(x, 266, 9, fill=(240, 190, 90), outline=B, w=3)
        tp.line([(76, 280), (150, 302), (240, 308), (330, 302), (404, 280)], 7, (190, 40, 50))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(34, 34, 62))
        tp.rect(58, 104, 250, 330, fill=(20, 24, 50), outline=(214, 200, 180), w=9)
        tp.circle(206, 146, 21, fill=(255, 244, 200))
        tp.line([(154, 104), (154, 330)], 7, (214, 200, 180))
        tp.line([(58, 216), (250, 216)], 7, (214, 200, 180))
        P0 = (110, 262)
        tp.poly([(P0[0] + r * math.cos(a), P0[1] + r * math.sin(a)) for r, a in [((44 if i % 2 else 25), i * math.pi / 7) for i in range(14)]], fill=(90, 120, 190), outline=WHITE, w=4)
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            a = i * 1.05 + 0.3
            x, y = max(52, P0[0] + (30 + 62 * u) * math.cos(a)), min(346, P0[1] + (30 + 44 * u) * math.sin(a) + 26 * u * u)
            tp.poly([(x, y - 8), (x + 8, y + 5), (x - 7, y + 6)], fill=(190, 220, 244), outline=B, w=2)
        z = P.giro(196, 330, 1, -30 + 13 * math.sin(t * 6))
        tp.line([z(0, 0), z(0, -92)], 12, B)
        tp.line([z(0, 0), z(0, -92)], 6, (190, 130, 80))
        tp.poly([z(-30, -112), z(30, -112), z(30, -78), z(-30, -78)], fill=(150, 156, 172), outline=B, w=5)
        cuadro(350, 206, 0.76, -5 + 3 * s, False)
        tp.text(350, 206, "?", "arialblack", 84, (240, 190, 90))
        tp.text(350, 328, "23 / 2 / 1974", "arialblack", 21, (240, 214, 170))
    else:
        tp.rect(40, 82, 440, 360, fill=(170, 206, 226))
        tp.poly([(210, 300), (210, 160), (262, 160), (262, 300)], fill=(190, 180, 170), outline=B, w=5)
        tp.poly([(204, 162), (236, 96), (268, 162)], fill=(110, 90, 96), outline=B, w=5)
        tp.line([(236, 98), (236, 84)], 4, B)
        tp.rect(262, 214, 420, 300, fill=(204, 194, 182), outline=B, w=5)
        tp.poly([(254, 216), (290, 176), (404, 176), (430, 216)], fill=(110, 90, 96), outline=B, w=5)
        for x in (290, 334, 378):
            tp.poly([(x - 12, 286), (x - 12, 248), (x, 232), (x + 12, 248), (x + 12, 286)], fill=(80, 120, 170), outline=B, w=4)
        tp.circle(236, 194, 12, fill=(80, 120, 170), outline=B, w=4)
        tp.rect(40, 296, 440, 360, fill=(110, 170, 96))
        for x, y in ((392, 340), (70, 316)):
            tp.poly([(x - 20, y), (x - 20, y - 34), (x - 12, y - 46), (x + 12, y - 46), (x + 20, y - 34), (x + 20, y)], fill=(170, 172, 180), outline=B, w=4)
            tp.line([(x - 9, y - 26), (x + 9, y - 26)], 3, B)
        cuadro(306, 296, 0.52, -8)
        P.figura(tp, 140, 354, 1.0, (40, 54, 100), pelo=(120, 80, 50), brazos=(20, 78), codos=(24, 10), boca=0.9, falda=None, largo=False, pant=(30, 40, 80), borde=B)
        tp.poly([(114, 174), (118, 136), (140, 122), (162, 136), (166, 174)], fill=(40, 54, 100), outline=B, w=5)
        tp.rect(106, 170, 174, 180, fill=(30, 40, 80), outline=B, w=4)
        tp.circle(140, 152, 7, fill=(240, 200, 90), outline=B, w=2)


SPEC = P.spec(
    667, "lacre", "vals", ['SE ROBARON UNA', 'GUITARRA QUE', 'NO SUENA'], 'Es La', 'robaron', '¿¡NO SUENA!?',
    fondos=[(None, 107), ('Londres', 114), ('Donde', 108)],
    poses=[(None, 'señala'), ('robaron', 'susto'), ('Es La', 'explica'), ('mazazos', 'susto'), ('Donde', 'explica'), ('iglesia', 'festeja'), ('Y hoy', 'explica'), ('Que harias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es La', 'Londres', 'LA GUITARRISTA,', 'DE VERMEER'), ('Londres', 'Donde', 'ROBO EN LONDRES,', 'AÑO 1974'), ('Donde', 'Que harias', 'EN EL PATIO DE', 'UNA IGLESIA')],
    preg=('Que harias', '¿Qué harías si te', 'roban la guitarra?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Londres', 'd': 'Dónde aparec'})
