"""624 La canción que cobraban otros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=624, nombre='La canción que cobraban otros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 70),
           texto='¡Este himno de los noventa lo cobraban otros! The Verve usó en Bitter Sweet Symphony unos segundos de una versión orquestal de un tema de los Rolling Stones. Hubo juicio, y perdieron todo: la firma y la plata. Veintidós años después, Mick Jagger y Keith Richards se la devolvieron al cantante, sin pedirle nada. ¿Vos qué hubieras hecho?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("j", "d"), 2.3)
    P.tit(tp, w, ("SOLO UNOS SEGUNDOS", "¡TODO PARA ELLOS!", "¡DEVUELTA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    Z = (30, 60, 50)
    if k == 0:
        for f_ in range(2):
            y = 150 + f_ * 108
            tp.rect(50, y - 36, 430, y + 40, fill=(40, 84, 70), outline=TIZA, w=4, r=8)
            for i in range(44):
                h = 5 + 24 * abs(math.sin(i * 0.7 + f_ * 2) * math.sin(i * 0.23 + 1 + f_))
                x = 62 + i * 8.3
                m_ = 14 <= i <= 21
                tp.line([(x, y + 2 - h), (x, y + 2 + h)], 5, (255, 190, 110) if m_ else (150, 180, 170))
        tp.rect(172, 112, 244, 192, outline=(255, 190, 110), w=5, r=6)
        u = (t * 0.6) % 1
        tp.line([(208, 194), (208, 218)], 6, (255, 190, 110))
        tp.poly([(194, 208), (222, 208), (208, 222)], fill=(255, 190, 110))
        tp.text(240, 98, "VERSIÓN ORQUESTAL, 1965", "arialblack", 17, TIZA)
        tp.text(240, 318, "BITTER SWEET SYMPHONY", "arialblack", 21, TIZA)
        tp.text(240, 344, "1997", "arialblack", 21, (255, 190, 110))
    elif k == 1:
        P.figura(tp, 120, 350, 1.04, (120, 120, 90), pelo=(110, 74, 50), brazos=(40, 40), codos=(20, 20), boca=-0.8, falda=None, largo=False, pant=(70, 80, 100), borde=TIZA)
        tp.rect(284, 236, 430, 340, fill=(90, 80, 60), outline=TIZA, w=5, r=8)
        tp.rect(346, 222, 368, 242, outline=TIZA, w=5, r=4)
        tp.text(357, 290, "OTROS", "arialblack", 27, WHITE)
        for i in range(6):
            u = (t * 0.45 + i / 6) % 1
            x = 160 + 196 * u
            y = 214 - 100 * math.sin(math.pi * u) + 12 * u
            z = P.giro(x, y, 1, 200 * u + i * 40)
            tp.poly([z(-24, -13), z(24, -13), z(24, 13), z(-24, 13)], fill=(130, 210, 140), outline=Z, w=3)
            tp.circle(x, y, 7, fill=(230, 250, 220), outline=Z, w=2)
        tp.text(240, 338, "$ → $$$", "arialblack", 26, (255, 190, 110)) if False else None
    else:
        P.figura(tp, 122, 350, 1.04, (120, 120, 90), pelo=(110, 74, 50), brazos=(96, 96), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(70, 80, 100), borde=TIZA)
        for i, (x, c, p_) in enumerate(((304, (190, 60, 80), (90, 60, 50)), (396, (60, 60, 90), (150, 146, 150)))):
            P.figura(tp, x, 350, 1.0, c, pelo=p_, brazos=(70 if i == 0 else 24, 24), codos=(20, 10), boca=0.5, falda=None, largo=i == 0, pant=(50, 50, 60), borde=TIZA)
        z = P.giro(212, 176 + 5 * s, 1, -6)
        tp.poly([z(-52, -34), z(52, -34), z(52, 34), z(-52, 34)], fill=(255, 250, 230), outline=TIZA, w=4)
        tp.text(*z(0, -14), "TU CANCIÓN", "arialblack", 13.5, Z)
        tp.line(P.suave([z(-36, 14), z(-20, 2), z(-8, 18), z(8, 4), z(20, 18), z(36, 8)])[:-6], 4, (60, 110, 200))
        P.corazon(tp, 212, 116 + 4 * s, 12, ROJO)


SPEC = P.spec(
    624, "pizarra", "pop", ['ÉL LA CANTABA', 'Y LA PLATA IBA', 'PARA OTROS'], 'The Verve', 'otros', '¿¡CÓMO!?',
    fondos=[(None, 98), ('Hubo juicio', 107), ('Veintidos', 103)],
    poses=[(None, 'señala'), ('otros', 'susto'), ('The Verve', 'explica'), ('Hubo juicio', 'susto'), ('Veintidos', 'explica'), ('devolvieron', 'festeja'), ('Vos que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('The Verve', 'Hubo juicio', 'USARON UNOS', 'SEGUNDOS AJENOS'), ('Hubo juicio', 'Veintidos', '1997: PERDIERON', 'FIRMA Y PLATA'), ('Veintidos', 'Vos que', '2019: LOS STONES', 'SE LA DEVOLVIERON')],
    preg=('Vos que', '¿Vos qué', 'hubieras hecho?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'j': 'Hubo juicio', 'd': 'devolvieron'})
