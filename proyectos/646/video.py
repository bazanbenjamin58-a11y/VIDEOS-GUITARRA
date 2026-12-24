"""646 La música que daba vergüenza."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=646, nombre='La música que daba vergüenza', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 72),
           texto='¡Esta música daba vergüenza, y hoy es patrimonio de la humanidad! La bachata nació en República Dominicana, a principios de los sesenta. Decían que era de pobres y de cabaret, y casi ninguna radio la pasaba. ¿Quién la bancó? Una emisora popular, Radio Guarachita. ¿Y el instrumento que manda? ¡La guitarra! En dos mil diecinueve entró en la lista de la Unesco. ¿La bailás?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "u"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡ACÁ NO SE PASA!", "¡ACÁ SÍ!", "¡AL MUNDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    PI = ((150, 98, 70), (190, 130, 92))
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 226, 184))
        tp.rect(44, 326, 446, 360, fill=(214, 160, 110))
        for i in range(3):
            x = 296 + i * 46
            tp.rect(x - 23, 120 + i * 62 - 8, x + 60 - i * 10, 168 + i * 62 - 8, fill=((200, 90, 80), (90, 140, 180), (120, 130, 150))[i], outline=B, w=4, r=8)
            tp.circle(x - 2, 144 + i * 62 - 8, 14, fill=WHITE, outline=B, w=3)
            tp.line([(x + 20, 134 + i * 62), (x + 48 - i * 10, 134 + i * 62)], 4, WHITE)
            z = P.giro(x + 18, 144 + i * 62 - 8, 1, 0)
            tp.line([z(-26, -20), z(26, 20)], 8, (220, 40, 50))
            tp.line([z(26, -20), z(-26, 20)], 8, (220, 40, 50))
        P.figura(tp, 146, 352, 1.08, (250, 240, 220), pelo=(30, 24, 28), piel=PI[0], boca=-0.6, falda=None, largo=False, pant=(90, 110, 150), guita="criolla", sombrero=(230, 190, 110), borde=B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(170, 226, 232))
        tp.circle(394, 124, 26, fill=(255, 214, 90))
        tp.rect(44, 322, 446, 360, fill=(120, 190, 120))
        tp.line([(116, 326), (146, 132)], 7, B)
        tp.line([(176, 326), (146, 132)], 7, B)
        for i in range(5):
            y = 296 - i * 36
            u = (326 - y) / 194
            tp.line([(116 + 30 * u, y), (176 - 30 * u, y)], 4, B)
            if i < 4:
                u2 = (326 - y + 36) / 194
                tp.line([(116 + 30 * u, y), (176 - 30 * u2, y - 36)], 3, B)
        tp.circle(146, 126, 9, fill=(230, 60, 60), outline=B, w=3)
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            for d in (-1, 1):
                tp.arc(146, 126, 18 + 46 * u, (-42 if d > 0 else 138), (42 if d > 0 else 222), 5, (230, 90, 60))
        tp.rect(206, 226, 432, 330, fill=(255, 196, 90), outline=B, w=5)
        tp.poly([(194, 230), (218, 196), (420, 196), (444, 230)], fill=(230, 90, 70), outline=B, w=5)
        tp.text(319, 250, "RADIO", "arialblack", 20, B)
        tp.text(319, 276, "GUARACHITA", "arialblack", 24, (200, 40, 60))
        tp.rect(222, 294, 262, 330, fill=(110, 70, 50), outline=B, w=4)
        for x in (296, 356):
            tp.rect(x, 292, x + 46, 318, fill=(190, 232, 244), outline=B, w=4)
        P.notas(tp, t, 230, 330, 120, 184, 4, (230, 90, 60), 0.9)
    else:
        tp.rect(44, 82, 446, 360, fill=(60, 60, 120))
        tp.circle(245, 214, 118, fill=(90, 170, 220), outline=B, w=5)
        for p_ in ([(172, 150), (214, 128), (240, 150), (222, 186), (196, 194), (206, 214), (190, 210)], [(212, 222), (246, 234), (240, 270), (222, 302), (212, 262)], [(280, 150), (322, 140), (346, 180), (322, 196), (296, 188)], [(284, 200), (318, 208), (308, 262), (290, 250)]):
            tp.poly(P.suave(p_), fill=(130, 200, 120))
        a = t * 3
        P.figura(tp, 204, 352 - 5 * abs(math.sin(a)), 1.02, (250, 90, 120), pelo=(40, 26, 28), piel=PI[1], brazos=(150, 60), codos=(10, 30), boca=0.8, falda="corta", paso_=8 * math.sin(a), borde=B)
        P.figura(tp, 292, 352 - 5 * abs(math.sin(a)), 1.06, (250, 246, 236), pelo=(30, 22, 26), piel=PI[0], brazos=(60, 150), codos=(30, 10), boca=0.8, falda=None, largo=False, pant=(40, 60, 90), paso_=-8 * math.sin(a), borde=B)
        tp.text(98, 118, "2019", "arialblack", 26, (255, 220, 120))
        tp.text(390, 118, "UNESCO", "arialblack", 19, (255, 220, 120))
        P.notas(tp, t, 64, 120, 170, 290, 3, (255, 220, 120), 0.9)
        P.notas(tp, t + 1, 372, 430, 170, 290, 3, (255, 220, 120), 0.9)


SPEC = P.spec(
    646, "turquesa", "bossa", ['DABA VERGÜENZA', 'Y HOY ES', 'PATRIMONIO'], 'La bachata', 'verguenza', '¿¡CUÁL ES!?',
    fondos=[(None, 92), ('Quien la banco', 117), ('En dos mil', 84)],
    poses=[(None, 'señala'), ('verguenza', 'susto'), ('La bachata', 'explica'), ('Decian', 'susto'), ('Quien la banco', 'explica'), ('La guitarra', 'festeja'), ('En dos mil', 'festeja'), ('La bailas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La bachata', 'Quien la banco', 'BACHATA: CASI', 'NADIE LA PASABA'), ('Quien la banco', 'En dos mil', 'RADIO GUARACHITA', 'SÍ LA PASÓ'), ('En dos mil', 'La bailas', '2019: PATRIMONIO', 'DE LA UNESCO')],
    preg=('La bailas', '¿La', 'bailás?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Quién la banc', 'u': 'En dos mil'})
