"""617 Una banda entera sin avisarles."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=617, nombre='Una banda entera sin avisarles', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 74),
           texto='¡A este dúo le metieron una banda entera en su canción, sin avisarles! Simon y Garfunkel grabaron El sonido del silencio con una sola guitarra. No pasó nada, y el dúo se separó. Hasta que el productor, por su cuenta, le agregó guitarra eléctrica, bajo y batería. ¡Llegó al número uno! Y se tuvieron que volver a juntar. ¿Vos qué versión preferís?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "u"), 2.3)
    B = (30, 40, 76)
    P.tit(tp, w, ("1964: NO PASÓ NADA", "¡SHHH! QUE NO SE ENTEREN", "¡NÚMERO UNO!")[k], AC, m=42)
    s = math.sin(t * 2.4)

    def duo(x, y, e, b=0.7, juntos=True):
        a = P.figura(tp, x - (44 if juntos else 96), y, e, (90, 110, 90), pelo=(60, 42, 34), boca=b, falda=None, largo=False, pant=(60, 64, 84), guita="acustica" if juntos else None, brazos=(18, 18), borde=B, gira=-0.6 if not juntos else 0)
        c_ = x + (70 if juntos else 100)
        P.figura(tp, c_, y, e * 1.08, (170, 90, 80), pelo=(236, 200, 110), boca=b, falda=None, largo=False, pant=(80, 74, 70), brazos=(20, 20), borde=B, gira=0.6 if not juntos else 0)
        for i in range(8):
            q = math.radians(186 + i * 25)
            tp.circle(c_ + 30 * e * math.cos(q), y - 188 * e * 1.08 + 24 * e * math.sin(q), 11 * e, fill=(236, 200, 110), outline=B, w=2.6)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(206, 222, 244))
        tp.rect(28, 318, 452, 360, fill=(150, 170, 206))
        duo(226, 346, 0.98)
        tp.text(394, 128, "UNA SOLA", "arialblack", 17, B)
        tp.text(394, 150, "GUITARRA", "arialblack", 17, B)
        P.notas(tp, t * 0.6, 60, 130, 124, 200, 2, (110, 130, 180), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 110))
        x = 56
        for i, (tx, c) in enumerate((("VOZ 1", (120, 170, 240)), ("VOZ 2", (120, 170, 240)), ("ACÚSTICA", (120, 170, 240)), ("ELÉCTRICA", (255, 120, 90)), ("BAJO", (255, 190, 80)), ("BATERÍA", (110, 210, 130)))):
            y = 110 + i * 42
            on = i < 3 or P.tramo(t, TT, "p", 3.0, 4.2) * 3 > i - 2.6
            tp.rect(40, y - 18, 440, y + 18, fill=(40, 48, 80), outline=(100, 112, 160), w=3, r=6)
            if on:
                tp.rect(154, y - 14, 436, y + 14, fill=c, r=5)
                for j in range(34):
                    h = 3 + 9 * abs(math.sin(j * 0.9 + i * 2) * math.sin(j * 0.37 + i))
                    tp.line([(162 + j * 8, y - h), (162 + j * 8, y + h)], 3, WHITE)
                if i > 2:
                    tp.text(50, y, "+", "arialblack", 26, c, anchor="lm") if False else None
            tp.text(148, y, tx, "arialblack", 15, WHITE if on else (110, 120, 160), anchor="rm")
        xx = 162 + (t * 60) % 268
        tp.line([(xx, 94), (xx, 338)], 4, (255, 240, 120))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 214, 120))
        P.rayos(tp, 240, 220, 118, 136, 20, (255, 236, 180), t, 9)
        tp.rect(80, 316, 400, 360, fill=(60, 90, 190), outline=B, w=5, r=6)
        tp.text(240, 339, "ENERO DE 1966", "arialblack", 24, WHITE)
        duo(226, 318, 0.96, 0.9)
        tp.circle(392, 132, 36, fill=(220, 50, 60), outline=B, w=5)
        tp.text(392, 132, "1", "arialblack", 48, WHITE)


SPEC = P.spec(
    617, "azul", "pop", ['LES METIERON', 'UNA BANDA', 'SIN AVISAR'], 'Simon', 'avisarles', '¿¡Y ESA BATERÍA!?',
    fondos=[(None, 87), ('Hasta que', 82), ('numero uno', 147)],
    poses=[(None, 'señala'), ('avisarles', 'susto'), ('Simon', 'explica'), ('Hasta que', 'explica'), ('numero uno', 'festeja'), ('Vos que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Simon', 'Hasta que', '1964: DOS VOCES', 'Y UNA GUITARRA'), ('Hasta que', 'numero uno', 'EL PRODUCTOR SUMÓ', 'TODA UNA BANDA'), ('numero uno', 'Vos que', 'N.º 1 Y', 'OTRA VEZ JUNTOS')],
    preg=('Vos que', '¿Qué versión', 'preferís?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'por su cuenta', 'u': 'número uno'})
