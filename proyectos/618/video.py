"""618 El perro que escuchaba discos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=618, nombre='El perro que escuchaba discos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 80),
           texto='¡El perro más famoso de la música existió de verdad! Se llamaba Nipper, y vivía en Inglaterra. Su dueño, el pintor Francis Barraud, recordaba cómo ladeaba la cabeza para escuchar el fonógrafo, y lo pintó así. Nadie quería el cuadro, hasta que una discográfica lo compró por cien libras. ¡Y ladró en millones de discos! ¿Tu mascota escucha cuando tocás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "m"), 2.3)
    B = (64, 38, 26)
    P.tit(tp, w, ("¿QUIÉN HABLA AHÍ?", "¡CIEN LIBRAS!", "LA VOZ DEL AMO")[k], AC, m=46)
    s = math.sin(t * 2.2)

    def nipper(x, y, e, lad=1.0):
        z = P.giro(x, y, e, 0)
        W, N = (252, 248, 240), (90, 62, 48)
        tp.poly(P.suave([z(26, 0), z(-46, 0), z(-58, -34), z(-34, -76), z(-2, -104), z(22, -92), z(26, -50)]), fill=W, outline=B, w=5)
        tp.line([z(16, -56), z(20, -4)], 20 * e, B)
        tp.line([z(16, -56), z(20, -6)], 12 * e, W)
        tp.line(P.suave([z(-52, -14), z(-76, -26), z(-82, -48 + 8 * s)])[:-6], 10 * e, B)
        tp.line(P.suave([z(-52, -14), z(-76, -26), z(-82, -48 + 8 * s)])[:-6], 5 * e, W)
        tp.ellipse(*z(-52, -20), *z(-14, 4), fill=W, outline=B, w=4)
        h = P.giro(*z(12, -118), e, -16 * lad - 4 * s)
        tp.poly(P.suave([h(-30, -8), h(-22, -34), h(8, -38), h(30, -20), h(58, -10), h(60, 6), h(30, 16), h(-8, 24), h(-28, 14)]), fill=W, outline=B, w=5)
        tp.poly(P.suave([h(-28, -30), h(-42, -20), h(-44, 14), h(-24, 20), h(-14, -8)]), fill=N, outline=B, w=4)
        tp.poly(P.suave([h(10, -36), h(26, -46), h(38, -26), h(22, -20)]), fill=N, outline=B, w=4)
        tp.circle(*h(16, -10), 4.6 * e, fill=B)
        tp.ellipse(*h(50, -14), *h(66, 0), fill=B)
        tp.arc(*h(40, 0), 12 * e, 30, 130, 3, B)
        tp.poly([z(-2, -88), z(26, -84), z(26, -74), z(-4, -76)], fill=(210, 60, 50), outline=B, w=3)

    def fono(x, y, e):
        z = P.giro(x, y, e, 0)
        tp.rect(*z(-52, -34), *z(52, 0), fill=(150, 92, 54), outline=B, w=5, r=4)
        tp.rect(*z(-60, -4), *z(60, 8), fill=(120, 72, 42), outline=B, w=4, r=3)
        tp.ellipse(*z(-40, -48), *z(40, -30), fill=(40, 36, 44), outline=B, w=4)
        tp.line(P.suave([z(30, -40), z(46, -64), z(30, -88), z(6, -92)])[:-6], 13 * e, B)
        tp.line(P.suave([z(30, -40), z(46, -64), z(30, -88), z(6, -92)])[:-6], 7 * e, (230, 180, 80))
        tp.poly([z(14, -82), z(14, -104), z(-52, -148), z(-52, -40)], fill=(240, 190, 90), outline=B, w=5)
        tp.ellipse(*z(-68, -150), *z(-38, -38), fill=(200, 140, 56), outline=B, w=5)
        return z(-60, -94)
    if k == 1:
        tp.rect(28, 82, 452, 360, fill=(236, 220, 196))
        tp.rect(50, 96, 300, 306, fill=(206, 150, 70), outline=B, w=6, r=4)
        tp.rect(68, 114, 282, 288, fill=(120, 84, 60), outline=B, w=4)
        nipper(130, 276, 0.8)
        a, b = fono(238, 270, 0.78)
        P.figura(tp, 386, 352, 1.0, (70, 90, 130), pelo=(90, 60, 40), brazos=(64, 22), codos=(46, 14), boca=0.7, falda=None, largo=False, pant=(70, 60, 60), barba=(110, 74, 48), borde=B)
        tp.rect(104, 312, 246, 350, fill=(250, 240, 214), outline=B, w=4, r=4)
        tp.text(175, 331, "£100", "arialblack", 28, (40, 130, 70))
        P.corazon(tp, 350, 116 + 5 * s, 13, (230, 80, 80))
    elif k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        tp.rect(28, 316, 452, 360, fill=(190, 130, 84))
        tp.ellipse(60, 322, 420, 358, fill=(214, 96, 76), outline=B, w=4)
        nipper(142, 344, 1.3)
        a, b = fono(352, 340, 1.2)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            tp.arc(a + 14, b, 24 + 44 * u, 140, 220, 5, (230, 110, 60))
        tp.text(262, 116 + 4 * s, "¿?", "arialblack", 40, (210, 90, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(180, 50, 50))
        z = P.giro(240, 222, 1, 0)
        tp.circle(240, 222, 134, fill=(30, 28, 34), outline=(20, 18, 22), w=4)
        for r in (124, 114, 104, 94):
            tp.circle(240, 222, r, outline=(62, 58, 68), w=2)
        a = t * 60
        for d in (0, 180):
            tp.arc(240, 222, 109, a + d, a + d + 26, 16, (90, 86, 98))
        tp.circle(240, 222, 84, fill=(250, 226, 170), outline=B, w=4)
        nipper(206, 270, 0.62)
        fono(276, 266, 0.56)
        tp.circle(240, 222, 6, fill=(20, 18, 22))
        for i, x in enumerate((74, 406)):
            tp.text(x, 130 + 4 * math.sin(t * 4 + i), "¡GUAU!", "arialblack", 23, WHITE)
        P.notas(tp, t, 50, 100, 230, 330, 2, (255, 214, 90), 0.9)
        P.notas(tp, t + 1, 390, 440, 230, 330, 2, (255, 214, 90), 0.9)


SPEC = P.spec(
    618, "naranja", "folk", ['ESTE PERRO', 'ESCUCHABA', 'DISCOS'], 'Se llamaba', 'de verdad', '¡GUAU!',
    fondos=[(None, 83), ('dueño', 125), ('discografica', 143)],
    poses=[(None, 'señala'), ('de verdad', 'susto'), ('Se llamaba', 'explica'), ('lo pinto', 'explica'), ('millones', 'festeja'), ('Tu mascota', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llamaba', 'Nadie queria', 'NIPPER,', 'DE INGLATERRA'), ('Nadie queria', 'ladro en', 'RECHAZADO…', 'Y VENDIDO EN £100'), ('ladro en', 'Tu mascota', 'LA VOZ DEL AMO,', 'EN MILLONES')],
    preg=('Tu mascota', '¿Tu mascota', 'te escucha?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'Nadie querí', 'm': 'ladró en'})
