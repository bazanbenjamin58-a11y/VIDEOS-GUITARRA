"""497 La senda peatonal que es monumento."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=497, nombre='La senda peatonal que es monumento', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 65),
           texto='¡Esta senda peatonal está protegida como un monumento! Es la de Abbey Road, en Londres. En mil novecientos sesenta y nueve, un policía frenó el tránsito, el fotógrafo se subió a una escalera, ¡y cruzaron los Beatles! Fueron seis fotos, en diez minutos. Hoy no se puede tocar sin permiso. ¿Te sacarías la foto?')


def dibujo(tp, w, h, t, ki):
    B = (26, 34, 58)
    n = P.fase(t, TT, ("cruza", "seis"), 1.6)
    P.tit(tp, w, ("ALTO EL TRÁNSITO", "¡CRUCEN!", "6 FOTOS, 10 MINUTOS")[n], AC, m=38)
    tp.rect(34, 82, 446, 230, fill=(170, 214, 240))
    for x, r in ((78, 42), (132, 34), (396, 46), (344, 34)):
        tp.circle(x + 2 * math.sin(t * 1.4 + x), 140, r, fill=(96, 170, 104))
    tp.poly([(196, 230), (284, 230), (446, 360), (34, 360)], fill=(112, 116, 128))
    tp.poly([(34, 230), (196, 230), (34, 360)], fill=(176, 200, 150))
    tp.poly([(446, 230), (284, 230), (446, 360)], fill=(176, 200, 150))
    # auto frenado al fondo
    tp.rect(216, 190, 266, 222, fill=(236, 90, 70), outline=B, w=4, r=8)
    tp.rect(224, 178, 258, 198, fill=(200, 232, 250), outline=B, w=3, r=5)
    for x in (224, 258):
        tp.circle(x, 208, 5, fill=(255, 240, 150), outline=B, w=2)
    # la senda
    for i in range(9):
        x = 60 + i * 41
        tp.poly([(x, 306), (x + 25, 306), (x + 22, 338), (x - 6, 338)], fill=(250, 250, 252))
    # los cuatro, caminando
    cols = (((246, 246, 250), (110, 70, 40)), ((40, 44, 60), (40, 30, 26)), ((70, 80, 110), (60, 40, 30)), ((70, 110, 170), (90, 60, 40)))
    av = 0 if n == 0 else (min(1, (t - TT["cruza"]) / 2.6) if TT else (t % 1.6) / 1.6)
    if n == 2:
        av = 1
    for i, (ro, pe) in enumerate(cols):
        x = 84 + i * 80 + 0 - 0 * av
        ox = -330 * (1 - smooth(av))
        x = x + ox
        if x < 48:
            continue
        s = math.sin(t * 9 + i * 1.2) if n == 1 or n == 2 else 0
        y = 324
        for d in (-1, 1):
            tp.line([(x, y - 42), (x + d * (4 + 13 * abs(s)), y - 4)], 11, B)
            tp.line([(x, y - 42), (x + d * (4 + 13 * abs(s)), y - 5)], 7, ro)
        tp.poly([(x - 15, y - 88), (x + 15, y - 88), (x + 16, y - 36), (x - 16, y - 36)], fill=ro, outline=B, w=4)
        tp.line([(x, y - 80), (x + 16 * s, y - 46)], 8, B)
        tp.line([(x, y - 80), (x + 16 * s, y - 47)], 5, P.lerp3(ro, B, 0.15))
        tp.circle(x, y - 102, 15, fill=(240, 202, 170), outline=B, w=3)
        tp.poly(P.suave([(x - 17, y - 94), (x - 17, y - 110), (x, y - 120), (x + 17, y - 110), (x + 17, y - 94), (x + 9, y - 107), (x - 9, y - 107)]), fill=pe)
    # el policía frena
    if n == 0:
        P.monigote(tp, 330, 336, 0.95, (36, 48, 92), pelo=(36, 48, 92), brazos=(150 + 6 * math.sin(t * 5), 20), pant=(30, 36, 66))
        tp.poly(P.suave([(311, 238), (314, 218), (330, 208), (346, 218), (349, 238)]), fill=(36, 48, 92), outline=B, w=3)
        tp.circle(330, 226, 5, fill=(250, 210, 90))
        g = P.giro(140, 262, 1, 0)
        tp.line([g(-22, 60), g(-8, -30)], 6, (200, 140, 70))
        tp.line([g(22, 60), g(8, -30)], 6, (200, 140, 70))
        for q in range(4):
            tp.line([g(-20 + q * 3, 46 - q * 20), g(20 - q * 3, 46 - q * 20)], 5, (200, 140, 70))
    if n == 2:
        fl = (t * 1.7) % 1
        k = min(6, 1 + int((t - (TT["seis"] if TT else 3.2)) * 1.7)) if TT else 1 + int(t * 1.7) % 6
        if fl < 0.16 and k < 7:
            P.rayos(tp, 240, 128, 26, 60, 12, WHITE, t, 8)
        tp.rect(186, 98, 294, 156, fill=(40, 44, 60), outline=B, w=4, r=9)
        tp.text(240, 127, "%d / 6" % k, "arialblack", 33, (255, 220, 100))


SPEC = P.spec(
    497, "azul", "pop", ['ESTA SENDA ES', 'UN MONUMENTO', 'HISTÓRICO'], 'Abbey', 'protegida', '¡CLIC!',
    fondos=[(None, 147), ('policia', 106), ('cruzaron', 147)],
    poses=[(None, 'señala'), ('protegida', 'susto'), ('Abbey', 'explica'), ('policia', 'explica'), ('cruzaron', 'festeja'), ('sacarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Abbey', 'policia', 'ABBEY ROAD,', 'LONDRES'), ('policia', 'Fueron', '8 DE AGOSTO', 'DE 1969'), ('Fueron', 'sacarias', 'PROTEGIDA', 'DESDE 2010')],
    preg=('sacarias', '¿Te sacarías', 'la foto ahí?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'cruza': 'cruzaron', 'seis': 'seis fotos'})
