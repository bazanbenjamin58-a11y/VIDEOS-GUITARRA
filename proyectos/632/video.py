"""632 La canción de la servilleta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=632, nombre='La canción de la servilleta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 74),
           texto='¡Esta canción nació en una servilleta, mirando un recital! Lori Lieberman, de unos veinte años, fue a escuchar a Don McLean, y sintió que le estaba cantando su propia vida. Anotó lo que sentía en una servilleta, y dos autores lo hicieron canción: Killing me softly. Roberta Flack la escuchó en un avión, ¡y la hizo número uno! ¿Qué canción cuenta tu vida?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "r"), 2.3)
    P.tit(tp, w, ("¡ESA SOY YO!", "EN UNA SERVILLETA", "¡SUBILE EL VOLUMEN!")[k], AC, m=44)
    s = math.sin(t * 2.2)
    B = (24, 14, 44)
    if k == 0:
        tp.poly([(150, 84), (196, 84), (250, 268), (90, 268)], fill=(70, 52, 110))
        tp.rect(66, 264, 278, 288, fill=(120, 84, 70), outline=B, w=4)
        P.figura(tp, 166, 268, 0.82, (90, 130, 200), pelo=(70, 46, 36), boca=0.8 if s > -0.3 else 0.3, falda=None, largo=False, pant=(60, 60, 90), guita="acustica", borde=B)
        P.figura(tp, 360, 356, 1.06, (230, 110, 170), pelo=(130, 80, 50), brazos=(60, 60), codos=(100, 100), boca=0.4, borde=B)
        for i in range(4):
            u = (t * 0.4 + i / 4) % 1
            P.nota(tp, 210 + 110 * u, 176 - 34 * math.sin(math.pi * u) + 26 * u, 0.8, (255, 214, 120))
        P.corazon(tp, 360, 122 + 5 * s, 15, (255, 100, 130))
        for i in range(5):
            tp.circle(52 + i * 48, 330, 18, fill=((90, 60, 50), (150, 110, 70), (60, 44, 50))[i % 3], outline=B, w=4)
    elif k == 1:
        z = P.giro(226, 214, 1, -7)
        tp.poly([z(-130, -112), z(130, -112), z(130, 112), z(-130, 112)], fill=(255, 252, 246), outline=(200, 190, 220), w=5)
        for i in range(12):
            for d in (-1, 1):
                tp.circle(*z(-121 + i * 22, d * 103), 2.6, fill=(220, 210, 236))
        n = P.tramo(t, TT, "a", 3.0, 3.4) * 4
        for i, (tx, z_) in enumerate((("CANTABA MI VIDA", 21), ("CON SUS PALABRAS", 20), ("Y YO, AHÍ,", 24), ("SIN RESPIRAR", 23))):
            if n > i:
                tp.text(*z(0, -72 + i * 44), tx, "arialblack", z_, (90, 60, 150))
        i = min(3, int(n))
        q = z(-90 + 180 * (n % 1 if n < 4 else 1), -52 + i * 44)
        r = P.giro(q[0], q[1], 1, -52)
        tp.poly([r(0, 0), r(16, -9), r(104, -9), r(104, 9), r(16, 9)], fill=(255, 190, 70), outline=B, w=4)
        tp.poly([r(0, 0), r(16, -9), r(16, 9)], fill=(250, 226, 190), outline=B, w=3)
        tp.circle(396, 318, 34, fill=(250, 246, 255), outline=(200, 190, 220), w=5)
        tp.circle(396, 318, 24, fill=(120, 74, 50))
        tp.arc(434, 318, 14, -80, 80, 7, (250, 246, 255))
    else:
        tp.rect(34, 82, 446, 360, fill=(214, 226, 240))
        for i, x in enumerate((92, 372)):
            tp.rect(x - 34, 104, x + 34, 196, fill=(120, 190, 240), outline=(150, 160, 190), w=8, r=30)
            for dx, r in ((-10, 9), (4, 13), (16, 9)):
                tp.circle(x + dx + 6 * math.sin(t + i), 158, r, fill=WHITE)
        tp.rect(136, 206, 330, 360, fill=(90, 70, 140), outline=B, w=6, r=22)
        P.figura(tp, 234, 352, 1.14, (240, 120, 80), pelo=(40, 28, 32), piel=(150, 98, 70), brazos=(20, 20), codos=(8, 8), boca=0.5, ojos=False, borde=B, gira=0.3 * s)
        for i in range(9):
            a = math.radians(180 + i * 22.5)
            tp.circle(234 + 37 * math.cos(a), 352 - 180 * 1.14 + 33 * math.sin(a), 15, fill=(40, 28, 32))
        for d in (-1, 1):
            tp.ellipse(234 + d * 36 - 10, 352 - 172 * 1.14 - 16, 234 + d * 36 + 10, 352 - 172 * 1.14 + 16, fill=(255, 206, 70), outline=B, w=4)
        tp.arc(234, 352 - 176 * 1.14, 46, 190, 350, 8, (255, 206, 70))
        tp.rect(34, 312, 446, 360, fill=(120, 96, 180))
        for x in (52, 184, 316):
            tp.rect(x, 296, x + 112, 360, fill=(120, 96, 180), outline=B, w=5, r=12)
        P.notas(tp, t, 280, 340, 110, 180, 3, (120, 70, 180), 0.9)
        P.notas(tp, t + 1, 130, 180, 110, 180, 3, (120, 70, 180), 0.9)


SPEC = P.spec(
    632, "violeta", "folk", ['NACIÓ EN UNA', 'SERVILLETA, EN', 'UN RECITAL'], 'Lori', 'servilleta', '¿¡EN SERIO!?',
    fondos=[(None, 102), ('Roberta', 78), ('numero uno', 91)],
    poses=[(None, 'señala'), ('servilleta', 'susto'), ('Lori', 'explica'), ('propia vida', 'susto'), ('dos autores', 'explica'), ('Roberta', 'explica'), ('numero uno', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Lori', 'dos autores', 'LORI LIEBERMAN,', '1971'), ('dos autores', 'Roberta', 'KILLING ME', 'SOFTLY'), ('Roberta', 'Que cancion', 'ROBERTA FLACK', 'LA OYÓ EN UN AVIÓN')],
    preg=('Que cancion', '¿Qué canción', 'cuenta tu vida?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'Anotó', 'r': 'Roberta'})
