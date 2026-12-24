"""628 La canción que hizo de himno."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=628, nombre='La canción que hizo de himno', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='¡En estos Juegos Olímpicos no tenían el himno, y tocaron una canción de amor! Amberes, mil novecientos veinte. Gana un italiano, y a la banda nunca le llegó la partitura del himno de Italia. ¿Qué hicieron? ¡Tocaron O sole mio! Se la sabían de memoria. Cuentan que todo el estadio la cantó. ¿Qué canción pondrías vos de himno?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "o"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡ORO PARA ITALIA!", "¿¿Y EL HIMNO??", "¡O SOLE MIO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    tp.rect(44, 82, 446, 360, fill=(160, 214, 240))
    if k == 2:
        P.rayos(tp, 177, 134, 37, 49, 14, (255, 214, 90), t, 6)
        tp.circle(177, 134, 30, fill=(255, 206, 70), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(177 + d * 10, 129, 3.4, fill=B)
        tp.arc(177, 135, 12, 15, 165, 4, B)
        P.notas(tp, t, 232, 330, 128, 156, 4, (170, 50, 60), 0.75)
    for f_ in range(2):
        for i in range(12):
            x, y = 62 + i * 33.5 + (f_ % 2) * 8, 262 + f_ * 24 - (4 * abs(math.sin(t * 5 + i)) if k == 2 else 0)
            if x < 436:
                tp.circle(x, y, 12, fill=((244, 206, 170), (214, 160, 120))[(i + f_) % 2], outline=B, w=2.6)
                tp.poly(P.suave([(x - 12, y - 2), (x - 9, y - 13), (x + 9, y - 13), (x + 12, y - 2)]), fill=((70, 46, 36), (170, 120, 70), (40, 32, 36))[(i * 2 + f_) % 3])
                if k == 2:
                    tp.circle(x, y + 5, 3, fill=(170, 44, 54))
    tp.rect(44, 300, 446, 360, fill=(110, 180, 110))
    if k == 0:
        tp.rect(170, 312, 320, 358, fill=(250, 246, 236), outline=B, w=5, r=4)
        tp.text(245, 337, "1", "arialblack", 36, (210, 50, 50))
        P.figura(tp, 245, 314, 1.0, (70, 130, 210), pelo=(50, 36, 32), brazos=(150 + 6 * s, 150 - 6 * s), codos=(10, 10), boca=0.9, falda=None, largo=False, pant=(250, 246, 240), borde=B)
        tp.line([(232, 172), (245, 210), (258, 172)], 5, (230, 170, 60))
        tp.circle(245, 214, 12, fill=(255, 206, 70), outline=B, w=4)
        tp.line([(92, 330), (92, 110)], 6, B)
        o = 5 * s
        for i, c in enumerate(((60, 160, 90), (250, 250, 250), (220, 60, 60))):
            tp.poly([(95 + i * 22, 112 + o * i * 0.4), (117 + i * 22, 112 + o * (i + 1) * 0.4), (117 + i * 22, 156 + o * (i + 1) * 0.4), (95 + i * 22, 156 + o * i * 0.4)], fill=c)
    else:
        for i, x in enumerate((108, 245, 382)):
            P.figura(tp, x, 354, 0.86, (170, 50, 60), pelo=((60, 40, 34), (190, 186, 180), (90, 60, 40))[i], brazos=(((176, -145), None, (-145, 176))[i] if k == 2 else (62, 62)) if i != 1 else ((40 + 26 * abs(s), 40 + 26 * abs(s)) if k == 2 else (62, 62)), codos=((0, 0) if k == 2 else (80, 80)) if i != 1 else (30, 30) if k == 2 else (80, 80), boca=0.0 if k == 2 else -0.8, falda=None, largo=False, pant=(60, 60, 90), borde=B)
            yy = 354 - 200 * 0.86
            tp.rect(x - 22, yy - 14, x + 22, yy + 6, fill=(60, 60, 90), outline=B, w=3, r=4)
            tp.line([(x - 26, yy + 7), (x + 26, yy + 7)], 6, B)
            if k == 1:
                tp.text(x, 128 + 6 * math.sin(t * 3 + i), "?", "arialblack", 56, (210, 50, 50))
            elif i != 1:
                P.trompeta(tp, x + (-32 if i == 0 else 32), 354 - 156 * 0.86 - 56, 0.55, (255, 206, 70), B, 242 if i == 0 else -62)
            else:
                tp.circle(x, 318, 30, fill=(250, 240, 220), outline=B, w=5)
                tp.circle(x, 318, 22, outline=(210, 60, 60), w=4)


SPEC = P.spec(
    628, "rojo", "pop", ['PERDIERON', 'EL HIMNO EN', 'LAS OLIMPÍADAS'], 'Amberes', 'de amor', '¿¡Y EL HIMNO!?',
    fondos=[(None, 103), ('Que hicieron', 129), ('Cuentan que', 145)],
    poses=[(None, 'señala'), ('de amor', 'susto'), ('Amberes', 'explica'), ('nunca le', 'susto'), ('Que hicieron', 'explica'), ('Tocaron O', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Amberes', 'Que hicieron', 'AMBERES, 1920:', 'SIN PARTITURA'), ('Que hicieron', 'Cuentan que', '¡O SOLE MIO,', 'DE MEMORIA!'), ('Cuentan que', 'Que cancion', 'CANTÓ TODO', 'EL ESTADIO')],
    preg=('Que cancion', '¿Qué canción', 'pondrías?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'nunca le', 'o': 'Tocaron O'})
