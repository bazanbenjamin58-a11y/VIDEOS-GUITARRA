"""514 El primer cantante latino en el Madison."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=514, nombre='El primer cantante latino en el Madison', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡Un chico de Valentín Alsina fue el primer cantante latino en el Madison Square Garden! Era Sandro, el once de abril de mil novecientos setenta, en la sala Felt Forum. ¡Y el show salió por satélite! ¿Y cómo había empezado? Con una guitarra, imitando a Elvis. ¿Cuál es tu tema preferido de él?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("sat", "gui"), 1.8)
    B = (40, 26, 10)
    P.tit(tp, w, ("¡HOY, SANDRO!", "¡POR SATÉLITE!", "IMITABA A ELVIS")[k], AC, m=42)
    tp.rect(34, 82, 446, 360, fill=((30, 26, 66), (18, 20, 50), (74, 34, 60))[k])
    if k == 0:
        for i, (x, h) in enumerate(((36, 120), (84, 176), (354, 168), (402, 128))):
            tp.rect(x, 332 - h, x + 42, 332, fill=(50, 44, 100))
            for a in range(2):
                for b in range(h // 26 - 1):
                    tp.rect(x + 8 + a * 16, 340 - h + b * 26, x + 17 + a * 16, 352 - h + b * 26, fill=(255, 220, 120) if (i + a * 2 + b + int(t * 1.5)) % 4 else (80, 72, 130))
        tp.rect(34, 330, 446, 360, fill=(70, 64, 92))
        tp.poly([(150, 178), (330, 178), (356, 346), (124, 346)], fill=(255, 224, 140))
        tp.rect(92, 92, 388, 180, fill=(196, 34, 56), outline=B, w=5, r=8)
        tp.rect(106, 106, 374, 166, fill=(255, 250, 232), outline=B, w=3)
        tp.text(240, 120, "MADISON SQUARE GARDEN", "arialblack", 16, B)
        tp.text(240, 148, "SANDRO", "arialblack", 32, (196, 34, 56))
        for i in range(12):
            for y in (99, 173):
                tp.circle(108 + i * 24, y, 4.2, fill=(255, 240, 170) if (i + int(t * 6)) % 2 else (240, 150, 60))
    if k == 1:
        for i in range(22):
            tp.circle(40 + (i * 79) % 400, 90 + (i * 47) % 150, 1.6 + (i + int(t * 3)) % 3 * 0.6, fill=(230, 230, 255))
        tp.poly([(34, 360)] + [(34 + i * 10.3, 306 - 46 * math.sin(math.pi * i / 40)) for i in range(41)] + [(446, 360)], fill=(60, 130, 200), outline=B, w=4)
        tp.poly(P.suave([(150, 290), (196, 268), (230, 280), (214, 306), (240, 326), (226, 356), (190, 356), (180, 320), (152, 312)]), fill=(110, 180, 90))
        f = P.giro(240, 142 + 4 * math.sin(t * 2), 1, -14 + 4 * math.sin(t))
        for d in (-1, 1):
            tp.poly([f(d * 26, -15), f(d * 84, -15), f(d * 84, 15), f(d * 26, 15)], fill=(70, 120, 220), outline=B, w=4)
            for i in range(3):
                tp.line([f(d * (40 + i * 15), -14), f(d * (40 + i * 15), 14)], 3, (170, 200, 250))
        tp.poly([f(-24, -22), f(24, -22), f(24, 22), f(-24, 22)], fill=(220, 220, 230), outline=B, w=4)
        tp.poly(P.suave([f(-16, 24), f(16, 24), f(9, 38), f(-9, 38)]), fill=(250, 210, 90), outline=B, w=3)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            r = 34 + 74 * u
            tp.arc(240, 176, r, 52, 128, 5, AC)
        for i, x in enumerate((84, 240, 396)):
            y = 318 - (22 if i == 1 else 0)
            tp.rect(x - 32, y - 24, x + 32, y + 24, fill=(120, 72, 44), outline=B, w=4, r=6)
            tp.rect(x - 25, y - 18, x + 25, y + 18, fill=(196, 226, 240), outline=B, w=2, r=4)
            s = 2.5 * math.sin(t * 6)
            tp.rect(x - 6 + s, y - 4, x + 6 + s, y + 17, fill=(210, 30, 50))
            tp.circle(x + s, y - 9, 6, fill=(236, 190, 150))
            tp.ellipse(x - 7 + s, y - 17, x + 7 + s, y - 8, fill=(26, 20, 24))
    if k != 1:
        # Sandro
        s = math.sin(t * 6.4)
        x, y = 240 + 4 * s, 352
        z = 1.2 if k == 0 else 1.42
        bata = (210, 30, 50) if k == 0 else (60, 90, 190)
        if k == 2:
            for i in range(3):
                x0 = 110 + i * 130
                tp.poly([(x0 - 10, 82), (x0 + 10, 82), (x0 + 50, 360), (x0 - 50, 360)], fill=(104, 50, 80))
            tp.rect(34, 344, 446, 360, fill=(140, 86, 54))
        for d in (-1, 1):
            tp.line([(x + d * 11, y - 50 * z), (x + d * 22 - 12 * s, y - 26 * z), (x + d * 19, y - 3)], 21, B)
            tp.line([(x + d * 11, y - 50 * z), (x + d * 22 - 12 * s, y - 26 * z), (x + d * 19, y - 5)], 14, (34, 30, 44))
        tp.poly(P.suave([(x - 27 * z, y - 96 * z), (x + 27 * z, y - 96 * z), (x + 24 * z + 5 * s, y - 34 * z), (x - 24 * z + 5 * s, y - 34 * z)]), fill=bata, outline=B, w=5)
        tp.poly([(x - 11 * z, y - 98 * z), (x + 11 * z, y - 98 * z), (x, y - 66 * z)], fill=(236, 190, 150), outline=B, w=3)
        tp.circle(x, y - 118 * z, 21 * z, fill=(236, 190, 150), outline=B, w=4)
        tp.poly(P.suave([(x - 23 * z, y - 104 * z), (x - 25 * z, y - 130 * z), (x - 6 * z, y - 146 * z), (x + 20 * z, y - 140 * z), (x + 25 * z, y - 122 * z), (x + 23 * z, y - 104 * z), (x + 17 * z, y - 122 * z), (x - 4 * z, y - 128 * z), (x - 17 * z, y - 120 * z)]), fill=(24, 18, 24), outline=B, w=2)
        for d in (-1, 1):
            tp.circle(x + d * 7 * z, y - 117 * z, 2.6 * z, fill=B)
        a = 3 + 3 * abs(math.sin(t * 5))
        tp.ellipse(x - 5, y - 107 * z - a * 0.6, x + 5, y - 107 * z + a * 0.6, fill=(150, 40, 50))
        if k == 0:
            tp.line([(x + 24 * z, y - 88 * z), (x + 42 * z, y - 72 * z), (x + 17 * z, y - 96 * z)], 17, B)
            tp.line([(x + 24 * z, y - 88 * z), (x + 42 * z, y - 72 * z), (x + 18 * z, y - 95 * z)], 10, bata)
            tp.circle(x + 15 * z, y - 99 * z, 8, fill=(236, 190, 150), outline=B, w=3)
            tp.line([(x + 15 * z, y - 99 * z), (x + 8 * z, y - 105 * z)], 9, (70, 70, 80))
            tp.line([(x - 24 * z, y - 88 * z), (x - 48 * z, y - 104 * z - 6 * s), (x - 56 * z, y - 128 * z - 8 * s)], 17, B)
            tp.line([(x - 24 * z, y - 88 * z), (x - 48 * z, y - 104 * z - 6 * s), (x - 56 * z, y - 127 * z - 8 * s)], 10, bata)
            tp.circle(x - 57 * z, y - 131 * z - 8 * s, 8, fill=(236, 190, 150), outline=B, w=3)
            for i in range(4):
                u = (t * 0.6 + i * 0.25) % 1
                d = 1 if i % 2 else -1
                rx, ry = 240 + d * (176 - 96 * u), 340 - 210 * u * (1 - u) * 1.5
                tp.line([(rx, ry), (rx + d * 14, ry + 14)], 4, (60, 150, 80))
                tp.circle(rx, ry, 8, fill=(230, 40, 70), outline=B, w=2)
        else:
            guitar(tp, x + 6, y - 66 * z, 0.36, 66, "acustica")
            tp.line([(x - 26 * z, y - 88 * z), (x - 44 * z, y - 64 * z), (x - 8, y - 62 * z + 12 * s)], 18, B)
            tp.line([(x - 26 * z, y - 88 * z), (x - 44 * z, y - 64 * z), (x - 10, y - 62 * z + 12 * s)], 11, bata)
            tp.circle(x - 6, y - 62 * z + 12 * s, 9, fill=(236, 190, 150), outline=B, w=3)
            P.notas(tp, t, 60, 130, 300, 120, 3, AC, 0.9)
            P.notas(tp, t + 0.5, 360, 420, 300, 120, 3, AC, 0.9)


SPEC = P.spec(
    514, "oro", "pop", ['UN ARGENTINO,', 'EL PRIMERO EN', 'EL MADISON'], 'Era Sandro', 'Madison', '¡EL PRIMERO!',
    fondos=[(None, 147), ('satelite', 78), ('empezado', 96)],
    poses=[(None, 'señala'), ('Madison', 'susto'), ('Era Sandro', 'explica'), ('satelite', 'festeja'), ('empezado', 'explica'), ('preferido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era Sandro', 'el show', 'SANDRO, FELT FORUM,', '11 DE ABRIL DE 1970'), ('el show', 'empezado', 'TRANSMITIDO', 'POR SATÉLITE'), ('empezado', 'preferido', 'EMPEZÓ IMITANDO', 'A ELVIS')],
    preg=('preferido', '¿Cuál es tu', 'tema preferido?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'sat': 'satelite', 'gui': 'una guitarra'})
