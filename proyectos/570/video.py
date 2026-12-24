"""570 La canción más alegre se toca en los entierros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=570, nombre='La canción más alegre se toca en los entierros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Una de las canciones más alegres del jazz se toca en los entierros! En Nueva Orleans, la banda acompaña el cajón hasta el cementerio, despacito y triste. Pero a la vuelta, la misma canción explota: trompetas, paraguas y todo el barrio bailando, para celebrar esa vida. Es When the Saints. ¿Vos llorarías, o bailarías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("v", "v"), 2.6) and 1
    B = (24, 16, 32)
    P.tit(tp, w, "¡LA VUELTA!" if k else "LA IDA…", AC, m=44)
    tp.rect(34, 82, 446, 360, fill=(250, 160, 90) if k else (74, 78, 110))
    if k:
        P.rayos(tp, 240, 190, 70, 98, 16, (255, 206, 110), t * 0.6, 12)
    for x, h, col, c2 in ((34, 150, (230, 110, 120), (96, 92, 124)), (136, 130, (110, 190, 190), (88, 88, 118)), (240, 156, (250, 214, 120), (100, 96, 128)), (346, 136, (170, 130, 210), (90, 90, 120))):
        tp.rect(x, 300 - h, x + 100, 306, fill=col if k else c2, outline=B, w=3)
        tp.rect(x + 4, 300 - h + 52, x + 96, 300 - h + 60, fill=B)
        for i in range(9):
            tp.line([(x + 8 + i * 10.6, 300 - h + 36), (x + 8 + i * 10.6, 300 - h + 52)], 2.5, B)
        tp.line([(x + 4, 300 - h + 36), (x + 96, 300 - h + 36)], 4, B)
        for d in (18, 62):
            tp.rect(x + d, 300 - h + 10, x + d + 20, 300 - h + 50, fill=(255, 236, 170) if k else (60, 60, 86), outline=B, w=3)
    tp.rect(34, 300, 446, 360, fill=(140, 96, 96) if k else (62, 62, 84))
    v_ = 9 if k else 2.6
    if not k:
        dx = 12 * math.sin(t * 0.8)
        y = 296 + 2 * math.sin(t * v_)
        tp.poly([(146 + dx, y - 40), (262 + dx, y - 40), (274 + dx, y - 22), (262 + dx, y), (146 + dx, y), (134 + dx, y - 22)], fill=(120, 74, 50), outline=B, w=5)
        tp.line([(140 + dx, y - 22), (268 + dx, y - 22)], 3, (170, 116, 80))
        for i in range(4):
            x = 162 + i * 28 + dx
            for q in range(5):
                tp.circle(x + 6 * math.cos(q * 1.257), y - 46 + 6 * math.sin(q * 1.257), 5, fill=(240, 236, 246))
            tp.circle(x, y - 46, 3.4, fill=(250, 210, 90))
        for i, x in enumerate((96, 146, 256, 304)):
            P.monigote(tp, x + dx, 354 - 2 * abs(math.sin(t * v_ + i)), 0.72, (34, 32, 46), pelo=(28, 24, 26), piel=((110, 72, 52), (150, 104, 76))[i % 2], brazos=(26, 26), boca=-0.8, borde=B)
        P.trompeta(tp, 366 + dx * 0.4, 288, 0.62, (206, 180, 110), B, 14)
        P.monigote(tp, 340 + dx * 0.4, 354, 0.78, (34, 32, 46), pelo=(28, 24, 26), piel=(110, 72, 52), brazos=(60, 66), boca=0.0, borde=B)
        u = (t * 0.25) % 1
        P.nota(tp, 404, 250 - 70 * u, 0.9, (170, 170, 210))
        P.nota(tp, 380, 214 - 60 * ((u + 0.5) % 1), 0.8, (170, 170, 210))
    else:
        for i, (x, ro, pi_) in enumerate(((78, (250, 220, 90), (110, 72, 52)), (160, (110, 210, 190), (240, 200, 166)), (242, (240, 90, 110), (90, 60, 46)), (324, (250, 250, 250), (150, 104, 76)), (404, (150, 120, 230), (110, 72, 52)))):
            s = math.sin(t * v_ + i * 1.3)
            y = 354 - 14 * abs(s)
            P.figura(tp, x + 6 * s, y, 0.72, ro, pelo=(30, 24, 26), piel=pi_, brazos=(120 + 20 * s, 60) if i % 2 else (60, 128 + 18 * s), codos=(16, 20), boca=0.9, falda="corta" if i in (0, 4) else None, largo=i in (0, 4), pant=(50, 50, 80), gira=6 * s, borde=B)
            if i in (0, 2, 4):
                ux, uy = x + 40 + 6 * s, y - 128
                if ux > 412:
                    ux = 404
                tp.line([(ux, uy - 34), (ux - 6, uy + 14)], 5, B)
                cs = [(ux - 34 + j * 13.6, uy - 24 - 22 * math.sin(math.pi * j / 5)) for j in range(6)]
                tp.poly(cs + [(ux + 34, uy - 18), (ux - 34, uy - 18)], fill=((240, 90, 110), (255, 226, 110), (250, 250, 250))[i // 2], outline=B, w=4)
        P.trompeta(tp, 196, 262 + 5 * math.sin(t * v_), 0.6, (255, 206, 90), B, -10)
        P.notas(tp, t * 1.6, 60, 420, 124, 200, 6, WHITE, 0.9)


SPEC = P.spec(
    570, "violeta", "blues", ['LA CANCIÓN MÁS', 'ALEGRE SE TOCA', 'EN ENTIERROS'], 'Orleans', 'entierros', '¿¡ENTIERROS!?',
    fondos=[(None, 98), ('a la vuelta', 161), ('When', 116)],
    poses=[(None, 'señala'), ('entierros', 'susto'), ('Orleans', 'explica'), ('cementerio', 'explica'), ('a la vuelta', 'festeja'), ('llorarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Orleans', 'a la vuelta', 'IDA AL CEMENTERIO:', 'LENTO Y TRISTE'), ('a la vuelta', 'When', 'LA VUELTA:', '¡PURA FIESTA!'), ('When', 'Vos llorarias', 'WHEN THE SAINTS,', 'NUEVA ORLEANS')],
    preg=('Vos llorarias', '¿Llorarías', 'o bailarías?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'v': 'a la vuelta'})
