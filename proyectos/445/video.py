"""445 La argentina que llevó la guitarra a Moscú."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=445, nombre='La argentina que llevó la guitarra a Moscú', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 62),
           texto='¡Una argentina hizo sonar la guitarra en la Unión Soviética! María Luisa Anido nació en Morón, y empezó a tocar de chica. A los dieciocho ya hacía dúo con Miguel Llobet, un maestro español. En una época con casi todos guitarristas hombres, ¡ella recorrió el mundo! ¿La conocías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DE MORÓN A MOSCÚ", AC, m=36)
    B = (58, 32, 18)
    tp.rect(40, 82, 440, 254, fill=(160, 200, 226))
    for i in range(12):
        u = (t * 0.2 + i * 0.149) % 1
        tp.circle(50 + (i * 73) % 384 + 7 * math.sin(u * 8 + i), 88 + 160 * u, 3, fill=WHITE)
    def cup(x, y, s, c1, c2):
        tp.rect(x - 15 * s, y, x + 15 * s, 254, fill=(236, 206, 160), outline=B, w=3)
        tp.rect(x - 6 * s, y + 22 * s, x + 6 * s, y + 44 * s, fill=(110, 70, 50), outline=B, w=2, r=5)
        P_ = P.suave([(x - 13 * s, y), (x - 25 * s, y - 20 * s), (x - 12 * s, y - 42 * s), (x, y - 62 * s), (x + 12 * s, y - 42 * s), (x + 25 * s, y - 20 * s), (x + 13 * s, y)], 5)
        tp.poly(P_, fill=c1, outline=B, w=3)
        for d in (-12, 0, 12):
            tp.line([(x + d * s, y - 4), (x + d * 1.3 * s, y - 24 * s), (x + d * 0.5 * s, y - 42 * s)], 4 * s, c2)
        tp.line([(x, y - 60 * s), (x, y - 76 * s)], 4, (230, 180, 60))
        tp.circle(x, y - 78 * s, 4 * s, fill=(230, 180, 60))
    for d in ((292, 206, 0.76, (60, 150, 110), (240, 220, 120)), (412, 206, 0.76, (210, 110, 40), (90, 60, 140)), (322, 190, 0.94, (70, 120, 200), WHITE), (384, 190, 0.94, (200, 50, 60), WHITE), (353, 188, 1.12, (230, 170, 60), (180, 60, 40))):
        cup(*d)
    tp.rect(40, 250, 440, 356, fill=(240, 246, 250), outline=None)
    tp.poly(P.suave([(40, 262), (130, 250), (250, 262), (360, 252), (440, 262)])[:33] + [(440, 356), (40, 356)], fill=(250, 252, 255))
    x, y = 142, 200 + 1.5 * math.sin(t * 3)
    tp.rect(x - 34, 306, x + 40, 326, fill=(130, 82, 46), outline=B, w=4, r=4)
    for d in (-28, 34):
        tp.line([(x + d, 326), (x + d, 352)], 6, B)
    tp.poly(P.suave([(x - 26, 250), (x - 34, 300), (x - 30, 344), (x + 52, 344), (x + 50, 300), (x + 24, 250)], 5), fill=(120, 40, 70), outline=B, w=4)
    tp.rect(x - 24, 226, x + 24, 286, fill=(120, 40, 70), outline=B, w=4, r=12)
    tp.poly(P.suave([(x - 27, y + 6), (x - 28, y - 22), (x, y - 36), (x + 28, y - 22), (x + 27, y + 6), (x, y + 16)]), fill=(70, 44, 32), outline=B, w=3)
    tp.circle(x, y, 21, fill=(240, 204, 172), outline=B, w=3)
    tp.poly([(x - 21, y - 4), (x - 14, y - 20), (x + 6, y - 22), (x + 21, y - 6), (x + 2, y - 10)], fill=(70, 44, 32))
    for d in (-7, 8):
        tp.arc(x + d, y + 2, 4, 200, 340, 3, B)
    tp.arc(x, y + 7, 6, 20, 160, 3, (190, 50, 70))
    guitar(tp, x + 6, 286, 0.36, 64, "criolla")
    m = 6 * math.sin(t * 9)
    tp.line([(x - 18, 238), (x - 34, 266), (x + 4, 280 + m)], 13, B)
    tp.line([(x - 18, 238), (x - 34, 266), (x + 4, 280 + m)], 8, (120, 40, 70))
    tp.circle(x + 6, 280 + m, 8, fill=(240, 204, 172), outline=B, w=3)
    tp.line([(x + 20, 238), (x + 58, 262), (x + 96, 246)], 13, B)
    tp.line([(x + 20, 238), (x + 58, 262), (x + 96, 246)], 8, (120, 40, 70))
    tp.circle(x + 98 + m * 0.6, 245, 8, fill=(240, 204, 172), outline=B, w=3)
    P.notas(tp, t, 182, 270, 220, 104, 4, AC, 0.8)
    tp.rect(262, 300, 432, 344, fill=(255, 248, 226), outline=B, w=4, r=8)
    tp.text(347, 322, "1907 – 1996", "arialblack", 23, B)


SPEC = P.spec(
    445, "lacre", "vals", ['LA ARGENTINA QUE', 'CONQUISTÓ MOSCÚ', 'CON SU GUITARRA'], 'Moron', 'Union', '¡EN MOSCÚ!',
    fondos=[(None, 101), ('Llobet', 91), ('epoca', 97)],
    poses=[(None, 'señala'), ('Union', 'susto'), ('Moron', 'explica'), ('Llobet', 'explica'), ('epoca', 'festeja'), ('La conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Moron', 'Llobet', 'MARÍA LUISA ANIDO,', 'NACIDA EN 1907'), ('Llobet', 'epoca', 'A LOS 18, DÚO CON', 'MIGUEL LLOBET'), ('epoca', 'La conocias', 'CONCIERTOS POR', 'TODO EL MUNDO')],
    preg=('La conocias', '¿La', 'conocías?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
