"""404 La palanca que inventó un mecánico de motos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=404, nombre='La palanca que inventó un mecánico de motos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 64),
           texto='¡Esta palanca de guitarra la inventó un mecánico de motos! Paul Bigsby corría carreras y fabricaba sus propias piezas. Un día, Merle Travis le llevó un vibrato que desafinaba. En vez de arreglarlo, ¡hizo uno nuevo! Y adentro puso un resorte… ¡de moto! ¿Tu guitarra tiene palanca?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DE LA MOTO AL ROCK", AC, m=38)
    B, res = (20, 34, 40), (244, 124, 40)

    def resorte(x0, y0, x1, y1, a, n=6, g=6):
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        pts = [(x0 + ux * L * i / (n * 6) - uy * a * math.sin(i * math.pi / 3), y0 + uy * L * i / (n * 6) + ux * a * math.sin(i * math.pi / 3)) for i in range(n * 6 + 1)]
        tp.line(pts, g + 5, B)
        tp.line(pts, g, res)
    b = 2.4 * math.sin(t * 22)
    for i in range(5):
        x = 42 + (i * 46 - t * 170) % 190
        tp.line([(x, 344), (min(228, x + 24), 344)], 5, (170, 190, 190))
    for x in (78, 196):
        tp.circle(x, 300, 35, fill=(40, 48, 56), outline=B, w=4)
        tp.circle(x, 300, 23, fill=(230, 236, 238))
        for j in range(4):
            q = t * 12 + j * math.pi / 4
            tp.line([(x - 22 * math.cos(q), 300 - 22 * math.sin(q)), (x + 22 * math.cos(q), 300 + 22 * math.sin(q))], 3, (120, 130, 140))
        tp.circle(x, 300, 6, fill=B)
    tp.line([(196, 300), (174, 216 + b)], 9, (170, 178, 188))
    tp.line([(78, 300), (132, 290 + b), (160, 236 + b)], 8, (190, 50, 44))
    resorte(84, 288, 92, 236 + b, 8, 4, 5)
    tp.poly(P.suave([(112, 262 + b), (150, 256 + b), (160, 296 + b), (118, 300 + b)]), fill=(196, 202, 210), outline=B, w=4)
    tp.poly(P.suave([(118, 238 + b), (138, 216 + b), (172, 218 + b), (180, 240 + b), (150, 254 + b)]), fill=(214, 60, 50), outline=B, w=4)
    tp.poly(P.suave([(62, 232 + b), (84, 220 + b), (122, 230 + b), (116, 246 + b), (76, 246 + b)]), fill=(46, 40, 44), outline=B, w=4)
    tp.line([(172, 216 + b), (166, 192 + b), (142, 188 + b)], 7, B)
    tp.circle(186, 222 + b, 11, fill=(255, 236, 160), outline=B, w=3)
    for j in range(3):
        q = (t * 1.8 + j / 3) % 1
        tp.circle(50 - 6 * q + 0, 306 - 26 * q, 4 + 8 * q, fill=P.lerp3((160, 170, 176), (250, 250, 240), q))
    tp.text(138, 128, "RESORTE", "arialblack", 28, res)
    tp.line([(92, 150), (88, 214)], 5, res)
    tp.poly([(78, 206), (98, 206), (88, 224)], fill=res)
    tp.poly([(240, 150), (262, 136), (262, 144), (276, 144), (276, 156), (262, 156), (262, 164)][::-1], fill=(255, 253, 245))
    a = 9 * math.sin(t * 5)
    tp.poly(P.suave([(250, 116), (330, 92), (446, 92), (450, 230), (446, 356), (330, 352), (252, 330), (268, 224)]), fill=(232, 146, 58), outline=B, w=5)
    tp.poly([(344, 150), (430, 150), (424, 300), (350, 300)], fill=(206, 214, 222), outline=B, w=4)
    tp.poly([(362, 176), (412, 176), (408, 280), (366, 280)], fill=(232, 146, 58), outline=B, w=3)
    for j in range(6):
        y0 = 142 + j * 3.4
        tp.line([(262 + j * 2, 176 + j * 13), (352, 164 + j * 12)], 2.4, (250, 250, 250))
    tp.rect(338, 156, 356, 236, fill=(170, 178, 190), outline=B, w=4, r=8)
    resorte(388, 296, 388, 252 + a, 13, 4, 6)
    tp.poly([(376, 244 + a), (402, 244 + a), (402, 254 + a), (376, 254 + a)], fill=(170, 178, 190), outline=B, w=3)
    tp.line([(390, 246 + a), (352, 222 + a * 0.7), (300, 284 + a * 2.2)], 13, B)
    tp.line([(390, 246 + a), (352, 222 + a * 0.7), (300, 284 + a * 2.2)], 7, (226, 232, 240))
    tp.circle(300, 284 + a * 2.2, 11, fill=(250, 248, 240), outline=B, w=3)


SPEC = P.spec(
    404, "turquesa", "rock", ['LA INVENTÓ UN', 'MECÁNICO DE', '¡MOTOS!'], 'Paul', 'motos', '¡DE MOTOS!',
    fondos=[(None, 106), ('Merle', 96), ('vez', 80)],
    poses=[(None, 'señala'), ('motos', 'susto'), ('Paul', 'explica'), ('Merle', 'explica'), ('vez', 'festeja'), ('Tu guitarra', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Paul', 'Merle', 'PAUL BIGSBY CORRÍA', 'Y HACÍA SUS PIEZAS'), ('Merle', 'vez', 'MERLE TRAVIS:', 'ESTO DESAFINA'), ('vez', 'Tu guitarra', 'HIZO UNO NUEVO', 'CON RESORTE DE MOTO')],
    preg=('Tu guitarra', '¿La tuya', 'tiene palanca?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
