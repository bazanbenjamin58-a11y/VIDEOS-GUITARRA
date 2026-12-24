"""597 La playlist para viajar de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=597, nombre='La playlist para viajar de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 74),
           texto='¡La Biblia trae una lista de canciones para viajar! Son quince salmos seguidos, del ciento veinte al ciento treinta y cuatro. Arriba dicen: cántico gradual, o sea, de las subidas. Según la tradición, los cantaban los peregrinos mientras subían a Jerusalén. Uno arranca así: alzaré mis ojos a los montes. ¿Qué suena en tus viajes?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "z"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("15 CANCIONES", "¡PARA ARRIBA!", "SALMO 121")[k], AC, m=50)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(120, 200, 200))
        P.rayos(tp, 245, 222, 112, 134, 18, (170, 226, 222), t, 9)
        tp.rect(158, 90, 332, 356, fill=(40, 46, 60), outline=B, w=5, r=22)
        tp.rect(168, 104, 322, 342, fill=(250, 248, 240), r=8)
        tp.rect(168, 104, 322, 140, fill=(0, 150, 150), r=8)
        tp.text(245, 122, "PARA EL CAMINO", "arialblack", 13.5, WHITE)
        a = int(t * 2.2) % 15
        ini = max(0, min(10, a - 2))
        for i in range(5):
            n = ini + i
            y = 162 + i * 39
            es = n == a
            tp.rect(174, y - 16, 316, y + 16, fill=(255, 226, 140) if es else (232, 240, 238), r=6)
            if es:
                for j in range(3):
                    h = 5 + 8 * abs(math.sin(t * 8 + j))
                    tp.line([(184 + j * 7, y + 9), (184 + j * 7, y + 9 - h)], 4.5, (0, 130, 130))
            else:
                tp.poly([(184, y - 8), (184, y + 8), (197, y)], fill=(130, 160, 160))
            tp.text(258, y, "SALMO %d" % (120 + n), "arialblack", 16, B)
        for d in (-1, 1):
            tp.arc(245, 236, 118, 200 if d < 0 else 320, 220 if d < 0 else 340, 6, (0, 150, 150))
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 220, 160) if k == 1 else (180, 214, 240))
        if k == 1:
            tp.circle(120, 134, 34, fill=(255, 240, 200))
            tp.poly([(44, 330), (150, 290), (270, 224), (330, 176), (446, 176), (446, 360), (44, 360)], fill=(200, 160, 104), outline=B, w=4)
            tp.rect(338, 132, 446, 178, fill=(244, 216, 160), outline=B, w=4)
            for i in range(5):
                tp.rect(338 + i * 24, 120, 350 + i * 24, 134, fill=(244, 216, 160), outline=B, w=3)
            tp.rect(376, 100, 416, 134, fill=(250, 230, 184), outline=B, w=4)
            tp.poly([(370, 102), (396, 84), (422, 102)], fill=(224, 176, 84), outline=B, w=3)
            tp.rect(384, 148, 408, 178, fill=(110, 80, 60), outline=B, w=3)
            for i in range(9):
                u = i / 9
                x = 64 + 270 * u
                tp.line([(x, 352 - 150 * u ** 1.3), (x + 24, 350 - 150 * u ** 1.3)], 5, (170, 130, 80))
            for i in range(4):
                u = (i / 4 + t * 0.05) % 1
                x = 84 + 226 * u
                y = 340 - 128 * u ** 1.35 - 3 * abs(math.sin(t * 6 + i))
                e = 0.74 - 0.26 * u
                P.monigote(tp, x, y, e, ((70, 110, 170), (190, 90, 60), (110, 140, 80), (150, 90, 150))[i], pelo=((60, 40, 30), (40, 30, 30), (130, 90, 50), (80, 50, 40))[i], brazos=(40, 140), boca=0.9, borde=B)
            P.notas(tp, t * 0.5, 70, 300, 124, 220, 4, (0, 130, 130), 0.9)
        else:
            tp.poly([(44, 300), (120, 176), (176, 236), (262, 118), (330, 210), (386, 156), (446, 250), (446, 360), (44, 360)], fill=(130, 156, 176), outline=B, w=4)
            for x, y in ((120, 176), (262, 118), (386, 156)):
                tp.poly([(x, y), (x - 18, y + 28), (x - 6, y + 22), (x + 4, y + 32), (x + 18, y + 26)], fill=WHITE, outline=B, w=3)
            tp.poly([(44, 316), (240, 290), (446, 316), (446, 360), (44, 360)], fill=(150, 180, 110), outline=B, w=4)
            P.figura(tp, 160, 352, 0.92, (190, 90, 60), pelo=(60, 40, 30), brazos=(130 + 6 * s, 130 - 6 * s), codos=(14, 14), boca=0.8, falda="larga", largo=False, faja=(240, 210, 130), barba=(60, 40, 30), borde=B)
            tp.line([(236, 352), (220, 230)], 9, B)
            tp.line([(236, 352), (220, 230)], 4, (190, 130, 70))
            P.notas(tp, t * 0.5, 250, 420, 250, 340, 4, (20, 90, 110), 1.0)


SPEC = P.spec(
    597, "turquesa", "folk", ['LA PLAYLIST', 'DE VIAJE DE', 'LA BIBLIA'], 'quince', 'viajar', '¿¡PLAYLIST!?',
    fondos=[(None, 106), ('peregrinos', 164), ('alzare', 94)],
    poses=[(None, 'señala'), ('viajar', 'susto'), ('quince', 'explica'), ('peregrinos', 'festeja'), ('alzare', 'explica'), ('Que suena', 'señala')],
    dibujo=dibujo,
    tarjetas=[('quince', 'tradicion', '15 SALMOS:', 'DEL 120 AL 134'), ('tradicion', 'Uno arranca', 'CANTABAN SUBIENDO', 'A JERUSALÉN'), ('Uno arranca', 'Que suena', '«ALZARÉ MIS OJOS', 'A LOS MONTES»')],
    preg=('Que suena', '¿Qué suena en', 'tus viajes?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'tradicion', 'z': 'uno arranca'})
