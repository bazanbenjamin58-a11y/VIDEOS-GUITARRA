"""616 Los lentes de Roy Orbison."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=616, nombre='Los lentes de Roy Orbison', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 74),
           texto='¡Sus famosos lentes negros fueron un olvido! Roy Orbison usaba anteojos con mucho aumento. Un día los dejó en un avión, y solo le quedaban los de sol. ¡Tuvo que salir a tocar así! Después giró con Los Beatles, las fotos recorrieron el mundo, y no se los sacó más. Sí, es el de Pretty Woman. ¿Qué te olvidaste vos en un viaje?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("t", "m"), 2.3)
    P.tit(tp, w, ("OLVIDADOS EN EL AVIÓN", "SOLO QUEDAN ESTOS", "ROY ORBISON")[k], AC, m=44)
    s = math.sin(t * 2.4)
    Z = (30, 60, 50)

    def lentes(x, y, e, osc):
        for d in (-1, 1):
            tp.line([(x + d * 62 * e, y - 6 * e), (x + d * 78 * e, y - 16 * e)], 7 * e, TIZA)
            tp.rect(x + d * 36 * e - 27 * e, y - 21 * e, x + d * 36 * e + 27 * e, y + 21 * e, fill=(18, 22, 26) if osc else (170, 214, 226), outline=TIZA, w=max(3, 6 * e), r=9 * e)
            tp.line([(x + d * 36 * e - 15 * e, y + 7 * e), (x + d * 36 * e + 1 * e, y - 11 * e)], 4 * e, (110, 120, 130) if osc else WHITE)
        tp.line([(x - 10 * e, y - 5 * e), (x + 10 * e, y - 5 * e)], 6 * e, TIZA)
    if k == 0:
        x, y = 240, 172 + 5 * s
        z = P.giro(x, y, 1, -5)
        tp.poly([z(30, 12), z(-30, 78), z(-58, 78), z(-24, 10)], fill=(110, 130, 140), outline=TIZA, w=4)
        tp.poly(P.suave([z(176, 0), z(140, -30), z(-120, -32), z(-170, -10), z(-150, 24), z(130, 28)]), fill=(214, 224, 230), outline=TIZA, w=5)
        tp.poly([z(-140, -22), z(-186, -74), z(-160, -76), z(-100, -28)], fill=(214, 90, 80), outline=TIZA, w=4)
        for i in range(8):
            tp.circle(*z(-96 + i * 28, -7), 8, fill=(90, 150, 180), outline=Z, w=3)
        tp.poly([z(20, 16), z(-70, 66), z(-34, 66), z(74, 14)], fill=(170, 184, 192), outline=TIZA, w=4)
        lentes(240, 306, 1.1, False)
        for i in range(3):
            tp.text(120 + i * 120, 356 - 4 * abs(math.sin(t * 4 + i)), "¿?", "arialblack", 21, ROJO) if False else None
        tp.text(98, 306, "¡CHAU!", "arialblack", 22, (255, 190, 110))
        tp.text(384, 306, "¡CHAU!", "arialblack", 22, (255, 190, 110))
    elif k == 1:
        tp.circle(240, 212, 82, fill=(246, 210, 176), outline=TIZA, w=5)
        tp.poly(P.suave([(152, 206), (150, 150), (190, 112), (240, 104), (290, 112), (330, 150), (328, 206), (306, 166), (250, 150), (190, 162)]), fill=(24, 24, 30), outline=TIZA, w=4)
        lentes(240, 212, 1.24, True)
        tp.arc(240, 244, 26, 25, 155, 5, Z)
        tp.poly(P.suave([(130, 362), (150, 320), (200, 300), (240, 306), (280, 300), (330, 320), (350, 362)]), fill=(24, 24, 30), outline=TIZA, w=5)
        for i in range(3):
            d = (i * 0.9 + t * 1.6) % 3
            if d < 0.5:
                x, y = ((86, 150), (398, 160), (90, 280))[i]
                P.rayos(tp, x, y, 12, 34, 9, (255, 236, 150), t, 6)
                tp.circle(x, y, 11, fill=WHITE)
    else:
        P.figura(tp, 138, 352, 1.1, (24, 24, 30), pelo=(24, 24, 30), boca=0.8 if s > -0.3 else 0.3, falda=None, largo=False, pant=(24, 24, 30), guita="electrica", borde=TIZA)
        yy = 352 - 172 * 1.1
        for d in (-1, 1):
            tp.rect(138 + d * 12 - 10, yy - 8, 138 + d * 12 + 10, yy + 7, fill=(18, 22, 26), outline=TIZA, w=2.4, r=3)
        tp.line([(134, yy - 2), (142, yy - 2)], 3, TIZA)
        for i, (x, y, tx, z_) in enumerate(((374, 112, "OH,", 30), (374, 250, "PRETTY", 33), (374, 294, "WOMAN", 35))):
            tp.text(x, y + 4 * math.sin(t * 3 + i), tx, "arialblack", z_, (255, 190, 110) if i % 2 else WHITE)
        P.notas(tp, t, 330, 430, 156, 200, 3, VERDE, 0.8)


SPEC = P.spec(
    616, "pizarra", "pop", ['SUS LENTES', 'NEGROS FUERON', 'UN OLVIDO'], 'Roy', 'olvido', '¿¡DÓNDE LOS DEJÉ!?',
    fondos=[(None, 109), ('Tuvo que', 103), ('no se los', 86)],
    poses=[(None, 'señala'), ('olvido', 'susto'), ('Roy', 'explica'), ('Tuvo que', 'festeja'), ('Despues giro', 'explica'), ('Pretty Woman', 'festeja'), ('Que te', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Roy', 'Tuvo que', 'LOS COMUNES,', 'EN EL AVIÓN'), ('Tuvo que', 'es el de', 'GIRA CON BEATLES:', 'SOLO LOS DE SOL'), ('es el de', 'Que te', 'OH, PRETTY', 'WOMAN')],
    preg=('Que te', '¿Qué olvidaste', 'en un viaje?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'t': 'Tuvo que', 'm': 'es el de'})
