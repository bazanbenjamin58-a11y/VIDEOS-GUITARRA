"""709 Los chicos que no querían jugar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=709, nombre='Los chicos que no querían jugar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 80),
           texto='¡Jesús contó que hay gente a la que ninguna música le viene bien! Decía que eran como unos chicos en la plaza. Los otros les reclaman: les tocamos la flauta, y no bailaron; les cantamos algo triste, y no lloraron. O sea: con la música alegre, no; con la triste, tampoco. ¡No había forma de conformarlos! Está en Mateo once. ¿Conocés a alguien así?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "n"), 2.3)
    B = (30, 60, 40)
    P.tit(tp, w, ("¡A BAILAR!", "¡BUAAA!", "NI FU NI FA")[k], AC, m=46)
    s = math.sin(t * 2.4)
    R = ((230, 100, 80), (90, 140, 210), (240, 190, 80), (150, 100, 190))

    def plaza(c, p):
        tp.rect(28, 82, 452, 360, fill=c)
        for x, h, cc in ((66, 96, (240, 214, 170)), (150, 70, (226, 190, 146)), (330, 80, (240, 214, 170)), (416, 104, (226, 190, 146))):
            tp.rect(x - 44 if x > 72 else 28, 306 - h, min(452, x + 44), 306, fill=cc, outline=B, w=4)
            tp.poly([(x - 9, 306), (x - 9, 306 - h * 0.42), (x + 9, 306 - h * 0.42), (x + 9, 306)], fill=(120, 84, 60))
        tp.rect(28, 304, 452, 360, fill=p)

    def nene(x, y, e, i, **o):
        P.figura(tp, x, y, e, R[i], pelo=((60, 40, 30), (110, 70, 40), (40, 30, 28), (90, 56, 36))[i], borde=B, falda="corta" if i % 2 else None, largo=bool(i % 2), faja=(250, 240, 210), **o)

    def quietos():
        for j, x in enumerate((330, 404)):
            nene(x, 352, 0.76, 2 + j, brazos=(-34, -34), codos=(-62, -62), boca=-0.5)
    if k == 0:
        plaza((180, 224, 240), (222, 200, 150))
        g = 10 * abs(math.sin(t * 5))
        nene(94, 352 - g * 0.4, 0.8, 0, brazos=(-52, 52), codos=(-60, 40), boca=0)
        y = 352 - g * 0.4 - 146 * 0.8
        z = P.giro(98, y, 1, 14)
        tp.poly([z(0, -6), z(66, -6), z(66, 6), z(0, 6)], fill=(200, 140, 80), outline=B, w=4)
        for i in range(4):
            tp.circle(*z(24 + i * 10, 0), 2.6, fill=B)
        nene(204, 352 - g, 0.8, 1, brazos=(140 + 20 * s, 140 - 20 * s), codos=(20, 20), boca=1.0)
        quietos()
        P.notas(tp, t, 120, 270, 176, 126, 4, (220, 80, 60), 0.85)
        tp.text(368, 176, "…", "arialblack", 40, B)
    elif k == 1:
        plaza((150, 170, 190), (170, 170, 150))
        nene(94, 352, 0.8, 0, brazos=(66, 66), codos=(120, 120), boca=-1.0)
        nene(204, 352, 0.8, 1, brazos=(26, 26), codos=(66, 66), boca=-1.0)
        for x in (94, 204):
            for d in (-1, 1):
                for i in range(2):
                    u = (t * 1.1 + i / 2) % 1
                    px, py = x + d * (16 + 16 * u), 214 + 60 * u
                    tp.poly([(px, py - 9), (px - 6, py + 3), (px, py + 8), (px + 6, py + 3)], fill=(60, 140, 230), outline=B, w=2)
        quietos()
        P.notas(tp, t, 120, 270, 176, 130, 2, (60, 80, 120), 0.8)
        tp.text(368, 176, "…", "arialblack", 40, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(236, 246, 214))
        for x, tx, c, f in ((92, "ALEGRE", (240, 190, 70), 1), (388, "TRISTE", (110, 150, 210), -1)):
            tp.circle(x, 164, 48, fill=c, outline=B, w=6)
            for d in (-1, 1):
                tp.circle(x + d * 16, 154, 6, fill=B)
            tp.arc(x, 172 if f > 0 else 196, 20, 20 if f > 0 else 200, 160 if f > 0 else 340, 6, B)
            tp.text(x, 236, tx, "arialblack", 23, B)
            q = 0.8 + 0.2 * abs(math.sin(t * 4 + f))
            tp.line([(x - 44 * q, 164 - 44 * q), (x + 44 * q, 164 + 44 * q)], 11, (220, 60, 50))
            tp.line([(x + 44 * q, 164 - 44 * q), (x - 44 * q, 164 + 44 * q)], 11, (220, 60, 50))
        nene(240, 352, 1.12, 2, brazos=(-34, -34), codos=(-62, -62), boca=-0.7, gira=0.8 * s)
        tp.text(110, 312, "¡NO!", "arialblack", 34, (220, 60, 50))
        tp.text(372, 312, "¡TAMPOCO!", "arialblack", 23, (220, 60, 50))


SPEC = P.spec(
    709, "verde", "folk", ['NINGUNA MÚSICA', 'LES VENÍA', 'BIEN'], 'Decia', 'ninguna musica', '¿¡NINGUNA!?',
    fondos=[(None, 97), ('les cantamos', 98), ('No habia', 159)],
    poses=[(None, 'señala'), ('ninguna musica', 'susto'), ('Decia', 'explica'), ('les tocamos', 'festeja'), ('les cantamos', 'explica'), ('O sea', 'explica'), ('No habia', 'susto'), ('Conoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Decia', 'les cantamos', 'TOCARON LA FLAUTA', 'Y NADIE BAILÓ'), ('les cantamos', 'No habia', 'CANTARON TRISTE', 'Y NADIE LLORÓ'), ('No habia', 'Conoces', 'MATEO 11:', 'NADA LES VENÍA BIEN')],
    preg=('Conoces', '¿Conocés a', 'alguien así?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'les cantamos', 'n': 'No había'})
