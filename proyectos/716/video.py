"""716 Salieri y Mozart, amigos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=716, nombre='Salieri y Mozart, amigos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 80),
           texto='¡Salieri no envenenó a Mozart: hasta escribieron una canción juntos! La película los pinta como enemigos, pero en dos mil quince apareció en Praga una partitura perdida, con música de los dos. Era para festejar que una cantante amiga se había curado. Además, Salieri fue maestro de Beethoven, de Schubert, de Liszt ¡y del hijo de Mozart! ¿Le creías a la película?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("j", "m"), 2.3)
    P.tit(tp, w, ("¿ENEMIGOS?", "¡COLEGAS!", "EL PROFE SALIERI")[k], AC, m=46)
    s = math.sin(t * 2.4)
    MO = dict(pelo=(240, 238, 232), falda=None, largo=False, borde=TIZA)

    def rulos(x, y, e):
        for d in (-1, 1):
            for j in range(2):
                tp.circle(x + d * 31 * e, y - (176 - j * 15) * e, 9 * e, fill=(240, 238, 232), outline=TIZA, w=2.5)
    if k == 0:
        P.figura(tp, 128, 352, 1.12, (90, 70, 130), brazos=(-52, 24), codos=(-46, 10), boca=-0.6, pant=(70, 60, 100), **MO)
        rulos(128, 352, 1.12)
        P.figura(tp, 352, 352, 1.12, (190, 70, 70), brazos=(24, -52), codos=(10, -46), boca=-0.6, pant=(130, 60, 60), **MO)
        rulos(352, 352, 1.12)
        z = P.giro(240, 200, 1, 6 * s)
        tp.poly([z(-9, -44), z(9, -44), z(9, -24), z(26, 4), z(22, 36), z(-22, 36), z(-26, 4), z(-9, -24)], fill=(90, 170, 110), outline=TIZA, w=5)
        tp.rect(*z(-8, -58), *z(8, -44), fill=(190, 140, 90), outline=TIZA, w=3) if abs(s) < 2 else None
        tp.circle(*z(0, 6), 11, fill=TIZA)
        for d in (-1, 1):
            tp.circle(*z(d * 4.5, 5), 3, fill=(40, 80, 60))
        q = 0.85 + 0.15 * abs(math.sin(t * 4))
        for d in (-1, 1):
            tp.line([(240 - 58 * q, 200 - d * 58 * q), (240 + 58 * q, 200 + d * 58 * q)], 13, ROJO)
        tp.text(240, 304, "MITO", "arialblack", 34, (255, 214, 110))
    elif k == 1:
        tp.rect(150, 108, 330, 344, fill=(250, 240, 210), outline=TIZA, w=4)
        for f in range(4):
            for j in range(5):
                tp.line([(164, 130 + f * 42 + j * 6), (316, 130 + f * 42 + j * 6)], 1.8, (110, 90, 70))
            for i in range(5):
                tp.ellipse(172 + i * 30, 132 + f * 42 + (i * 5 + f * 3) % 4 * 6, 184 + i * 30, 141 + f * 42 + (i * 5 + f * 3) % 4 * 6, fill=(60, 44, 40))
                tp.line([(183 + i * 30, 136 + f * 42 + (i * 5 + f * 3) % 4 * 6), (183 + i * 30, 116 + f * 42 + (i * 5 + f * 3) % 4 * 6)], 3, (60, 44, 40))
        tp.text(204, 322, "Mozart", "arialblack", 17, (190, 60, 60))
        tp.text(280, 322, "Salieri", "arialblack", 17, (90, 70, 150))
        P.figura(tp, 84, 352, 1.0, (190, 70, 70), brazos=(20, 100 + 10 * s), codos=(10, 30), boca=1.0, pant=(130, 60, 60), **MO)
        rulos(84, 352, 1.0)
        P.figura(tp, 396, 352, 1.0, (90, 70, 130), brazos=(100 - 10 * s, 20), codos=(30, 10), boca=1.0, pant=(70, 60, 100), **MO)
        rulos(396, 352, 1.0)
    else:
        P.figura(tp, 94, 352, 1.08, (90, 70, 130), brazos=(18, 96), codos=(10, 20 + 10 * s), boca=0.7, pant=(70, 60, 100), **MO)
        rulos(94, 352, 1.08)
        for i, (n, r, p) in enumerate((("BEETHOVEN", (90, 120, 170), (80, 60, 50)), ("SCHUBERT", (120, 150, 100), (90, 60, 40)), ("LISZT", (170, 130, 80), (220, 190, 120)), ("¡MOZART HIJO!", (190, 70, 70), (190, 140, 80)))):
            x, y = 240 + (i % 2) * 136, 194 + (i // 2) * 136
            g = 4 * abs(math.sin(t * 4 + i * 1.3))
            P.figura(tp, x, y - g, 0.5, r, pelo=p, brazos=(24, 150 if int(t * 1.5) % 4 == i else 24), codos=(20, 10), boca=0.8, falda=None, largo=i == 2, pant=(70, 80, 100), lentes=i == 1, borde=TIZA)
            tp.text(x, y + 14, n, "arialblack", 16, (255, 214, 110) if i == 3 else TIZA)


SPEC = P.spec(
    716, "pizarra", "vals", ['SALIERI NO', 'ENVENENÓ', 'A MOZART'], 'La pelicula', 'cancion juntos', '¿¡JUNTOS!?',
    fondos=[(None, 91), ('en dos mil', 107), ('Ademas', 90)],
    poses=[(None, 'señala'), ('cancion juntos', 'susto'), ('La pelicula', 'explica'), ('en dos mil', 'explica'), ('Era para', 'festeja'), ('Ademas', 'explica'), ('del hijo', 'susto'), ('Le creias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('en dos mil', 'Era para', 'PRAGA, 2015:', 'PARTITURA PERDIDA'), ('Era para', 'Ademas', 'FESTEJABAN A UNA', 'AMIGA CURADA'), ('Ademas', 'Le creias', 'MAESTRO DEL', 'HIJO DE MOZART')],
    preg=('Le creias', '¿Le creías a', 'la película?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'j': 'en dos mil', 'm': 'Además'})
