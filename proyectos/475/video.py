"""475 La orquesta que tocaba detrás de una reja."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=475, nombre='La orquesta que tocaba detrás de una reja', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡La mejor orquesta de Venecia tocaba escondida detrás de una reja! Eran chicas criadas en un hogar para huérfanos, la Pietà. Su profe de violín era un cura pelirrojo: Antonio Vivaldi. Iba gente de toda Europa a escucharlas, ¡sin poder verles la cara! ¿Qué instrumento hubieras tocado vos ahí?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CONCIERTO SECRETO", AC, m=37)
    B = (24, 18, 14)
    tp.rect(34, 82, 446, 360, fill=(96, 64, 50))
    tp.rect(110, 92, 436, 262, fill=(40, 26, 30), outline=(214, 160, 70), w=7, r=6)
    tp.rect(116, 98, 430, 256, fill=P.lerp3((70, 44, 40), (96, 62, 46), 0.5 + 0.5 * math.sin(t * 2)))
    for k in range(4):
        x = 154 + k * 78
        y = 236 - 2 * abs(math.sin(t * 4 + k))
        ro = ((190, 60, 70), (190, 60, 70), (190, 60, 70), (190, 60, 70))[k]
        tp.poly(P.suave([(x - 20, y - 54), (x + 20, y - 54), (x + 29, y + 18), (x - 29, y + 18)], 4), fill=ro, outline=B, w=4)
        tp.poly([(x - 12, y - 54), (x + 12, y - 54), (x, y - 36)], fill=WHITE)
        tp.circle(x, y - 74, 20, fill=(240, 200, 166), outline=B, w=4)
        pe = ((60, 40, 30), (190, 130, 60), (40, 28, 26), (130, 80, 46))[k]
        tp.poly(P.suave([(x - 22, y - 66), (x - 21, y - 90), (x, y - 99), (x + 21, y - 90), (x + 22, y - 66), (x + 13, y - 82), (x - 11, y - 84)]), fill=pe, outline=B, w=2)
        tp.circle(x, y - 100, 9, fill=pe, outline=B, w=2)
        for d in (-7, 7):
            tp.arc(x + d, y - 74, 4, 200, 340, 3, B)
        tp.arc(x, y - 67, 6, 20, 160, 3, B)
        z = P.giro(x + 13, y - 46, 0.62, -58)
        tp.line([z(0, -14), z(0, -58)], 9, B)
        tp.poly(P.suave([z(-9, -20), z(-17, -8), z(-9, 4), z(-20, 20), z(0, 34), z(20, 20), z(9, 4), z(17, -8), z(9, -20)]), fill=(196, 110, 50), outline=B, w=3)
        q = 13 * math.sin(t * 6 + k * 0.4)
        a, b_ = z(-46 + q, 6), z(46 + q, -4)
        tp.line([a, b_], 4, (240, 226, 196))
        tp.circle(*a, 7, fill=(240, 200, 166), outline=B, w=2)
    for i in range(9):
        x = 116 + i * 39.2
        tp.line([(x, 98), (x, 256)], 6, (214, 160, 70))
        if i < 8:
            for y in (138, 216):
                tp.circle(x + 19.6, y, 11, outline=(214, 160, 70), w=4)
    for y in (138, 178, 216):
        tp.line([(116, y), (430, y)], 5, (214, 160, 70))
    tp.rect(34, 332, 446, 360, fill=(70, 44, 36))
    x, y = 74, 236
    a = 26 * math.sin(t * 4)
    tp.poly(P.suave([(x - 22, y + 24), (x + 22, y + 24), (x + 32, 354), (x - 36, 354)], 4), fill=(38, 34, 44), outline=B, w=4)
    tp.poly([(x - 9, y + 26), (x + 9, y + 26), (x + 6, y + 46), (x - 6, y + 46)], fill=WHITE, outline=B, w=2)
    tp.poly(P.suave([(x - 27, y + 18), (x - 30, y - 12), (x - 14, y - 32), (x + 14, y - 32), (x + 28, y - 12), (x + 26, y + 18), (x + 14, y + 6), (x - 14, y + 6)]), fill=(214, 84, 36), outline=B, w=3)
    tp.circle(x + 2, y, 20, fill=(244, 206, 174), outline=B, w=3)
    tp.poly(P.suave([(x - 20, y - 2), (x - 12, y - 22), (x + 12, y - 23), (x + 23, y - 6), (x + 4, y - 12)]), fill=(214, 84, 36))
    for d in (-4, 10):
        tp.circle(x + d, y, 2.8, fill=B)
    tp.arc(x + 4, y + 7, 6, 10, 160, 3, B)
    L = [(x + 18, y + 40), (x + 46, y + 44 - a * 0.4), (x + 62, y + 12 - a)]
    tp.line(L, 14, B)
    tp.line(L, 9, (38, 34, 44))
    tp.circle(*L[2], 8, fill=(244, 206, 174), outline=B, w=3)
    tp.line([L[2], (L[2][0] + 16, L[2][1] - 26)], 4, (250, 240, 214))
    for k in range(5):
        x = 176 + k * 58
        pl = ((230, 226, 220), (120, 80, 50), (230, 226, 220), (60, 40, 32), (200, 160, 90))[k]
        y = 336 - 2 * abs(math.sin(t * 3 + k))
        tp.poly([(x - 23, 358), (x - 18, y + 4), (x + 18, y + 4), (x + 23, 358)], fill=((70, 100, 160), (150, 70, 100), (90, 130, 90), (190, 130, 60), (110, 80, 150))[k], outline=B, w=3)
        tp.circle(x, y - 12, 18, fill=pl, outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 17, y - 8, 6, fill=pl, outline=B, w=2)
    P.notas(tp, t, 150, 420, 320, 268, 4, (255, 214, 110), 0.62)


SPEC = P.spec(
    475, "oro", "vals", ['LA MEJOR', 'ORQUESTA TOCABA', 'TRAS UNA REJA'], 'Eran', 'escondida', '¡ESCONDIDAS!',
    fondos=[(None, 108), ('Vivaldi', 91), ('Europa', 142)],
    poses=[(None, 'señala'), ('escondida', 'susto'), ('Eran', 'explica'), ('Vivaldi', 'explica'), ('Europa', 'festeja'), ('Que instrumento', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eran', 'profe', 'HOGAR DE LA PIETÀ,', 'VENECIA'), ('profe', 'Iba gente', 'VIVALDI, EL CURA', 'PELIRROJO'), ('Iba gente', 'Que instrumento', 'LAS ESCUCHABAN', 'SIN VERLAS')],
    preg=('Que instrumento', '¿Qué hubieras', 'tocado vos?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
