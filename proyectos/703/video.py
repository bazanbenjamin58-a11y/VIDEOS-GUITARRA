"""703 Cuatro notas que daban miedo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=703, nombre='Cuatro notas que daban miedo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 78),
           texto='¡Este jueguito te aceleraba el corazón con cuatro notas! Space Invaders, Japón, mil novecientos setenta y ocho. Se lo considera el primer videojuego con música de fondo sin parar: cuatro notas graves que bajan y se repiten. El creador quería que sonara como un latido. Y a medida que los marcianos se acercaban, ¡más rápido iba! ¿A cuál jugabas vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "m"), 2.3)
    B = (24, 40, 20)
    L = (150, 255, 90)
    P.tit(tp, w, ("INSERTE FICHA", "TUN, TUN, TUN, TUN", "¡AAAAH!")[k], AC, m=46)
    A1 = ("..#....#..", "...#..#...", "..######..", ".##.##.##.", "##########", "#.######.#", "#.#....#.#", "..##..##..")
    A2 = (".#......#.", "#..#..#..#", "#.######.#", "####..####", "##########", ".########.", "..#....#..", ".#......#.")

    def bicho(x, y, p, c, f=0):
        m = (A1, A2)[f]
        for j, r in enumerate(m):
            i = 0
            while i < 10:
                if r[i] == "#":
                    e = i
                    while e < 10 and r[e] == "#":
                        e += 1
                    if not (j == 3 and 0):
                        tp.rect(x + (i - 5) * p, y + (j - 4) * p, x + (e - 5) * p, y + (j - 3) * p, fill=c)
                    i = e
                else:
                    i += 1

    def nave(x, y, p, c):
        tp.rect(x - p, y - 5 * p, x + p, y - 3 * p, fill=c)
        tp.rect(x - 5 * p, y - 3 * p, x + 5 * p, y - 1.6 * p, fill=c)
        tp.rect(x - 7 * p, y - 1.6 * p, x + 7 * p, y + 1.6 * p, fill=c)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 24, 70))
        for i in range(26):
            tp.circle(40 + (i * 157.3 + (i * i * 31.7) % 97) % 400, 88 + (i * 71.9) % 262, 2.4, fill=WHITE)
        tp.poly([(150, 356), (150, 128), (174, 96), (306, 96), (330, 128), (330, 356)], fill=(60, 70, 160), outline=(20, 14, 40), w=7)
        tp.rect(168, 100, 312, 126, fill=(255, 220, 90), outline=(20, 14, 40), w=5)
        tp.text(240, 114, "MARCIANOS", "arialblack", 18, (120, 30, 60))
        tp.rect(170, 138, 310, 244, fill=(10, 14, 20), outline=(20, 14, 40), w=6, r=8)
        g = int(t * 2) % 2
        for j in range(2):
            for i in range(4):
                bicho(194 + i * 31 + (4 if g else -4), 164 + j * 30, 2.4, (L, (90, 230, 255))[j], g)
        nave(240 + 40 * math.sin(t * 1.4), 232, 2.4, (255, 120, 90))
        tp.poly([(150, 276), (330, 276), (346, 306), (134, 306)], fill=(90, 100, 200), outline=(20, 14, 40), w=6)
        q = 9 * math.sin(t * 5)
        tp.line([(196, 288), (196 + q, 258)], 7, (20, 14, 40))
        tp.circle(196 + q, 256, 10, fill=(230, 60, 70), outline=(20, 14, 40), w=4)
        for i in range(2):
            tp.circle(262 + i * 30, 291, 9, fill=((255, 220, 90), (90, 230, 120))[i], outline=(20, 14, 40), w=4)
        tp.rect(222, 322, 258, 346, fill=(30, 30, 50), outline=(200, 210, 226), w=4)
        u = (t * 0.7) % 1
        if u < 0.8:
            tp.ellipse(240 - 15 + 90 * (1 - u / 0.8), 318 - 15 - 40 * math.sin(u / 0.8 * 3.14), 240 + 15 + 90 * (1 - u / 0.8), 318 + 15 - 40 * math.sin(u / 0.8 * 3.14), fill=(255, 220, 90), outline=(20, 14, 40), w=4)
        for x, c, e in ((82, (230, 90, 90), 0), (400, (90, 200, 220), 1)):
            bicho(x, 180 + 14 * math.sin(t * 2 + e), 7, c, (g + e) % 2)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(20, 26, 40))
        u = (t * 1.7) % 4
        on = int(u)
        for i in range(4):
            x, y = 92 + i * 60, 150 + i * 40
            a = i == on
            c = L if a else (70, 110, 60)
            tp.rect(x - 24, y - 15, x + 24, y + 15, fill=c)
            tp.text(x, y + 1, "TUN", "arialblack", 19, B if a else (20, 26, 40))
            if i < 3:
                for j in range(3):
                    tp.rect(x + 30 + j * 9, y + 6 + j * 9, x + 36 + j * 9, y + 12 + j * 9, fill=(90, 120, 90))
        r = 1 + 0.16 * max(0, 1 - (u % 1) * 3)
        C = (".##..##.", "########", "########", "########", ".######.", "..####..", "...##...")
        p = 13 * r
        for j, f in enumerate(C):
            for i, c in enumerate(f):
                if c == "#":
                    tp.rect(362 + (i - 4) * p, 168 + (j - 3.5) * p, 362 + (i - 3) * p + 1, 168 + (j - 2.5) * p + 1, fill=(255, 170, 180) if (i, j) in ((1, 1), (2, 1), (1, 2)) else (240, 60, 80))
        pts = [(48, 338)]
        for i in range(4):
            x = 78 + i * 92
            pts += [(x, 338), (x + 12, 322 if i != on else 304), (x + 24, 352), (x + 36, 338)]
        tp.line(pts + [(436, 338)], 6, (240, 60, 80))
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 26, 40))
        c = (t * 0.24) % 1
        g = int(t * (3 + 9 * c)) % 2
        y0 = 118 + 74 * c
        for j in range(3):
            for i in range(6):
                if (i * 7 + j * 5) % 18 < 18 - int(9 * c):
                    bicho(92 + i * 58 + (9 if g else -9), y0 + j * 40, 3.8, (L, (90, 230, 255), (255, 140, 200))[j], g)
        x = 240 + 90 * math.sin(t * 4)
        nave(x, 340, 5, (255, 120, 90))
        tp.line([(x, 306 - (t * 260) % 60), (x, 290 - (t * 260) % 60)], 5, WHITE)
        tp.circle(x - 13, 339, 4, fill=WHITE)
        tp.circle(x + 13, 339, 4, fill=WHITE)


SPEC = P.spec(
    703, "lima", "rock", ['CUATRO NOTAS', 'TE ACELERABAN', 'EL CORAZÓN'], 'Space', 'cuatro notas', '¡TUN, TUN!',
    fondos=[(None, 99), ('Se lo cons', 128), ('Y a medida', 125)],
    poses=[(None, 'señala'), ('cuatro notas', 'susto'), ('Space', 'explica'), ('Se lo cons', 'explica'), ('El creador', 'explica'), ('como un latido', 'festeja'), ('Y a medida', 'susto'), ('A cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Space', 'cuatro notas graves', 'SPACE INVADERS,', 'JAPÓN, 1978'), ('cuatro notas graves', 'Y a medida', 'COMO LOS LATIDOS', 'DE UN CORAZÓN'), ('Y a medida', 'A cual', 'MÁS CERCA,', 'MÁS RÁPIDO')],
    preg=('A cual', '¿A cuál jugabas', 'vos?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'cuatro notas graves', 'm': 'Y a medida'})
