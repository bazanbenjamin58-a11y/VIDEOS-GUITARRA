"""681 El director que murió de un golpe en el pie."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=681, nombre='El director que murió de un golpe en el pie', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 74),
           texto='¡Este director se murió de un golpe en el pie! Jean-Baptiste Lully, músico del rey de Francia, año mil seiscientos ochenta y siete. No dirigía con batuta, sino golpeando el piso con un bastón enorme. En pleno concierto, ¡se dio en el dedo! La herida se infectó. Le ofrecieron amputarlo, pero cuentan que dijo que no, porque quería seguir bailando. ¿Preferís la batuta?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "o"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¡PUM! ¡PUM! ¡PUM!", "¡AUCH!", "¡YO SIGO BAILANDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def peluca(x, y, e, c=(110, 66, 40)):
        for d in (-1, 1):
            for j in range(5):
                tp.circle(x + d * (27 + 3 * math.sin(j)) * e, y + (-22 + j * 17) * e, 15 * e, fill=c, outline=B, w=4 * e)
        tp.poly(P.suave([(x - 34 * e, y - 14 * e), (x - 30 * e, y - 44 * e), (x - 10 * e, y - 56 * e), (x, y - 44 * e), (x + 10 * e, y - 56 * e), (x + 30 * e, y - 44 * e), (x + 34 * e, y - 14 * e), (x + 16 * e, y - 30 * e), (x, y - 33 * e), (x - 16 * e, y - 30 * e)]), fill=c, outline=B, w=4 * e)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(230, 200, 150))
        for x in (62, 150, 330, 418):
            tp.rect(x - 14, 82, x + 14, 320, fill=(246, 226, 184), outline=B, w=3)
        tp.rect(40, 318, 440, 360, fill=(170, 110, 74))
        g = abs(math.sin(t * 5))
        P.figura(tp, 170, 354, 1.04, (190, 40, 60), pelo=(110, 66, 40), brazos=(26, 74), codos=(30, 60), boca=0.8, falda=None, largo=False, pant=(240, 230, 210), borde=B)
        peluca(170, 354 - 178, 1.0)
        x, y = 262, 344 - 30 * g
        tp.line([(x, y), (x, y - 206)], 17, B)
        tp.line([(x, y), (x, y - 206)], 9, (214, 160, 70))
        tp.circle(x, y - 212, 15, fill=(255, 206, 70), outline=B, w=5)
        tp.rect(x - 9, y - 8, x + 9, y + 2, fill=(120, 120, 130), outline=B, w=3)
        tp.circle(x - 4, y - 120, 11, fill=(244, 206, 170), outline=B, w=4)
        if g < 0.35:
            for d in (-1, 1):
                for j in range(2):
                    tp.line([(x + d * (20 + j * 6), 344 - j * 14), (x + d * (40 + j * 8), 336 - j * 22)], 6, (200, 50, 40))
        tp.text(362, 166 + 6 * g, "¡PUM!", "arialblack", 34, (200, 50, 40))
        P.notas(tp, t, 316, 424, 230, 290, 3, (110, 40, 40), 0.9)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 180))
        tp.rect(40, 316, 440, 360, fill=(170, 110, 74))
        q = 3 * math.sin(t * 26)
        tp.poly([(96, 82), (166, 82), (176, 232), (100, 240)], fill=(246, 240, 226), outline=B, w=6)
        tp.poly(P.suave([(98, 232), (176, 224), (228, 262), (300, 280), (318, 306), (298, 318), (110, 318), (90, 290)]), fill=(150, 90, 60), outline=B, w=6)
        tp.poly([(140, 236), (186, 228), (196, 262), (150, 270)], fill=(240, 190, 80), outline=B, w=4)
        r = 27 + 4 * math.sin(t * 7)
        tp.circle(300 + q, 288, r, fill=(240, 80, 70), outline=B, w=6)
        tp.ellipse(296 + q, 272, 316 + q, 284, fill=(255, 210, 200), outline=B, w=3)
        P.rayos(tp, 300, 288, 44, 62, 11, (220, 50, 40), t)
        z = P.giro(326, 246, 1, 24)
        tp.line([z(0, 0), z(0, -164)], 25, B)
        tp.line([z(0, 0), z(0, -164)], 15, (214, 160, 70))
        tp.poly([z(-13, -8), z(13, -8), z(10, 12), z(-10, 12)], fill=(120, 120, 130), outline=B, w=4)
        tp.text(262, 128 + 3 * s, "¡AY, AY!", "arialblack", 30, (200, 50, 40))
    else:
        tp.rect(40, 82, 440, 360, fill=(200, 214, 230))
        tp.rect(40, 330, 440, 360, fill=(150, 110, 90))
        tp.rect(54, 236, 70, 344, fill=(130, 76, 50), outline=B, w=5)
        tp.rect(66, 278, 296, 330, fill=(246, 240, 226), outline=B, w=5)
        tp.poly([(120, 276), (296, 276), (296, 330), (130, 330)], fill=(190, 40, 60), outline=B, w=5)
        tp.rect(290, 256, 306, 344, fill=(130, 76, 50), outline=B, w=5)
        tp.rect(70, 252, 128, 284, fill=WHITE, outline=B, w=4, r=9)
        tp.circle(112, 246, 23, fill=(244, 206, 170), outline=B, w=5)
        peluca(112, 250, 0.68)
        for d in (-1, 1):
            tp.circle(112 + d * 8, 243, 2.6, fill=B)
        tp.arc(112, 248, 8, 20, 160, 3, B)
        y = 262 + 3 * math.sin(t * 6)
        tp.circle(276, y, 18, fill=(250, 246, 236), outline=B, w=5)
        tp.line([(262, y - 6), (290, y + 6)], 3, (200, 190, 180))
        for x, y0, r in ((146, 206, 6), (160, 192, 9)):
            tp.circle(x, y0, r, fill=WHITE, outline=B, w=3)
        for q in (4, 0):
            for x, y0, r in ((200, 150, 34), (246, 128, 38), (292, 150, 34), (246, 164, 36)):
                tp.circle(x, y0, r + q, fill=B if q else WHITE)
        a = 16 * math.sin(t * 4)
        P.monigote(tp, 246, 188, 0.62, (190, 40, 60), (110, 66, 40), (244, 206, 170), brazos=(120 + a, 120 - a), borde=B, pant=(240, 230, 210))
        P.figura(tp, 380, 352, 0.92, (60, 60, 76), pelo=(200, 196, 190), brazos=(70, 24), codos=(50, 20), boca=-0.6, falda=None, largo=False, pant=(50, 50, 66), sombrero=(50, 50, 66), borde=B)
        z = P.giro(338, 236, 1, -70)
        tp.poly([z(-8, 0), z(8, 0), z(8, 44), z(-8, 44)], fill=(210, 216, 228), outline=B, w=3)
        for j in range(5):
            tp.poly([z(8, j * 9), z(14, j * 9 + 4), z(8, j * 9 + 9)], fill=(210, 216, 228), outline=B, w=2)


SPEC = P.spec(
    681, "lacre", "vals", ['SE MURIÓ POR', 'DIRIGIR UN', 'CONCIERTO'], 'Jean', 'un golpe', '¿¡EN EL PIE!?',
    fondos=[(None, 91), ('En pleno', 108), ('Le ofrecieron', 90)],
    poses=[(None, 'señala'), ('un golpe', 'susto'), ('Jean', 'explica'), ('No dirigia', 'explica'), ('En pleno', 'susto'), ('Le ofrecieron', 'explica'), ('bailando', 'festeja'), ('Preferis', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jean', 'En pleno', 'LULLY DIRIGÍA', 'A BASTONAZOS'), ('En pleno', 'Le ofrecieron', '¡SE DIO EN', 'EL DEDO!'), ('Le ofrecieron', 'Preferis', 'NO DEJÓ QUE', 'LO OPERARAN')],
    preg=('Preferis', '¿Preferís', 'la batuta?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'En pleno', 'o': 'Le ofrecieron'})
