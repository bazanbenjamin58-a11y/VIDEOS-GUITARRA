"""562 La escena que casi sale sin música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=562, nombre='La escena que casi sale sin música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡La escena más famosa del cine de terror casi sale muda! Para la ducha de Psicosis, Alfred Hitchcock había pedido que no hubiera música. El compositor, Bernard Herrmann, no le hizo caso, y la escribió igual: puros violines, que suenan como gritos. El director la escuchó, ¡y le dio la razón! ¿Qué música te da miedo a vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "v"), 2.2)
    B = (40, 24, 28)
    P.tit(tp, w, ("ESCENA MUDA…", "«NO LE HAGO CASO»", "¡IIIK! ¡IIIK! ¡IIIK!")[k], AC, m=36)
    tp.rect(40, 82, 446, 360, fill=(196, 210, 214))
    for r in range(8):
        for i in range(11):
            x0, y0 = 42 + i * 37, 84 + r * 35
            tp.rect(x0, y0, min(444, x0 + 34), min(358, y0 + 32), fill=(222, 232, 234))
    if k < 2:
        tp.line([(50, 100), (436, 100)], 7, (120, 130, 140))
        for i in range(7):
            tp.circle(236 + i * 31, 100, 7, outline=(90, 100, 110), w=3)
        tp.line([(84, 100), (84, 130)], 7, (120, 130, 140))
        tp.poly([(62, 130), (106, 130), (118, 148), (50, 148)], fill=(150, 160, 170), outline=B, w=4)
        for i in range(6):
            for j in range(4):
                y = 156 + ((t * 260 + j * 50 + i * 23) % 196)
                tp.line([(56 + i * 11, y), (56 + i * 11, min(356, y + 17))], 3, (130, 190, 220))
        pts = [(226 + i * 10.5, 356 - 7 * (i % 2) ) for i in range(21)]
        cv = [(226, 106)] + [(226 + i * 10.5, 106) for i in range(21)] + pts[::-1]
        tp.poly(cv, fill=(246, 226, 180), outline=B, w=3)
        for i in range(1, 20, 2):
            dx = 4 * math.sin(t * 1.6 + i)
            tp.line([(226 + i * 10.5, 108), (226 + i * 10.5 + dx, 230), (226 + i * 10.5, 348)], 4, (226, 200, 150))
        if k == 0:
            z = P.giro(332, 226, 1, -6 + 2 * math.sin(t * 2))
            tp.poly([z(-92, -54), z(92, -54), z(92, 54), z(-92, 54)], fill=WHITE, outline=(206, 40, 44), w=7)
            tp.text(*z(0, -20), "SIN", "arialblack", 33, (206, 40, 44))
            tp.text(*z(0, 20), "MÚSICA", "arialblack", 33, (206, 40, 44))
        else:
            s = math.sin(t * 9)
            tp.rect(190, 300, 436, 318, fill=(130, 84, 56), outline=B, w=4)
            for x in (206, 420):
                tp.line([(x, 318), (x, 358)], 9, B)
            P.monigote(tp, 318, 298, 1.06, (60, 66, 84), pelo=(90, 76, 70), brazos=(20, 34), boca=0.0, borde=B)
            tp.rect(222, 270, 414, 302, fill=(252, 248, 236), outline=B, w=4)
            for i in range(4):
                tp.line([(230, 277 + i * 6), (406, 277 + i * 6)], 1.4, (150, 140, 130))
            n = int(t * 5) % 12
            for i in range(n):
                tp.circle(238 + i * 14, 278 + (i * 7) % 17, 3.6, fill=B)
            px = 240 + n * 14
            tp.line([(px, 284), (px + 20 + 3 * s, 252)], 5, (206, 40, 44))
    else:
        for i in range(12):
            a = i * math.pi / 6 + 0.13
            r1 = 128 + 12 * math.sin(t * 22 + i)
            x1, y1 = 243 + 1.2 * r1 * math.cos(a), 221 + r1 * math.sin(a)
            tp.poly([(243 + 60 * math.cos(a - 0.09), 221 + 60 * math.sin(a - 0.09)), (min(442, max(44, x1)), min(356, max(86, y1))), (243 + 60 * math.cos(a + 0.09), 221 + 60 * math.sin(a + 0.09))], fill=(214, 60, 60) if i % 2 else (60, 50, 60))
        c = (t * 2.6) % 1
        for x, y, an, e in ((128, 236, -24, 0.86), (243, 214, 0, 1.0), (358, 236, 24, 0.86)):
            z = P.giro(x, y + 3 * math.sin(t * 30), e, an)
            tp.poly(P.suave([z(-24, -46), z(-34, -24), z(-20, -2), z(-38, 26), z(-34, 56), z(0, 66), z(34, 56), z(38, 26), z(20, -2), z(34, -24), z(24, -46), z(0, -52)]), fill=(176, 88, 44), outline=B, w=5)
            tp.poly([z(-6, -48), z(6, -48), z(5, -118), z(-5, -118)], fill=(60, 40, 34), outline=B, w=3)
            tp.circle(*z(0, -122), 7, fill=(176, 88, 44), outline=B, w=3)
            for d in (-1, 1):
                tp.line([z(d * 14, 4), z(d * 16, 22)], 3.5, B)
            for i in range(4):
                tp.line([z(-4.5 + i * 3, 44), z(-3 + i * 2, -116)], 1.3, (250, 230, 200))
            q = -46 + 92 * c
            tp.line([z(-62 + q * 0.7, 26), z(62 + q * 0.7, 8)], 6.5, B)
            tp.line([z(-62 + q * 0.7, 26), z(62 + q * 0.7, 8)], 3, (246, 236, 210))


SPEC = P.spec(
    562, "rojo", "epica", ['ESTA ESCENA', 'DE TERROR CASI', 'SALE MUDA'], 'ducha', 'muda', '¡SIN MÚSICA!',
    fondos=[(None, 104), ('violines', 91), ('razon', 87)],
    poses=[(None, 'señala'), ('muda', 'susto'), ('ducha', 'explica'), ('caso', 'explica'), ('razon', 'festeja'), ('miedo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('ducha', 'El compositor', 'HITCHCOCK DIJO:', '«SIN MÚSICA»'), ('El compositor', 'El director', 'BERNARD HERRMANN', 'LA ESCRIBIÓ IGUAL'), ('El director', 'Que musica', 'SOLO CUERDAS,', 'AÑO 1960')],
    preg=('Que musica', '¿Qué música', 'te da miedo?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'compositor', 'v': 'violines'})
