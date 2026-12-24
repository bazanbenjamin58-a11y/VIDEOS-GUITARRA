"""468 Cuándo NO hay que sacar la guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=468, nombre='Cuándo NO hay que sacar la guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡La Biblia avisa cuándo no conviene cantar! Proverbios veinticinco dice que cantarle a un corazón triste es como sacarle el abrigo a alguien en pleno frío. A veces, primero hay que escuchar y acompañar… ¡y después sacar la guitarra! ¿Qué canción te abrigó a vos?')


def dibujo(tp, w, h, t, ki):
    c = P.tramo(t, TT, "x", 3, 6, True) / 6
    b_ = c >= 0.5
    P.tit(tp, w, "¡ASÍ NO!" if not b_ else "¡ASÍ SÍ!", (210, 50, 50) if not b_ else (30, 140, 80))
    B = (26, 34, 60)
    tp.rect(28, 80, 452, 362, fill=(176, 206, 236) if not b_ else (255, 226, 176))
    if not b_:
        for i in range(18):
            u = (t * 0.35 + i * 0.137) % 1
            tp.circle(34 + (i * 71) % 412 + 9 * math.sin(u * 7 + i), 86 + 250 * u, 3.4, fill=WHITE)
        tp.poly([(28, 330)] + [(28 + i * 21.2, 328 - 7 * math.sin(i * 0.8)) for i in range(21)] + [(452, 362), (28, 362)], fill=(246, 250, 255))
        x = 116
        k = 3 * abs(math.sin(t * 8))
        P.monigote(tp, x, 354 - k, 1.24, (250, 170, 40), pelo=(120, 70, 40), brazos=(24, 40), boca=0.5 + 0.5 * abs(math.sin(t * 7)))
        guitar(tp, x + 2, 354 - k - 72, 0.27, 64, "criolla")
        tp.circle(x + 2, 354 - k - 70 + 5 * math.sin(t * 15), 7, fill=(240, 194, 156), outline=B, w=2)
        P.notas(tp, t * 1.4, 60, 220, 200, 104, 4, (230, 70, 40), 0.85)
        x = 340 + 2 * math.sin(t * 40)
        P.monigote(tp, x, 354, 1.2, (150, 190, 230), pelo=(60, 40, 32), piel=(206, 214, 236), brazos=(10, 10), pant=(70, 90, 140))
        y = 354 - 116 * 1.2
        for d in (-1, 1):
            L = [(x + d * 24, y + 40), (x + d * 34, y + 66), (x - d * 8, y + 60)]
            tp.line(L, 13, B)
            tp.line(L, 8, (206, 214, 236))
        tp.rect(x - 13, y - 1, x + 13, y + 16, fill=(206, 214, 236))
        tp.line([(x - 9 + i * 4.5, y + 9 + (3 if i % 2 else -2)) for i in range(5)], 3, B)
        for d in (-9, 9):
            tp.line([(x + d - 5, y - 9 + (3 if d < 0 else 0)), (x + d + 5, y - 9 + (0 if d < 0 else 3))], 3, B)
        u = (t * 0.7) % 1
        tp.poly(P.suave([(x + 12, y + 2 + 24 * u), (x + 8, y + 10 + 24 * u), (x + 12, y + 14 + 24 * u), (x + 16, y + 10 + 24 * u)]), fill=(70, 150, 230))
        for d in (-1, 1):
            for r in (40, 50):
                tp.arc(x, y + 40, r + 4, (150 if d < 0 else -30), (210 if d < 0 else 30), 3, WHITE)
        q = P.giro(424, 262 + 4 * math.sin(t * 2), 1, 14)
        tp.poly([q(-19, -28), q(-9, -34), q(9, -34), q(19, -28), q(25, 24), q(-25, 24)], fill=(200, 60, 60), outline=B, w=4)
        tp.line([q(0, -30), q(0, 22)], 3, B)
    else:
        tp.rect(28, 326, 452, 362, fill=(190, 130, 90))
        tp.rect(330, 120, 436, 330, fill=(170, 90, 70), outline=B, w=4)
        tp.poly([(350, 330), (350, 238), (383, 214), (416, 238), (416, 330)], fill=(60, 34, 34), outline=B, w=4)
        for i in range(3):
            q = t * 8 + i * 2
            tp.poly(P.suave([(368 + i * 15, 326), (360 + i * 15, 304), (369 + i * 15 + 4 * math.sin(q), 270 + (i % 2) * 14), (380 + i * 15, 304)]), fill=(255, 150, 40), outline=(230, 80, 30), w=3)
        tp.rect(82, 286, 296, 322, fill=(90, 130, 190), outline=B, w=5, r=12)
        tp.rect(76, 218, 302, 292, fill=(110, 150, 210), outline=B, w=5, r=16)
        for d in (96, 282):
            tp.line([(d, 322), (d, 340)], 9, B)
        r = 1.5 * math.sin(t * 2)
        for k, (x, ro, pe) in enumerate(((158, (250, 170, 40), (120, 70, 40)), (218, (200, 60, 60), (60, 40, 32)))):
            y = 196 + r + (4 if k else 0)
            tp.rect(x - 27, y + 20, x + 27, 296, fill=ro, outline=B, w=4, r=14)
            for d in (-12, 12):
                tp.line([(x + d, 290), (x + d, 338)], 17, B)
                tp.line([(x + d, 290), (x + d, 336)], 11, (60, 70, 110))
            tp.circle(x, y, 25, fill=(240, 194, 156), outline=B, w=4)
            tp.poly(P.suave([(x - 26, y - 2), (x - 20, y - 24), (x + 4, y - 30), (x + 24, y - 16), (x + 26, y), (x + 6, y - 12)]), fill=pe, outline=B, w=2)
            for d in (-8, 8):
                tp.arc(x + d, y + 2, 4.5, 200, 340, 3, B)
            tp.arc(x, y + 8, 7, 15, 165, 3, B)
        L = [(182, 238 + r), (216, 226 + r), (246, 246 + r)]
        tp.line(L, 17, B)
        tp.line(L, 11, (250, 170, 40))
        tp.circle(248, 248 + r, 9, fill=(240, 194, 156), outline=B, w=3)
        P.corazon(tp, 188, 134 - 5 * abs(math.sin(t * 3)), 15 + 2 * math.sin(t * 6), (230, 60, 80))
        guitar(tp, 60, 306, 0.27, 8, "criolla")
        P.notas(tp, t * 0.5, 44, 110, 190, 110, 2, (200, 110, 50), 0.6)


SPEC = P.spec(
    468, "azul", "blues", ['LA BIBLIA DICE', 'CUÁNDO NO HAY', 'QUE CANTAR'], 'Proverbios', 'avisa', '¡NO SIEMPRE!',
    fondos=[(None, 101), ('abrigo', 124), ('acompañar', 120)],
    poses=[(None, 'señala'), ('avisa', 'susto'), ('Proverbios', 'explica'), ('abrigo', 'explica'), ('acompañar', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Proverbios', 'abrigo', 'PROVERBIOS 25:20', 'CORAZÓN TRISTE'), ('abrigo', 'primero', 'COMO SACARLE', 'EL ABRIGO'), ('primero', 'Que cancion', 'PRIMERO ESCUCHAR,', 'DESPUÉS CANTAR')],
    preg=('Que cancion', '¿Qué canción', 'te abrigó?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'A veces'})
