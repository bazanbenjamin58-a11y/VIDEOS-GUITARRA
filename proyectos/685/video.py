"""685 La actriz y el pianista que ayudaron a inventar el Bluetooth."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=685, nombre='La actriz y el pianista que ayudaron a inventar el Bluetooth', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 70),
           texto='¡Una estrella de Hollywood y un pianista patentaron una idea que hoy usa tu Bluetooth! Hedy Lamarr y George Antheil, mil novecientos cuarenta y dos. Querían torpedos que nadie pudiera interferir: la señal saltaba entre ochenta y ocho frecuencias, ¡como las teclas del piano!, con un rollo de pianola. La marina no los tomó en serio. ¿Tus auriculares tienen cable?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("q", "l"), 2.3)
    B = (24, 60, 66)
    P.tit(tp, w, ("LA IDEA SECRETA", "¡SALTA, SALTA!", "¿UN PIANO EN EL MAR?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def torpedo(x, y, e, c=(150, 164, 176)):
        a = t * 14
        for i in range(3):
            q = 20 * math.sin(a + i * 2.1) * e
            tp.poly([(x - 92 * e, y), (x - 106 * e, y - q - 4 * e), (x - 98 * e, y - q)], fill=(214, 170, 70), outline=B, w=3 * e)
        tp.poly([(x - 90 * e, y - 6 * e), (x - 100 * e, y - 26 * e), (x - 66 * e, y - 18 * e), (x - 66 * e, y + 18 * e), (x - 100 * e, y + 26 * e), (x - 90 * e, y + 6 * e)], fill=(220, 80, 60), outline=B, w=4 * e)
        tp.poly(P.suave([(x - 88 * e, y), (x - 70 * e, y - 21 * e), (x + 44 * e, y - 24 * e), (x + 78 * e, y - 13 * e), (x + 90 * e, y), (x + 78 * e, y + 13 * e), (x + 44 * e, y + 24 * e), (x - 70 * e, y + 21 * e)]), fill=c, outline=B, w=5 * e)
        tp.line([(x + 34 * e, y - 22 * e), (x + 34 * e, y + 22 * e)], 4 * e, B)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(250, 232, 200))
        tp.rect(44, 330, 446, 360, fill=(206, 160, 120))
        P.figura(tp, 118, 354, 1.0, (220, 60, 90), pelo=(40, 28, 30), brazos=(24, 64), codos=(40, 24), boca=0.7, falda="larga", largo=True, borde=B)
        tp.circle(118 - 21, 354 - 160, 4, fill=(255, 220, 110), outline=B, w=2)
        tp.circle(118 + 21, 354 - 160, 4, fill=(255, 220, 110), outline=B, w=2)
        P.figura(tp, 384, 354, 1.0, (60, 80, 120), pelo=(180, 140, 80), brazos=(64, 24), codos=(24, 40), boca=0.7, falda=None, largo=False, pant=(50, 60, 90), borde=B)
        tp.rect(176, 176, 326, 292, fill=(70, 130, 170), outline=B, w=6, r=6)
        for i in range(3):
            tp.line([(190, 204 + i * 32), (312, 204 + i * 32)], 1.6, (130, 180, 210))
        tp.poly(P.suave([(196, 232), (206, 222), (270, 221), (292, 232), (270, 243), (206, 242)]), outline=WHITE, w=4)
        for i in range(6):
            tp.line([(212 + i * 16, 222), (212 + i * 16, 242)], 2.4, WHITE)
        tp.poly([(196, 232), (186, 218), (186, 246)], outline=WHITE, w=4)
        tp.text(251, 194, "SECRETO", "arialblack", 16, WHITE)
        P.nota(tp, 214, 280, 0.62, WHITE)
        P.nota(tp, 286, 280, 0.62, WHITE)
        P.nota(tp, 251, 140 + 4 * s, 1.0, (0, 130, 140))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(30, 90, 120))
        n = int(t * 3.4)
        pos = [(i * 7 + (i * i) % 5 * 3) % 16 for i in range(n, n + 7)]
        for i in range(6):
            x0, x1 = 66 + i * 60, 66 + (i + 1) * 60
            y = 112 + (pos[i] % 8) * 15
            tp.line([(x0, y), (x0 + 48, y)], 11, (255, 220, 90))
            if i < 5:
                y2 = 112 + (pos[i + 1] % 8) * 15
                tp.line([(x0 + 50, y), (x1 - 2, y2)], 3, (150, 200, 210))
        P.teclado(tp, 60, 252, 430, 344, 16, [pos[5]], (255, 220, 90), B)
    else:
        tp.rect(44, 82, 446, 360, fill=(120, 190, 220))
        for i in range(9):
            tp.arc(62 + i * 46, 296 + 4 * math.sin(t * 3 + i), 24, 180, 360, 5, WHITE)
        tp.rect(44, 300, 446, 360, fill=(40, 110, 150))
        for x, c in ((126, (60, 80, 130)), (244, (60, 80, 130))):
            P.figura(tp, x, 372 - 14, 1.0, WHITE, pelo=(150, 140, 130), brazos=(30, 30), codos=(50, 50), boca=-0.5, falda=None, largo=False, pant=WHITE, borde=B)
            y = 358 - 180
            tp.ellipse(x - 34, y - 34, x + 34, y - 8, fill=WHITE, outline=B, w=5)
            tp.poly([(x - 24, y - 6), (x - 26, y - 18), (x + 26, y - 18), (x + 24, y - 6), (x, y)], fill=c, outline=B, w=4)
            tp.circle(x, y - 14, 5, fill=(255, 206, 70))
            for i in range(3):
                tp.circle(x, 358 - 118 + i * 17, 4, fill=(255, 206, 70), outline=B, w=2)
        x, y = 370, 330 + 4 * s
        torpedo(x - 6, y, 0.6)
        tp.poly([(334, y - 14), (334, y - 72), (352, y - 104), (392, y - 104), (404, y - 72), (404, y - 14)], fill=(110, 70, 50), outline=B, w=5)
        P.teclado(tp, 326, y - 64, 412, y - 40, 7, [int(t * 6) % 7], (255, 220, 90), B)
        P.nota(tp, 330, 190 + 5 * s, 0.9, (30, 90, 120))
        P.nota(tp, 420, 164 - 5 * s, 0.8, (30, 90, 120))


SPEC = P.spec(
    685, "turquesa", "lofi", ['UNA ACTRIZ Y', 'UN PIANISTA EN', 'TU BLUETOOTH'], 'Hedy', 'un pianista', '¿¡UN PIANISTA!?',
    fondos=[(None, 104), ('Querian', 127), ('La marina', 111)],
    poses=[(None, 'señala'), ('un pianista', 'susto'), ('Hedy', 'explica'), ('Querian', 'explica'), ('como las teclas', 'festeja'), ('La marina', 'susto'), ('Tus auri', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Hedy', 'Querian', 'LAMARR Y ANTHEIL,', 'AÑO 1942'), ('Querian', 'La marina', '88 FRECUENCIAS,', 'COMO LAS TECLAS'), ('La marina', 'Tus auri', 'LA MARINA', 'NO LES CREYÓ')],
    preg=('Tus auri', '¿Tus auriculares', 'tienen cable?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'q': 'Quer', 'l': 'La marina'})
