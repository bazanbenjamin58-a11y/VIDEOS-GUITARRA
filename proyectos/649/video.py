"""649 Por qué el Mambo es número cinco."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=649, nombre='Por qué el Mambo es número cinco', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 74),
           texto='¿Por qué el Mambo es número cinco? Pérez Prado componía tantos mambos, que cuentan que se quedó sin nombres, ¡y los empezó a numerar! El cinco lo grabó en mil novecientos cuarenta y nueve, pura orquesta, sin letra. Cincuenta años después, el alemán Lou Bega le sumó una lista de nombres, ¡y explotó en todo el mundo! ¿Qué nombre agregarías vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("o", "l"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("SIN NOMBRES…", "¡MAMBO!", "¡FALTA EL TUYO!")[k], AC, m=46)
    s = math.sin(t * 2.6)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 184))
        tp.rect(44, 330, 446, 360, fill=(206, 150, 104))
        tp.rect(66, 98, 262, 346, fill=(255, 252, 240), outline=B, w=5, r=4)
        n = 1 + int((t * 1.3) % 6)
        for i in range(5):
            y = 124 + i * 48
            tp.line([(80, y + 18), (248, y + 18)], 2, (170, 206, 214))
            if i < n:
                tp.text(164, y, "MAMBO Nº %d" % (i + 1), "arialblack", 21 if i < 4 else 24, (200, 50, 60) if i == 4 else B)
        P.figura(tp, 350, 352, 1.08, (250, 250, 252), pelo=(34, 26, 28), barba=(34, 26, 28), piel=(214, 160, 120), brazos=(56, 152), codos=(36, 52), boca=0.4, falda=None, largo=False, pant=(250, 250, 252), borde=B)
        tp.text(396, 112 + 4 * s, "¿¿??", "arialblack", 27, (200, 50, 60))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(120, 30, 60))
        for i in range(5):
            tp.poly([(78 + i * 84, 82), (100 + i * 84, 82), (140 + i * 72, 330), (60 + i * 72, 330)], fill=(140, 44, 74))
        tp.rect(44, 318, 446, 360, fill=(90, 50, 50))
        for i, x in enumerate((112, 230, 348)):
            y = 354 - 5 * abs(math.sin(t * 5 + i * 0.8))
            P.figura(tp, x, y, 0.84, (250, 246, 236), pelo=(34, 26, 28), piel=((150, 98, 70), (214, 160, 120), (120, 78, 56))[i], brazos=(-145, 176), codos=(0, 0), boca=0.2, falda=None, largo=False, pant=(30, 30, 44), borde=B)
            P.trompeta(tp, x + 32, y - 156 * 0.84 - 48, 0.5, (255, 206, 70), B, ang=-58)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 206, 90))
        for i in range(12):
            a = i * math.pi / 6 + t * 0.2
            tp.poly([(245, 224), (245 + 136 * math.cos(a), 224 + 136 * math.sin(a)), (245 + 136 * math.cos(a + 0.26), 224 + 136 * math.sin(a + 0.26))], fill=(255, 190, 60))
        P.figura(tp, 245, 354, 1.12, (250, 250, 252), pelo=(34, 26, 28), piel=(180, 120, 84), brazos=(60 + 6 * s, 60 - 6 * s), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(250, 250, 252), sombrero=(250, 250, 252), borde=B)
        for i, (x, y, n) in enumerate(((94, 136, "ANA"), (396, 136, "SOL"), (90, 262, "LUZ"), (400, 262, "¿VOS?"))):
            q = 1 + 0.07 * math.sin(t * 5 + i)
            P.corazon(tp, x, y, 42 * q, (226, 50, 80))
            tp.text(x, y - 2, n, "arialblack", 21 if len(n) < 4 else 17, WHITE)


SPEC = P.spec(
    649, "turquesa", "bossa", ['¿POR QUÉ EL', 'MAMBO ES', 'NÚMERO 5?'], 'Perez', 'numero cinco', '¿¡Y EL CUATRO!?',
    fondos=[(None, 98), ('El cinco', 91), ('Cincuenta', 86)],
    poses=[(None, 'señala'), ('numero cinco', 'susto'), ('Perez', 'explica'), ('numerar', 'festeja'), ('El cinco', 'explica'), ('Cincuenta', 'explica'), ('exploto', 'festeja'), ('Que nombre', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Perez', 'El cinco', 'PÉREZ PRADO,', 'REY DEL MAMBO'), ('El cinco', 'Cincuenta', '1949: PURA', 'ORQUESTA'), ('Cincuenta', 'Que nombre', '1999: LOU BEGA', 'LE PONE LETRA')],
    preg=('Que nombre', '¿Qué nombre', 'agregarías?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'El cinco', 'l': 'Cincuenta'})
