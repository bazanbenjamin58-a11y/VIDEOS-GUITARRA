"""640 El león que se vendió por diez chelines."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=640, nombre='El león que se vendió por diez chelines', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 72),
           texto='¡Vendió este éxito por diez chelines! Solomon Linda la grabó en Sudáfrica, en mil novecientos treinta y nueve. Se llamaba Mbube, que en zulú es león. En Estados Unidos entendieron cualquier cosa, y cantaron uimoué, uimoué. ¿Te suena? ¡El león duerme esta noche! Linda murió sin cobrar regalías, pero su familia hizo juicio, y arreglaron en dos mil seis. ¿La cantaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "l"), 2.3)
    B = TIZA
    P.tit(tp, w, ("MBUBE = LEÓN", "¿¿WIMOWEH??", "SU NOMBRE, POR FIN")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def leon(x, y, e, dor=False):
        n = 12
        for i in range(n):
            a = i * 2 * math.pi / n + 0.05 * s
            tp.circle(x + 50 * e * math.cos(a), y + 47 * e * math.sin(a), 21 * e, fill=(196, 100, 44), outline=TIZA, w=3)
        tp.circle(x, y, 53 * e, fill=(196, 100, 44))
        for d in (-1, 1):
            tp.circle(x + d * 35 * e, y - 35 * e, 14 * e, fill=(246, 184, 90), outline=TIZA, w=3)
        tp.circle(x, y, 43 * e, fill=(250, 196, 104), outline=TIZA, w=4)
        tp.ellipse(x - 22 * e, y + 4 * e, x + 22 * e, y + 35 * e, fill=(255, 232, 190))
        for d in (-1, 1):
            if dor:
                tp.arc(x + d * 17 * e, y - 11 * e, 8 * e, 10, 170, 4, (50, 34, 30))
            else:
                tp.circle(x + d * 17 * e, y - 9 * e, 5 * e, fill=(50, 34, 30))
        tp.poly([(x - 10 * e, y + 3 * e), (x + 10 * e, y + 3 * e), (x, y + 14 * e)], fill=(90, 50, 40))
        tp.line([(x, y + 13 * e), (x, y + 21 * e)], 3, (90, 50, 40))
        if dor:
            tp.arc(x, y + 17 * e, 8 * e, 20, 160, 3, (90, 50, 40))
        else:
            tp.ellipse(x - 9 * e, y + 20 * e, x + 9 * e, y + (24 + 7 * abs(s)) * e, fill=(170, 60, 60), outline=(90, 50, 40), w=2)
    PI = (120, 78, 56)
    if k == 0:
        leon(128, 200, 1.18)
        for i, x in enumerate((262, 330, 398)):
            P.figura(tp, x, 352, 0.86, ((230, 230, 236), (250, 206, 90), (230, 230, 236))[i], pelo=(40, 30, 32), piel=PI, brazos=(26, 26), codos=(30, 30), boca=0.95 if math.sin(t * 4 + i * 0.8) > -0.2 else 0.3, falda=None, largo=False, pant=(90, 100, 140), borde=B)
        tp.text(330, 128, "MBUBE…", "arialblack", 30 + 2 * s, (255, 206, 90))
        tp.text(128, 330, "SUDÁFRICA", "arialblack", 23, TIZA)
    elif k == 1:
        r_ = P.tramo(t, TT, "e", 2.4, 3.0)
        tp.text(240, 122, "UYIMBUBE", "arialblack", 40, (255, 206, 90))
        tp.text(240, 156, "«SOS UN LEÓN»", "arialblack", 20, TIZA)
        x = 240
        tp.line([(x, 176), (x, 214)], 7, TIZA)
        tp.poly([(x - 13, 208), (x + 13, 208), (x, 226)], fill=TIZA)
        tp.text(330, 200, "¿QUÉ DICE?", "arialblack", 18, (255, 150, 130))
        if r_ > 0.35:
            tp.text(240, 254, "WIMOWEH", "arialblack", 46 + 2 * s, (120, 226, 170))
        leon(104, 312, 0.52, True)
        for i in range(3):
            tp.text(158 + i * 22, 322 - i * 11 + 2 * s, "Z", "arialblack", 18 + i * 5, (180, 210, 255))
        P.notas(tp, t, 270, 420, 300, 345, 4, (255, 206, 90), 0.8)
    else:
        tp.rect(66, 96, 262, 350, fill=(246, 240, 224), outline=TIZA, w=4, r=4)
        tp.text(164, 124, "AUTOR:", "arialblack", 22, (60, 60, 70))
        r_ = P.tramo(t, TT, "l", 1.8, 2.6)
        tp.text(164, 160, "SOLOMON", "arialblack", 27, (40, 130, 90) if r_ > 0.4 else (200, 194, 184))
        tp.text(164, 192, "LINDA", "arialblack", 27, (40, 130, 90) if r_ > 0.4 else (200, 194, 184))
        for i in range(4):
            tp.line([(88, 222 + i * 20), (240, 222 + i * 20)], 3, (190, 184, 170))
        tp.circle(206, 316, 23, fill=(214, 60, 60))
        tp.text(206, 316, "2006", "arialblack", 14, WHITE)
        for i, (x, h) in enumerate(((312, 0.98), (392, 0.94))):
            P.figura(tp, x, 352, h, ((220, 90, 130), (90, 150, 210))[i], pelo=(36, 28, 32), piel=PI, brazos=((40, 150), (150, 40))[i], codos=(10, 10), boca=0.9, borde=B, panio=((250, 206, 90), None)[i])


SPEC = P.spec(
    640, "pizarra", "reggae", ['VENDIÓ ESTE', 'ÉXITO POR DIEZ', 'CHELINES'], 'Solomon', 'diez chelines', '¿¡TAN POCO!?',
    fondos=[(None, 94), ('En Estados', 117), ('Linda murio', 107)],
    poses=[(None, 'señala'), ('diez chelines', 'susto'), ('Solomon', 'explica'), ('En Estados', 'susto'), ('El leon duerme', 'festeja'), ('Linda murio', 'explica'), ('arreglaron', 'festeja'), ('La cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Solomon', 'En Estados', 'SOLOMON LINDA,', '1939'), ('En Estados', 'Linda murio', 'MBUBE SE VOLVIÓ', 'WIMOWEH'), ('Linda murio', 'La cantaste', '2006: LA FAMILIA', 'LLEGÓ A UN ACUERDO')],
    preg=('La cantaste', '¿La cantaste', 'alguna vez?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'En Estados', 'l': 'Linda muri'})
