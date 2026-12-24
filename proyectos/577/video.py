"""577 La música que nació frenando una polca."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=577, nombre='La música que nació frenando una polca', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¡La música más romántica de Paraguay nació en una banda de policías! José Asunción Flores era un chico pobre que lustraba zapatos, y aprendió música ahí. En mil novecientos veinticinco agarró una polca antigua y la frenó, hasta que empezó a sonar a nostalgia. ¡Era la guarania! Hoy es patrimonio de la humanidad. ¿Conocés alguna?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "g"), 2.3)
    B = (54, 20, 26)
    P.tit(tp, w, ("¡A LA BANDA!", "¡MÁS LENTO!", "ALMA PARAGUAYA")[k], AC, m=38)
    if k == 0:
        tp.rect(40, 82, 446, 360, fill=(250, 224, 170))
        tp.rect(40, 316, 446, 360, fill=(190, 130, 90))
        s = math.sin(t * 8)
        P.monigote(tp, 122, 350, 0.9, (150, 170, 120), pelo=(36, 28, 26), piel=(170, 116, 82), brazos=(50 + 12 * s, 40 - 12 * s), boca=0.6, borde=B)
        tp.rect(160, 318, 214, 350, fill=(160, 100, 60), outline=B, w=4, r=4)
        tp.poly(P.suave([(168, 316), (170, 288), (190, 288), (194, 300), (224, 306), (226, 318)]), fill=(40, 34, 40), outline=B, w=3)
        tp.line([(180 + 14 * s, 292), (196 + 14 * s, 286)], 10, (236, 90, 70))
        for i, x in enumerate((272, 332, 392)):
            y = 350 - 3 * abs(math.sin(t * 5 + i))
            P.figura(tp, x, y, 0.8, (50, 70, 120), pelo=(36, 28, 26), piel=(190, 136, 100), brazos=(20, 20), codos=(60, 60), falda=None, largo=False, pant=(50, 70, 120), borde=B, sombrero=None)
            tp.rect(x - 22, y - 172, x + 22, y - 152, fill=(50, 70, 120), outline=B, w=3, r=4)
            tp.rect(x - 25, y - 155, x + 25, y - 148, fill=B, r=2)
            tp.circle(x, y - 162, 4.6, fill=(255, 214, 90))
            P.trompeta(tp, x - 4, y - 96, 0.36, (255, 206, 90), B, -8)
        P.notas(tp, t, 250, 440, 180, 116, 5, (206, 60, 50), 0.9)
    elif k == 1:
        tp.rect(40, 82, 446, 360, fill=(250, 214, 150))
        q = min(1, max(0, (t - TT["p"] - 0.3) / 1.6)) if TT else min(1, (t % 2.3) / 1.6)
        an = -40 - 100 * q if False else 220 - 0 * q
        cx, cy, r = 150, 246, 92
        tp.circle(cx, cy, r, fill=WHITE, outline=B, w=7)
        for i in range(9):
            a = math.radians(150 + i * 30)
            tp.line([(cx + (r - 16) * math.cos(a), cy + (r - 16) * math.sin(a)), (cx + (r - 5) * math.cos(a), cy + (r - 5) * math.sin(a))], 5, (206, 50, 50) if i > 5 else B)
        a = math.radians(350 - 160 * q + 3 * math.sin(t * 14))
        tp.line([(cx, cy), (cx + (r - 24) * math.cos(a), cy + (r - 24) * math.sin(a))], 9, (206, 50, 50))
        tp.circle(cx, cy, 11, fill=B)
        tp.text(cx, cy + 50, "POLCA" if q < 0.6 else "GUARANIA", "arialblack", 21 if q < 0.6 else 17, B)
        am = 34
        fr = 0.10 - 0.066 * q
        pts = [(268 + i * 2, 178 + am * math.sin(i * fr * 2 + t * (12 - 9 * q))) for i in range(83)]
        tp.line(pts, 13, B)
        tp.line(pts, 7, (206, 50, 50))
        n = 6 - int(4 * q)
        for i in range(n):
            P.nota(tp, 280 + i * (150 / max(1, n)), 334 - 8 * abs(math.sin(t * (9 - 6 * q) + i)), 1.0 + 0.4 * q, B)
    else:
        tp.rect(40, 82, 446, 360, fill=(70, 60, 120))
        tp.circle(360, 150, 40, fill=(255, 240, 200))
        for i in range(16):
            tp.circle(50 + (i * 89) % 390, 90 + (i * 41) % 90, 1.8, fill=(240, 236, 255))
        tp.rect(40, 250, 446, 312, fill=(90, 110, 170))
        for i in range(6):
            x = 320 + 18 * math.sin(t * 2 + i)
            tp.line([(x, 258 + i * 9), (x + 60 - i * 4, 258 + i * 9)], 4, (255, 240, 200))
        tp.rect(40, 306, 446, 360, fill=(60, 90, 80))
        s = math.sin(t * 2.2)
        # arpa paraguaya
        z = P.giro(176, 344, 1.0, 0)
        tp.poly([z(-56, 0), z(56, 0), z(18, -168), z(-4, -168)], fill=(150, 90, 50), outline=B, w=5)
        tp.line(P.suave([z(-2, -172), z(-40, -196), z(-78, -178), z(-96, -190)]), 15, B)
        tp.line(P.suave([z(-2, -172), z(-40, -196), z(-78, -178), z(-96, -190)]), 8, (196, 126, 70))
        tp.line([z(-94, -190), z(-60, 0)], 12, B)
        tp.line([z(-94, -190), z(-60, 0)], 6, (196, 126, 70))
        for i in range(9):
            u = i / 8
            v_ = 1.8 * math.sin(t * 26 + i) if int(t * 5) % 9 == i else 0
            tp.line([z(-88 + 78 * u + v_, -184 + 8 * math.sin(math.pi * u * 2)), z(-46 + 56 * u, -10 - 90 * u)], 1.8, (255, 244, 210))
        P.figura(tp, 286, 350, 1.0, (250, 246, 236), pelo=(36, 28, 26), piel=(190, 136, 100), brazos=(70 + 6 * s, 30), codos=(16, 40), boca=0.4, falda=None, largo=False, pant=(40, 40, 60), faja=(206, 50, 50), borde=B)
        P.notas(tp, t * 0.6, 200, 430, 110, 220, 4, (255, 214, 130), 1.1)


SPEC = P.spec(
    577, "rojo", "vals", ['FRENÓ UNA POLCA', 'Y CREÓ LA MÚSICA', 'DE UN PAÍS'], 'Flores', 'policias', '¿¡POLICÍAS!?',
    fondos=[(None, 97), ('polca', 98), ('guarania', 127)],
    poses=[(None, 'señala'), ('policias', 'susto'), ('Flores', 'explica'), ('polca', 'explica'), ('guarania', 'festeja'), ('Conoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Flores', 'polca', 'JOSÉ ASUNCIÓN', 'FLORES'), ('polca', 'guarania', '1925: FRENÓ', 'UNA POLCA'), ('guarania', 'Conoces', 'LA GUARANIA,', 'DE PARAGUAY')],
    preg=('Conoces', '¿Conocés alguna', 'guarania?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'polca', 'g': 'guarania'})
