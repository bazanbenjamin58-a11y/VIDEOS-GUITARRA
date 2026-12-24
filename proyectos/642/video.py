"""642 Los pianos que caían del cielo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=642, nombre='Los pianos que caían del cielo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 70),
           texto='¡El ejército tiraba pianos desde los aviones! En la Segunda Guerra, Steinway hizo pianos especiales para los soldados: chicos, pintados de verde militar, con pegamento a prueba de agua y tratados contra los bichos. Los metían en una caja, les ponían paracaídas, ¡y al campamento! ¿Para qué? Para cantar un rato y olvidarse de la guerra. ¿Qué canción pedirías vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "c"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("PIANO MILITAR", "¡CUIDADO ABAJO!", "¡OTRA, OTRA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    VE, VO = (104, 124, 78), (80, 98, 60)

    def piano(x, y, e):
        tp.rect(x - 74 * e, y - 104 * e, x + 74 * e, y, fill=VE, outline=B, w=5 * e, r=4)
        tp.rect(x - 80 * e, y - 110 * e, x + 80 * e, y - 98 * e, fill=VO, outline=B, w=4 * e, r=3)
        tp.rect(x - 60 * e, y - 90 * e, x + 60 * e, y - 62 * e, outline=VO, w=4 * e)
        tp.rect(x - 82 * e, y - 54 * e, x + 82 * e, y - 34 * e, fill=VO, outline=B, w=4 * e)
        n = int(t * 5) % 12
        for i in range(12):
            tp.rect(x + (-72 + i * 12) * e, y - 50 * e, x + (-60 + i * 12) * e, y - 37 * e, fill=(255, 214, 90) if i == n else WHITE, outline=B, w=2 * e)
        tp.poly([(x + (6 if i % 2 else 14) * e * math.sin(i * math.pi / 5), y - 76 * e - (6 if i % 2 else 14) * e * math.cos(i * math.pi / 5)) for i in range(10)], fill=WHITE)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(226, 232, 206))
        tp.rect(28, 326, 452, 360, fill=(180, 170, 130))
        piano(172, 340, 1.45)
        tp.poly([(368, 102), (347, 152), (389, 152)], fill=(90, 170, 230), outline=B, w=5)
        tp.circle(368, 160, 23, fill=(90, 170, 230), outline=B, w=5)
        tp.poly([(368, 110), (350, 156), (386, 156)], fill=(90, 170, 230))
        tp.line([(330, 120), (406, 186)], 9, (214, 50, 50))
        x, y = 368, 258
        for d in (-1, 1):
            for i in range(3):
                tp.line([(x + d * 14, y - 10 + i * 12), (x + d * 34, y - 18 + i * 16 + 3 * s)], 4, B)
        tp.ellipse(x - 20, y - 18, x + 20, y + 28, fill=(150, 100, 60), outline=B, w=4)
        tp.circle(x, y - 22, 12, fill=(120, 76, 46), outline=B, w=4)
        tp.line([(330, 224), (406, 292)], 9, (214, 50, 50))
        tp.text(368, 316, "¡NI AGUA NI", "arialblack", 15, B)
        tp.text(368, 336, "BICHOS!", "arialblack", 15, B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(150, 206, 236))
        for x, y in ((90, 300), (400, 236), (300, 110)):
            for dx, r in ((-22, 13), (0, 19), (22, 13)):
                tp.circle(x + dx, y, r, fill=(232, 244, 250))
        o = 60 + 330 * ((t * 0.16) % 1)
        x, y = 74 + (o - 60) * 0.0, 116
        tp.poly(P.suave([(40, 118), (52, 104), (110, 100), (152, 108), (156, 118), (110, 130), (54, 130)]), fill=VE, outline=B, w=4)
        tp.poly([(84, 114), (118, 114), (106, 150), (82, 150)], fill=VO, outline=B, w=4)
        tp.poly([(38, 114), (32, 90), (48, 90), (60, 106)], fill=VO, outline=B, w=4)
        q = 9 * math.sin(t * 1.6)
        for x, y0, e in ((254 + q, 128, 1.0), (112 - q, 210, 0.66)):
            y = y0 + 6 * math.sin(t * 1.3 + e)
            tp.poly([(x - 82 * e, y + 38 * e)] + [(x + 82 * e * math.cos(math.pi + i * math.pi / 14), y + 38 * e + 60 * e * math.sin(math.pi + i * math.pi / 14)) for i in range(15)], fill=(250, 246, 230), outline=B, w=5 * e)
            for i in range(5):
                tp.circle(x + (-65.6 + i * 32.8) * e, y + 38 * e, 16.4 * e, fill=(150, 206, 236))
            for i in (-82, -33, 33, 82):
                tp.line([(x + i * e, y + 36 * e), (x + i * 0.4 * e, y + 104 * e)], 3 * e, B)
            tp.rect(x - 42 * e, y + 102 * e, x + 42 * e, y + 164 * e, fill=(206, 156, 96), outline=B, w=5 * e)
            tp.line([(x - 40 * e, y + 104 * e), (x + 40 * e, y + 162 * e)], 4 * e, (160, 110, 60))
            tp.line([(x + 40 * e, y + 104 * e), (x - 40 * e, y + 162 * e)], 4 * e, (160, 110, 60))
            P.nota(tp, x - 3 * e, y + 142 * e, 0.8 * e, B)
        tp.rect(28, 334, 452, 360, fill=(130, 170, 90))
        for i, x in enumerate((336, 388)):
            P.monigote(tp, x, 356, 0.6, VE, pelo=(80, 60, 40), brazos=(140, 140), boca=0.9, borde=B)
    else:
        tp.rect(28, 82, 452, 360, fill=(40, 60, 90))
        for i in range(12):
            tp.circle(44 + (i * 83) % 400, 94 + (i * 47) % 80, 2.2, fill=WHITE)
        tp.poly([(28, 330), (28, 214), (92, 158), (156, 330)], fill=(90, 110, 76), outline=B, w=4)
        tp.poly([(74, 330), (92, 200), (112, 330)], fill=(50, 66, 50))
        tp.rect(28, 326, 452, 360, fill=(100, 110, 70))
        piano(262, 342, 1.0)
        for i, (x, c) in enumerate(((142, (120, 80, 50)), (356, (60, 44, 40)), (408, (190, 140, 80)))):
            P.figura(tp, x, 354, 0.9, VE, pelo=c, brazos=((26, 74), (74, 26), (70, 20))[i], codos=(20, 20), boca=0.95 if math.sin(t * 5 + i) > -0.3 else 0.4, falda=None, largo=False, pant=VO, borde=B, piel=((244, 206, 170), (150, 98, 70), (244, 206, 170))[i])
        P.notas(tp, t, 190, 340, 118, 210, 5, (255, 220, 120), 1.0)


SPEC = P.spec(
    642, "verde", "pop", ['TIRABAN PIANOS', 'DESDE LOS', 'AVIONES'], 'En la Segunda', 'los aviones', '¿¡PIANOS!?',
    fondos=[(None, 109), ('Los metian', 149), ('Para que', 124)],
    poses=[(None, 'señala'), ('los aviones', 'susto'), ('En la Segunda', 'explica'), ('bichos', 'susto'), ('Los metian', 'explica'), ('campamento', 'festeja'), ('Para cantar', 'explica'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En la Segunda', 'Los metian', 'STEINWAY LOS HIZO', 'VERDE MILITAR'), ('Los metian', 'Para que', 'CAJA, PARACAÍDAS', '¡Y ABAJO!'), ('Para que', 'Que cancion', 'PARA CANTAR', 'UN RATO')],
    preg=('Que cancion', '¿Qué canción', 'pedirías?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'Los met', 'c': 'Para qu'})
