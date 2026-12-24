"""636 El tanque de agua que hizo un éxito."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=636, nombre='El tanque de agua que hizo un éxito', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 80),
           texto='¡Este guitarrista grababa con un tanque de agua! El estudio de Duane Eddy, en Phoenix, no tenía eco. Entonces fueron a un desarmadero, gritaron adentro de varios tanques, y compraron el que mejor sonaba. De un lado, un parlante; del otro, un micrófono. ¿El problema? ¡Cada mañana había que echar a los pájaros! ¿Dónde suena mejor tu guitarra?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("l", "p"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡HOLAAA!", "ECO GRATIS", "¡FUERA DE ACÁ!")[k], AC, m=46)
    s = math.sin(t * 2.6)
    ME, MO = (168, 180, 190), (130, 142, 154)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 220, 170))
        tp.rect(44, 316, 446, 360, fill=(226, 176, 120))
        tp.rect(250, 158, 440, 320, fill=ME, outline=B, w=6, r=30)
        for x in (300, 345, 390):
            tp.line([(x, 162), (x, 316)], 4, MO)
        tp.ellipse(236, 176, 304, 304, fill=(50, 56, 66), outline=B, w=6)
        P.figura(tp, 118, 352, 1.02, (200, 80, 60), pelo=(110, 70, 40), brazos=(26, 40), codos=(66, 90), boca=0.95 if s > -0.4 else 0.6, falda=None, largo=False, pant=(60, 80, 130), borde=B)
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            tp.arc(160 + 60 * u, 206 + 20 * u, 14 + 24 * u, -50, 50, 6, (230, 90, 50))
        for i, (x, y, z) in enumerate(((330, 116, 30), (392, 130, 22), (426, 148, 15))):
            tp.text(x, y + 3 * math.sin(t * 3 + i), "HOLA", "arialblack", z, ((230, 90, 50), (240, 140, 100), (250, 180, 140))[i])
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(190, 226, 226))
        tp.rect(44, 322, 446, 360, fill=(160, 170, 170))
        tp.rect(128, 134, 362, 316, fill=ME, outline=B, w=7, r=70)
        tp.rect(146, 152, 344, 298, fill=(60, 74, 86), outline=B, w=4, r=56)
        for i in range(6):
            u = (t * 0.35 + i / 6) % 1
            x = 162 + 166 * u
            y = 224 + 52 * math.sin(u * math.pi * 5)
            tp.circle(x, y, 6 + 4 * (1 - u), fill=(255, 214, 90))
        for d in (0, 1):
            tp.line([(162 + q * 8.3, 224 + 52 * math.sin(q / 20 * math.pi * 5) * (1 if d == 0 else -1)) for q in range(21)], 3, (120, 200, 210))
        tp.rect(54, 176, 124, 280, fill=(80, 60, 60), outline=B, w=5, r=6)
        tp.circle(89, 206, 15, fill=(200, 190, 180), outline=B, w=4)
        tp.circle(89, 250, 23 + 1.5 * math.sin(t * 20), fill=(200, 190, 180), outline=B, w=4)
        tp.circle(89, 250, 9, fill=B)
        tp.line([(408, 246), (408, 320)], 7, B)
        tp.rect(376, 206, 420, 246, fill=(214, 220, 226), outline=B, w=5, r=18)
        for i in range(3):
            tp.line([(386 + i * 11, 212), (386 + i * 11, 240)], 3, MO)
        tp.text(245, 108, "7.500 LITROS", "arialblack", 23, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(250, 226, 170))
        tp.circle(396, 124, 26, fill=(255, 206, 90))
        tp.rect(44, 316, 446, 360, fill=(226, 176, 120))
        tp.rect(230, 196, 430, 322, fill=ME, outline=B, w=6, r=36)
        for x in (290, 340, 386):
            tp.line([(x, 200), (x, 318)], 4, MO)
        for i in range(5):
            u = (t * 0.45 + i / 5) % 1
            x = 262 + i * 34 + 30 * u * (1 if i % 2 else -1)
            y = 190 - 84 * u
            f_ = 10 * math.sin(t * 16 + i)
            c = ((70, 130, 200), (230, 100, 80), (90, 90, 110))[i % 3]
            tp.poly([(x - 14, y - 2), (x - 28, y - 8), (x - 26, y + 5)], fill=c, outline=B, w=2.5)
            tp.ellipse(x - 16, y - 10, x + 12, y + 10, fill=c, outline=B, w=3)
            tp.circle(x + 12, y - 8, 9, fill=c, outline=B, w=3)
            tp.circle(x + 15, y - 10, 2.2, fill=WHITE)
            tp.poly([(x + 20, y - 11), (x + 30, y - 7), (x + 20, y - 4)], fill=(255, 190, 60), outline=B, w=2)
            tp.poly([(x - 9, y - 3), (x + 5, y - 3), (x - 4, y - 17 - f_)], fill=tuple(int(q_ + (255 - q_) * 0.35) for q_ in c), outline=B, w=2.5)
        q = 10 * s
        P.figura(tp, 118, 352, 1.02, (200, 80, 60), pelo=(110, 70, 40), brazos=(60, 112 + q), codos=(40, 0), boca=0.9, falda=None, largo=False, pant=(60, 80, 130), borde=B)
        a = math.radians(-28 - q)
        x0, y0 = 118 + 66, 352 - 160
        x1, y1 = x0 + 70 * math.cos(a), y0 + 70 * math.sin(a)
        tp.line([(x0 - 20, y0 + 10), (x1, y1)], 8, (150, 96, 56))
        z = P.giro(x1, y1, 1, math.degrees(a) + 90)
        tp.poly([z(-9, 6), z(9, 6), z(20, -30), z(-20, -30)], fill=(250, 206, 110), outline=B, w=3)


SPEC = P.spec(
    636, "turquesa", "rock", ['GRABABA CON', 'UN TANQUE', 'DE AGUA'], 'El estudio', 'tanque', '¿¡CON QUÉ!?',
    fondos=[(None, 130), ('De un lado', 87), ('El problema', 110)],
    poses=[(None, 'señala'), ('tanque', 'susto'), ('El estudio', 'explica'), ('gritaron', 'festeja'), ('De un lado', 'explica'), ('Cada manana', 'susto'), ('Donde suena', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El estudio', 'De un lado', 'GRITARON EN', 'CADA TANQUE'), ('De un lado', 'El problema', 'PARLANTE, TANQUE', 'Y MICRÓFONO'), ('El problema', 'Donde suena', '¡FUERA,', 'PÁJAROS!')],
    preg=('Donde suena', '¿Dónde suena', 'mejor?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'l': 'De un lado', 'p': 'El problema'})
