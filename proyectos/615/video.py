"""615 Cindy Lou se llamaba Peggy Sue."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=615, nombre='Cindy Lou se llamaba Peggy Sue', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='¡Este clásico del rock and roll iba a tener el nombre de otra! Buddy Holly lo había escrito como Cindy Lou, por su sobrina. Pero el baterista le pidió un favor: ¿le ponés el nombre de mi chica? Se llamaba Peggy Sue. El tema fue un éxito, y al año siguiente, ¡se casaron! ¿Vos a quién le harías una canción?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("f", "e"), 2.3)
    B = (60, 20, 26)
    P.tit(tp, w, ("CINDY LOU", "¿ME HACÉS UN FAVOR?", "PEGGY SUE")[k], AC, m=46)
    s = math.sin(t * 3)
    R = (214, 40, 50)

    def bateria(x, y, e):
        tp.circle(x, y - 40 * e, 44 * e, fill=(230, 90, 90), outline=B, w=5)
        tp.circle(x, y - 40 * e, 32 * e, fill=(250, 240, 224), outline=B, w=3)
        for d in (-1, 1):
            tp.ellipse(x + d * 40 * e - 26 * e, y - 104 * e, x + d * 40 * e + 26 * e, y - 84 * e, fill=(250, 240, 224), outline=B, w=4)
            tp.rect(x + d * 40 * e - 26 * e, y - 94 * e, x + d * 40 * e + 26 * e, y - 66 * e, fill=(230, 90, 90), outline=B, w=4, r=5)
        tp.line([(x + 74 * e, y), (x + 74 * e, y - 128 * e)], 5, B)
        tp.ellipse(x + 44 * e, y - 136 * e, x + 104 * e, y - 122 * e, fill=(255, 206, 90), outline=B, w=4)
    if k < 2:
        tp.rect(44, 82, 446, 360, fill=(250, 214, 176))
        tp.rect(44, 312, 446, 360, fill=(190, 120, 80))
        P.figura(tp, 124, 350, 1.02, (60, 70, 96), pelo=(50, 34, 30), boca=0.7 if k == 0 else 0.0, falda=None, largo=False, pant=(46, 50, 70), lentes=True, guita="electrica", borde=B)
        if k == 0:
            tp.rect(222, 108, 432, 300, fill=(255, 252, 244), outline=B, w=5, r=4)
            for i in range(6):
                tp.line([(236, 172 + i * 22), (418, 172 + i * 22)], 2, (190, 200, 224))
            tp.text(327, 142, "CINDY LOU", "arialblack", 30, R)
            for i, a in enumerate((150, 176, 130, 164)):
                tp.line([(240, 186 + i * 22), (240 + a, 186 + i * 22)], 6, (120, 110, 120))
            tp.text(327, 280, "MI SOBRINA", "arialblack", 19, B)
        else:
            P.figura(tp, 330, 344, 0.9, (240, 170, 70), pelo=(120, 76, 40), brazos=(84 + 6 * s, 40), codos=(76, 96), boca=0.8, falda=None, largo=False, pant=(60, 60, 90), borde=B)
            bateria(338, 356, 0.86)
            tp.ellipse(210, 92, 436, 156, fill=WHITE, outline=B, w=5)
            tp.poly([(300, 150), (322, 176), (330, 150)], fill=WHITE)
            tp.text(323, 124, "¡PEGGY SUE!", "arialblack", 24, R)
            for i in range(3):
                u = (t * 0.6 + i / 3) % 1
                P.corazon(tp, 420 - 12 * math.sin(i * 2 + t), 250 - 70 * u, 8 + 5 * u, R)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 200, 190))
        P.rayos(tp, 245, 226, 112, 130, 20, (255, 230, 210), t, 9)
        P.figura(tp, 186, 350, 1.02, (50, 54, 76), pelo=(120, 76, 40), brazos=(30, 44), codos=(20, 40), boca=0.6, falda=None, largo=False, pant=(50, 54, 76), borde=B)
        P.figura(tp, 296, 350, 0.98, (252, 250, 246), pelo=(236, 190, 90), brazos=(44, 30), codos=(40, 96), boca=0.6, falda="larga", panio=None, borde=B)
        for i in range(5):
            tp.circle(296 + (i - 2) * 13, 350 - 200 * 0.98 - (6 if i % 2 else 0), 6, fill=(255, 150, 170), outline=B, w=2)
        for i in range(4):
            q = i * 1.57
            tp.circle(336 + 8 * math.cos(q), 246 + 8 * math.sin(q), 9, fill=(255, 120, 140), outline=B, w=2.4)
        P.disco(tp, 96, 146, 42, R, t, vueltas=0.7)
        P.disco(tp, 394, 146, 42, (60, 110, 200), t + 0.4, vueltas=0.7)
        for i in range(9):
            u = (t * 0.45 + i / 9) % 1
            P.corazon(tp, 62 + (i * 47) % 374, 340 - 240 * u, 7 + 4 * math.sin(i), R)


SPEC = P.spec(
    615, "rojo", "rock", ['ESTE ROCK', 'IBA A LLAMARSE', 'CINDY LOU'], 'Buddy', 'otra', '¿¡CINDY QUÉ!?',
    fondos=[(None, 120), ('Pero el baterista', 96), ('El tema fue', 128)],
    poses=[(None, 'señala'), ('otra', 'susto'), ('Buddy', 'explica'), ('un favor', 'explica'), ('El tema fue', 'festeja'), ('Vos a quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Buddy', 'Pero el', 'ERA CINDY LOU,', 'POR LA SOBRINA'), ('Pero el', 'El tema fue', 'EL BATERISTA', 'PIDIÓ UN FAVOR'), ('El tema fue', 'Vos a quien', 'PEGGY SUE:', 'ÉXITO Y BODA')],
    preg=('Vos a quien', '¿A quién le', 'harías una?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'un favor', 'e': 'El tema fue'})
