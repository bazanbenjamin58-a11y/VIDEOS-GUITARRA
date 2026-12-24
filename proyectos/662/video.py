"""662 El pianista que se arruinó la mano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=662, nombre='El pianista que se arruinó la mano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 68),
           texto='¡Quiso fortalecer un dedo, y se quedó sin carrera! Robert Schumann soñaba con ser un pianista famoso. Practicaba con un aparato para los dedos, y cuentan que así se arruinó la mano derecha. Todavía se discute qué le pasó. ¿Qué hizo entonces? ¡Se dedicó a componer! Y hoy su música la tocan todos los pianistas. ¿Vos elongás antes de tocar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "c"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("SOÑABA EN GRANDE", "¡UNO, DOS… CRAC!", "¡A COMPONER!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(240, 206, 160))
        tp.rect(40, 330, 440, 360, fill=(170, 110, 74))
        tp.poly([(252, 330), (252, 206), (288, 190), (424, 190), (424, 330)], fill=(60, 34, 34), outline=B, w=5)
        tp.rect(226, 250, 300, 272, fill=(80, 48, 44), outline=B, w=4)
        P.teclado(tp, 214, 236, 292, 252, 7, [int(t * 5) % 7], (255, 206, 90), B)
        tp.line([(232, 272), (232, 330)], 10, B)
        P.figura(tp, 140, 352, 1.1, (60, 70, 110), pelo=(110, 70, 40), brazos=(24, 64), codos=(40, 24), boca=0.6, falda=None, largo=False, pant=(70, 60, 80), faja=None, borde=B)
        for x, y, r in ((186, 118, 6), (202, 106, 9)):
            tp.circle(x, y, r, fill=WHITE, outline=B, w=3)
        for x, y, r in ((252, 128, 28), (296, 114, 32), (346, 114, 32), (392, 128, 28), (322, 140, 34)):
            tp.circle(x, y, r + 4, fill=B)
        for x, y, r in ((252, 128, 28), (296, 114, 32), (346, 114, 32), (392, 128, 28), (322, 140, 34)):
            tp.circle(x, y, r, fill=WHITE)
        tp.text(322, 128 + 3 * s, "¡BRAVO!", "arialblack", 29, (190, 50, 40))
    elif k == 1:
        r_ = P.tramo(t, TT, "p", 3.0, 3.4)
        f = 0.5 + 0.5 * math.sin(t * 5) if r_ < 0.72 else 1.25
        tp.rect(40, 82, 440, 360, fill=(230, 214, 186))
        tp.rect(40, 322, 440, 360, fill=(150, 100, 70))
        tp.line([(98, 322), (98, 108), (332, 108), (332, 170)], 17, B)
        tp.line([(98, 322), (98, 108), (332, 108), (332, 170)], 9, (190, 130, 80))
        for x in (228, 332):
            tp.circle(x, 112, 12, fill=(210, 214, 224), outline=B, w=4)
        P_ = (244, 206, 170)
        tp.rect(170, 246, 300, 322, fill=P_, outline=B, w=5, r=20)
        tp.rect(186, 306, 286, 346, fill=(60, 70, 110), outline=B, w=5, r=6)
        tp.line([(176, 272), (138, 244)], 27, B)
        tp.line([(176, 272), (138, 244)], 19, P_)
        up = 34 * f
        for i, (x, h) in enumerate(((192, 44), (228, 54 + up), (264, 46), (290, 32))):
            tp.line([(x, 256), (x, 256 - h)], 29, B)
            tp.line([(x, 258), (x, 256 - h)], 21, P_)
            tp.rect(x - 7, 256 - h - 11, x + 7, 256 - h + 1, fill=(252, 226, 206), r=4)
        tp.rect(212, 214 - up * 0.6, 244, 226 - up * 0.6, fill=(200, 60, 50), outline=B, w=3, r=4)
        tp.line([(228, 190 - up), (228, 122)], 4, B)
        tp.line([(332, 122), (332, 190 + up * 0.7)], 4, B)
        tp.rect(314, 190 + up * 0.7, 350, 230 + up * 0.7, fill=(110, 116, 130), outline=B, w=4, r=4)
        tp.text(332, 210 + up * 0.7, "KG", "arialblack", 17, WHITE)
        if r_ >= 0.72:
            for i in range(6):
                q = i * math.pi / 3 + 0.4
                tp.line([(228 + 26 * math.cos(q), 170 + 26 * math.sin(q)), (228 + 44 * math.cos(q), 170 + 44 * math.sin(q))], 6, (220, 50, 40))
            tp.text(386, 128, "¡CRAC!", "arialblack", 23, (220, 50, 40))
    else:
        tp.rect(40, 82, 440, 360, fill=(110, 60, 50))
        tp.rect(40, 316, 440, 360, fill=(160, 100, 66))
        z = P.giro(316, 214, 1, 4)
        tp.poly([z(-104, -104), z(104, -104), z(104, 104), z(-104, 104)], fill=(255, 248, 230), outline=B, w=5)
        r_ = min(1, P.tramo(t, TT, "c", 2.4, 3.0) * 1.2)
        m_ = 0
        for j in range(4):
            y0 = -82 + j * 50
            for i in range(5):
                tp.line([z(-92, y0 + i * 7), z(92, y0 + i * 7)], 1.6, (120, 90, 80))
            for i in range(6):
                if m_ < r_ * 24:
                    yy = y0 + ((i * 5 + j * 3) % 6) * 5.6
                    q = z(-76 + i * 30, yy)
                    tp.circle(*q, 6, fill=B)
                    tp.line([(q[0] + 5, q[1]), (q[0] + 5, q[1] - 24)], 3, B)
                    ul = q
                m_ += 1
        P.figura(tp, 128, 354, 1.12, (60, 70, 110), pelo=(110, 70, 40), brazos=(40, 84), codos=(80, 14), boca=0.7, falda=None, largo=False, pant=(70, 60, 80), borde=B)
        tp.rect(74, 236, 108, 262, fill=WHITE, outline=B, w=3, r=8)
        tp.line([(80, 242), (102, 256)], 3, (200, 190, 180))
        tp.poly([(222, 224), (258, 160 + 4 * s), (270, 172 + 4 * s), (230, 228)], fill=(250, 250, 252), outline=B, w=3)


SPEC = P.spec(
    662, "lacre", "vals", ['QUISO MEJORAR', 'UN DEDO Y PERDIÓ', 'LA CARRERA'], 'Robert', 'sin carrera', '¿¡POR UN DEDO!?',
    fondos=[(None, 90), ('Practicaba', 81), ('Que hizo', 107)],
    poses=[(None, 'señala'), ('sin carrera', 'susto'), ('Robert', 'explica'), ('Practicaba', 'explica'), ('arruino', 'susto'), ('Se dedico', 'festeja'), ('Y hoy', 'explica'), ('Vos elongas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Robert', 'Practicaba', 'ROBERT SCHUMANN,', 'ALEMANIA'), ('Practicaba', 'Que hizo', 'EL APARATO', 'PARA LOS DEDOS'), ('Que hizo', 'Vos elongas', 'NO PUDO TOCAR…', '¡Y COMPUSO!')],
    preg=('Vos elongas', '¿Elongás antes', 'de tocar?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'Practicaba', 'c': 'Qué hizo'})
