"""559 El disco que se grabó en dos días."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=559, nombre='El disco que se grabó en dos días', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='¡El disco de jazz más vendido de la historia se grabó en dos días! En mil novecientos cincuenta y nueve, Miles Davis llegó al estudio con unos pocos bocetos. Casi no hubo ensayo: les dio unas escalas a sus músicos, y les pidió que improvisaran. ¡Así salió Kind of Blue! ¿Vos improvisás, o leés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (12, 18, 34)
    P.tit(tp, w, "¡A IMPROVISAR!" if k else "DOS SESIONES", AC, m=40)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(30, 56, 96))
        for i in range(8):
            tp.line([(34, 96 + i * 36), (446, 96 + i * 36)], 2, (38, 68, 114))
        q = min(1, t / 0.6)
        for i, (d, m_, x) in enumerate((("2", "MARZO", 136), ("22", "ABRIL", 344))):
            y = 216 + 4 * math.sin(t * 2.4 + i * 2)
            z = P.giro(x, y, 1, (-4, 5)[i] + 1.6 * math.sin(t * 2 + i))
            tp.poly([z(-80, -92), z(80, -92), z(80, 96), z(-80, 96)], fill=(16, 26, 50))
            tp.poly([z(-84, -98), z(76, -98), z(76, 90), z(-84, 90)], fill=(246, 246, 240), outline=B, w=5)
            tp.poly([z(-84, -98), z(76, -98), z(76, -52), z(-84, -52)], fill=(220, 70, 70), outline=B, w=5)
            for g in (-50, 40):
                tp.line([z(g, -112), z(g, -86)], 8, (170, 180, 196))
            tp.text(*z(-4, -74), m_, "arialblack", 26, WHITE)
            tp.text(*z(-4, 10), d, "arialblack", 88, B)
            tp.text(*z(-4, 72), "1959", "arialblack", 20, (90, 110, 150))
        tp.circle(240, 216, 25, fill=AC, outline=B, w=4)
        tp.text(240, 214, "+", "arialblack", 38, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 34, 74))
        for i in range(3):
            tp.ellipse(240 - 180 + i * 30, 306 - 10 + i * 6, 240 + 180 - i * 30, 352 - i * 4, fill=((32, 54, 108), (44, 74, 138), (60, 98, 168))[i])
        for x, d in ((92, 1), (388, -1)):
            tp.poly([(x - 12, 82), (x + 12, 82), (x + d * 120 + 44, 330), (x + d * 120 - 44, 330)], fill=(28, 48, 98))
        s = math.sin(t * 2.4)
        P.figura(tp, 236, 346, 1.18, (44, 60, 104), pelo=(20, 18, 22), piel=(96, 62, 46), brazos=(18, 70), codos=(-12, 78), boca=0.0, falda=None, largo=False, pant=(30, 40, 74), borde=B)
        P.trompeta(tp, 334, 192 + 3 * s, 0.72, (250, 206, 90), B, 5 + 3 * s)
        cols = ((120, 220, 255), (255, 214, 110), (255, 150, 170), (160, 240, 180))
        for i in range(7):
            u = (t * 0.3 + i / 7) % 1
            x, y = 350 + 76 * u, 182 - 50 * u + 12 * math.sin(u * 9 + i)
            P.nota(tp, x, y, 0.55 + 0.5 * u, cols[i % 4])
        z = P.giro(112, 206, 1, -7 + 2 * s)
        tp.poly([z(-62, -66), z(62, -66), z(62, 66), z(-62, 66)], fill=(250, 246, 232), outline=B, w=4)
        tp.text(*z(0, -46), "UNA ESCALA", "arialblack", 14, (40, 90, 160))
        for i in range(5):
            tp.line([z(-52, -20 + i * 11), z(52, -20 + i * 11)], 1.6, (120, 130, 150))
        n = int(t * 4) % 11
        for i in range(8):
            tp.circle(*z(-45 + i * 12.6, 28 - i * 6), 5, fill=(230, 80, 70) if i == n else B)
        tp.text(*z(0, 50), "¡Y NADA MÁS!", "arialblack", 12, B)


SPEC = P.spec(
    559, "cian", "blues", ['EL DISCO MÁS', 'VENDIDO DEL JAZZ:', 'DOS DÍAS'], 'cincuenta', 'dias', '¿¡DOS DÍAS!?',
    fondos=[(None, 83), ('cincuenta', 87), ('Asi salio', 147)],
    poses=[(None, 'señala'), ('dias', 'susto'), ('cincuenta', 'explica'), ('ensayo', 'explica'), ('Asi salio', 'festeja'), ('improvisas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cincuenta', 'Casi no', 'MILES DAVIS,', 'AÑO 1959'), ('Casi no', 'Asi salio', 'SIN ENSAYO: SOLO', 'UNAS ESCALAS'), ('Asi salio', 'Vos improvisas', 'KIND OF BLUE,', 'TODO UN CLÁSICO')],
    preg=('Vos improvisas', '¿Improvisás', 'o leés?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'escalas'})
