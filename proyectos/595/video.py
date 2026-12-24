"""595 Lo repitió 26 veces por falta de letra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=595, nombre='Lo repitió 26 veces por falta de letra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto="¡Repitió lo mismo veintiséis veces porque no tenía letra! Bill Withers trabajaba en una fábrica de piezas para aviones. En Ain't No Sunshine cantó I know, I know, de relleno, hasta escribir algo mejor. Pero en el estudio los músicos le dijeron: ¡dejalo así! Y quedó como la parte más famosa. ¿Vos los contaste?")


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "d"), 2.3)
    B = (34, 24, 10)
    s = math.sin(t * 2)
    if k == 1:
        n = min(26, 1 + int((t - TT["r"] + 0.2) * 9)) if TT else 1 + int((t % 2.3) * 11)
        P.tit(tp, w, "I KNOW × %d" % min(26, n), AC, m=44)
        tp.rect(34, 82, 446, 360, fill=(250, 238, 206), outline=B, w=4)
        tp.text(240, 104, "ACÁ VA LA LETRA (DESPUÉS)", "arialblack", 16, (190, 60, 40))
        for i in range(26):
            x, y = 80 + (i % 6) * 64, 142 + (i // 6) * 44
            if i < n:
                e = 1.25 if i == n - 1 and n < 26 else 1
                tp.text(x, y, "I know", "arialblack", 15 * e, (70, 50, 120) if i % 2 else B)
            else:
                tp.line([(x - 24, y + 8), (x + 24, y + 8)], 2.4, (200, 180, 140))
        return
    P.tit(tp, w, ("DE DÍA, LA FÁBRICA", "", "¡DEJALO ASÍ!")[k], AC, m=42)
    tp.rect(34, 82, 446, 360, fill=(110, 130, 150) if k == 0 else (110, 60, 50))
    if k == 0:
        for i in range(5):
            tp.line([(34 + i * 103, 82), (34 + i * 103, 322)], 5, (96, 114, 134))
        tp.poly([(232, 170), (400, 146), (438, 176), (438, 214), (400, 234), (232, 216), (200, 194)], fill=(230, 236, 244), outline=B, w=5)
        tp.poly([(300, 192), (356, 192), (300, 262), (262, 262)], fill=(180, 190, 206), outline=B, w=4)
        tp.poly([(222, 178), (196, 128), (232, 128), (262, 168)], fill=(220, 90, 60), outline=B, w=4)
        for i in range(4):
            tp.circle(310 + i * 26, 178 - i * 3, 8, fill=(110, 160, 210), outline=B, w=2.6)
        tp.rect(34, 320, 446, 360, fill=(84, 90, 104))
        ma = P.figura(tp, 122, 350, 1.04, (60, 100, 160), pelo=(30, 24, 24), piel=(124, 80, 56), brazos=(24, 104 + 12 * math.sin(t * 6)), codos=(20, 14), boca=0.3, falda=None, largo=False, pant=(60, 100, 160), sombrero=(240, 190, 60), borde=B)
        hx, hy = ma[1]
        z = P.giro(hx, hy, 1, 50 + 12 * math.sin(t * 6))
        tp.line([z(0, 12), z(0, -40)], 13, B)
        tp.line([z(0, 12), z(0, -40)], 7, (200, 206, 218))
        tp.arc(*z(0, -50), 12, 300, 240, 7, B)
        P.notas(tp, t * 0.6, 160, 200, 110, 170, 2, (255, 226, 130), 0.8)
    else:
        for i in range(9):
            for j in range(3):
                tp.poly([(56 + i * 46, 96 + j * 44), (78 + i * 46, 96 + j * 44), (67 + i * 46, 116 + j * 44)], fill=(130, 74, 60))
        tp.rect(34, 320, 446, 360, fill=(150, 96, 62))
        P.figura(tp, 136, 352, 1.04, (230, 190, 110), pelo=(30, 24, 24), piel=(124, 80, 56), guita="acustica", boca=0.8, falda=None, largo=False, pant=(80, 70, 90), borde=B)
        tp.line([(196, 352), (196, 196)], 7, B)
        tp.line([(196, 198), (176, 186)], 8, B)
        tp.circle(172, 184, 11, fill=(70, 70, 84), outline=B, w=3)
        for j, x in enumerate((304, 356, 410)):
            P.monigote(tp, x, 352, 0.98, ((80, 120, 110), (150, 80, 110), (90, 100, 160))[j], pelo=(30, 24, 26), piel=((124, 80, 56), (240, 200, 166), (150, 100, 70))[j], brazos=(24, 150) if j != 1 else (150, 150), boca=0.9, borde=B)
        z = P.giro(346, 148, 1 + 0.03 * s, -4)
        tp.poly([z(-92, -34), z(92, -34), z(92, 30), z(20, 30), z(0, 52), z(-14, 30), z(-92, 30)], fill=(255, 246, 220), outline=B, w=4)
        tp.text(*z(0, -2), "¡NO TOQUES NADA!", "arialblack", 14.5, (190, 50, 40))


SPEC = P.spec(
    595, "oro", "blues", ['26 VECES', 'PORQUE NO TENÍA', 'LETRA'], 'Withers', 'letra', '¡I KNOW!',
    fondos=[(None, 87), ('fabrica', 109), ('estudio', 87)],
    poses=[(None, 'señala'), ('letra', 'susto'), ('Withers', 'explica'), ('relleno', 'explica'), ('dejalo asi', 'festeja'), ('Vos los', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Withers', 'relleno', 'BILL WITHERS,', 'OBRERO EN 1971'), ('relleno', 'dejalo asi', 'I KNOW, I KNOW…', 'ERA RELLENO'), ('dejalo asi', 'Vos los', '¡NO LE CAMBIES', 'NADA!')],
    preg=('Vos los', '¿Los contaste', 'alguna vez?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'relleno', 'd': 'dejalo asi'})
