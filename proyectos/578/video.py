"""578 La trompeta de Star Wars, en su primer día."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=578, nombre='La trompeta de Star Wars, en su primer día', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡La trompeta de Star Wars la grabó un hombre en su primer día de trabajo! Maurice Murphy acababa de entrar a la Orquesta Sinfónica de Londres. Y lo primero que tuvo que tocar fue esa entrada, con notas altísimas. John Williams contó que fue lo primero que le escuchó. ¡Y quedó para siempre! ¿Cómo fue tu primer día de trabajo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "e"), 2.6) and 1
    B = (10, 16, 30)
    P.tit(tp, w, "¡Y SALIÓ REDONDO!" if k else "HOLA, SOY NUEVO…", AC, m=36)
    tp.rect(34, 82, 446, 360, fill=(14, 18, 44))
    for i in range(46):
        v_ = 0.4 + (i % 5) * 0.22
        a = i * 2.399
        r = ((t * 46 * v_ + i * 29) % 240) + 8 if k else 30 + (i * 47) % 200
        x, y = 240 + r * 1.2 * math.cos(a), 214 + r * 0.8 * math.sin(a)
        if 40 < x < 440 and 88 < y < 354:
            if k:
                q = 1 + r * 0.05
                tp.line([(x, y), (min(444, max(36, x + q * 1.2 * math.cos(a))), min(358, max(84, y + q * 0.8 * math.sin(a))))], 2.4, (230, 240, 255))
            else:
                tp.circle(x, y, 1.5 + abs(math.sin(t * 2 + i)), fill=(220, 230, 255))
    if not k:
        tp.rect(34, 316, 446, 360, fill=(110, 74, 56), outline=B, w=4)
        for i, x in enumerate((262, 330, 398)):
            tp.rect(x - 22, 268, x + 22, 326, fill=(120, 40, 50), outline=B, w=3, r=5)
            P.monigote(tp, x, 340, 0.84, (30, 32, 44), pelo=((200, 200, 206), (90, 60, 44), (160, 120, 70))[i], brazos=(26, 26), boca=0.2, borde=B)
            tp.poly([(x - 6, 264), (x + 6, 264), (x, 280)], fill=WHITE)
            tp.circle(x + 7 * math.sin(t * 0.9 + i) - 4, 226, 0.1, fill=B)
        s = math.sin(t * 7)
        P.figura(tp, 120, 348, 1.04, (30, 32, 44), pelo=(110, 74, 46), brazos=(118 + 10 * s, 26), codos=(20, 40), boca=0.5, falda=None, largo=False, pant=(30, 32, 44), borde=B)
        tp.poly([(114, 214), (126, 214), (120, 236)], fill=WHITE)
        for d in (-1, 1):
            tp.poly([(120, 216), (120 + d * 13, 209), (120 + d * 13, 223)], fill=(206, 40, 50), outline=B, w=2)
        tp.rect(136, 236, 172, 256, fill=WHITE, outline=B, w=3, r=3)
        tp.text(154, 246, "NUEVO", "arialblack", 9, (206, 40, 50))
        P.trompeta(tp, 196, 334, 0.42, (255, 206, 90), B, 0)
        for i in range(2):
            u = (t * 1.1 + i * 0.5) % 1
            tp.ellipse(152 + 10 * u - 4, 158 + 26 * u, 152 + 10 * u + 4, 170 + 26 * u, fill=(120, 200, 250), outline=B, w=2)
    else:
        s = math.sin(t * 5)
        P.figura(tp, 118, 356, 1.06, (44, 48, 70), pelo=(110, 74, 46), brazos=(-115, 98), codos=(-5, 70), falda=None, largo=False, pant=(44, 48, 70), borde=B)
        P.trompeta(tp, 226, 172 + 2 * s, 0.86, (255, 214, 90), B, -7)
        for i in range(4):
            u = (t * 0.9 + i / 4) % 1
            tp.arc(340, 158, 24 + 66 * u, -44, 30, 7 - 4 * u, P.lerp3((255, 226, 110), (14, 18, 44), u * 0.8))
        n = int(t * 3) % 5
        for i in range(5):
            on = i <= n
            P.nota(tp, 216 + i * 46, 346 - i * 12 - (6 if i == n else 0), 0.95, (255, 226, 110) if on else (70, 80, 130))
        tp.rect(46, 92, 176, 124, fill=(255, 226, 110), outline=B, w=4, r=8)
        tp.text(111, 108, "5/3/1977", "arialblack", 20, B)


SPEC = P.spec(
    578, "cian", "epica", ['STAR WARS: LO', 'GRABÓ EN SU', 'PRIMER DÍA'], 'Maurice', 'trabajo', '¡PRIMER DÍA!',
    fondos=[(None, 78), ('Londres', 91), ('Williams', 87)],
    poses=[(None, 'señala'), ('trabajo', 'susto'), ('Maurice', 'explica'), ('altisimas', 'explica'), ('Y quedo', 'festeja'), ('Como fue', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Maurice', 'altisimas', 'MAURICE MURPHY,', 'TROMPETISTA'), ('altisimas', 'Y quedo', 'LO PRIMERO QUE', 'OYÓ WILLIAMS'), ('Y quedo', 'Como fue', 'AÑO 1977:', '¡PARA SIEMPRE!')],
    preg=('Como fue', '¿Cómo fue tu', 'primer día?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'altisimas'})
