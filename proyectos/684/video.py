"""684 La canción que arrancó una revolución."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=684, nombre='La canción que arrancó una revolución', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 80),
           texto='¡Una canción en la radio arrancó una revolución! Portugal, veinticinco de abril de mil novecientos setenta y cuatro, pasada la medianoche. Suena Grândola, Vila Morena, de Zeca Afonso. ¡Era la señal secreta para que salieran los soldados! Los locutores no tenían idea. Cayó una dictadura de más de cuarenta años, y la gente puso claveles en los fusiles. ¿Qué canción te cambió la vida?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("e", "c"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("SUENA A MEDIANOCHE", "¡ES LA SEÑAL!", "FLORES, NO BALAS")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def clavel(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        tp.line([z(0, 0), z(0, 40)], 6 * e, (60, 140, 80))
        tp.poly([z(0, 20), z(17, 8), z(5, 28)], fill=(60, 140, 80))
        P0 = []
        for i in range(18):
            q = i * math.pi / 9
            r = 20 if i % 2 else 15
            P0.append(z(r * math.cos(q), -6 + r * math.sin(q)))
        tp.poly(P0, fill=(226, 40, 60), outline=B, w=4 * e)
        for i in range(5):
            q = i * 1.257 + 0.4
            tp.arc(*z(8 * math.cos(q), -6 + 8 * math.sin(q)), 5 * e, 0, 200, 2.4 * e, (150, 20, 40))
        tp.poly([z(-9, 8), z(9, 8), z(5, 20), z(-5, 20)], fill=(60, 140, 80), outline=B, w=3 * e)

    def soldado(x, y, e, d=1, boca=0.4):
        P.figura(tp, x, y, e, (110, 124, 84), pelo=(60, 44, 36), brazos=(24, 60), codos=(24, 30), boca=boca, falda=None, largo=False, pant=(96, 110, 74), borde=B)
        q = y - 178 * e
        tp.poly([(x - 34 * e, q - 6 * e), (x - 30 * e, q - 34 * e), (x, q - 46 * e), (x + 30 * e, q - 34 * e), (x + 34 * e, q - 6 * e)], fill=(96, 110, 74), outline=B, w=5 * e)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(40, 46, 90))
        for i in range(12):
            tp.circle(58 + (i * 71) % 370, 92 + (i * 37) % 110, 2, fill=WHITE)
        tp.rect(44, 316, 446, 360, fill=(120, 74, 56))
        tp.rect(66, 198, 290, 322, fill=(170, 100, 60), outline=B, w=6, r=12)
        tp.circle(130, 262, 44, fill=(230, 200, 150), outline=B, w=5)
        for i in range(-3, 4):
            q = math.sqrt(max(0, 40 ** 2 - (i * 12) ** 2))
            tp.line([(130 + i * 12, 262 - q), (130 + i * 12, 262 + q)], 3, (150, 100, 70))
        tp.rect(188, 220, 274, 254, fill=(255, 236, 170), outline=B, w=4)
        x = 196 + 70 * (0.5 + 0.5 * math.sin(t))
        tp.line([(x, 222), (x, 252)], 4, (220, 50, 40))
        for x in (206, 256):
            tp.circle(x, 286, 14, fill=(240, 220, 180), outline=B, w=4)
        tp.circle(372, 172, 58, fill=WHITE, outline=B, w=7)
        for i in range(12):
            a = i * math.pi / 6
            tp.line([(372 + 44 * math.sin(a), 172 - 44 * math.cos(a)), (372 + 51 * math.sin(a), 172 - 51 * math.cos(a))], 4, B)
        for a, r, g in ((10, 30, 8), (120, 42, 6)):
            q = math.radians(a)
            tp.line([(372, 172), (372 + r * math.sin(q), 172 - r * math.cos(q))], g, B)
        tp.circle(372, 172, 6, fill=(220, 50, 40))
        tp.text(372, 266, "00:20", "arialblack", 31, (255, 220, 110))
        P.notas(tp, t, 80, 280, 126, 176, 4, (255, 220, 110), 0.9)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(50, 60, 90))
        tp.rect(44, 320, 446, 360, fill=(70, 70, 80))
        soldado(110, 354, 0.94, boca=1.0)
        soldado(212, 354, 0.94, boca=1.0)
        o = 2 * math.sin(t * 22)
        tp.rect(270, 246 + o, 440, 318 + o, fill=(96, 110, 74), outline=B, w=6, r=6)
        tp.poly([(296, 246 + o), (312, 206 + o), (394, 206 + o), (410, 246 + o)], fill=(110, 124, 84), outline=B, w=6)
        tp.rect(330, 216 + o, 376, 238 + o, fill=(190, 220, 236), outline=B, w=4)
        for i in range(3):
            tp.circle(302 + i * 53, 322, 23, fill=(40, 40, 46), outline=B, w=5)
            tp.circle(302 + i * 53, 322, 9, fill=(150, 156, 160))
        tp.circle(432, 274 + o, 7, fill=(255, 240, 150), outline=B, w=3)
        tp.text(346, 142 + 4 * s, "¡AHORA!", "arialblack", 34, (255, 220, 110))
        P.nota(tp, 160, 150 + 4 * s, 1.1, (255, 220, 110))
    else:
        tp.rect(44, 82, 446, 360, fill=(190, 226, 246))
        for i in range(4):
            tp.rect(44 + i * 101, 206 + (i % 2) * 18, 145 + i * 101, 340, fill=((250, 220, 160), (240, 180, 160), (214, 226, 180), (250, 236, 200))[i], outline=B, w=3)
        tp.rect(44, 336, 446, 360, fill=(160, 150, 150))
        for i, (x, a) in enumerate(((130, -8), (245, 0), (360, 8))):
            z = P.giro(x, 372, 1, a + 2 * math.sin(t * 2 + i))
            q0, q1 = z(-15, -120), z(15, -120)
            b0, b1 = z(-19, -14), z(19, -14)
            tp.poly([q0, q1, (b1[0], 360), (b0[0], 360)], fill=(150, 96, 60), outline=B, w=5)
            tp.line([z(0, -112), z(0, -206)], 17, B)
            tp.line([z(0, -112), z(0, -206)], 9, (120, 126, 140))
            q = z(0, -238)
            clavel(q[0], q[1], 1.12, a)
        for i in range(8):
            u = (t * 0.3 + i / 8) % 1
            z = P.giro(60 + i * 52 + 10 * math.sin(t * 2 + i), 90 + 240 * u, 1, t * 90 + i * 40)
            tp.ellipse(z(0, 0)[0] - 5, z(0, 0)[1] - 3, z(0, 0)[0] + 5, z(0, 0)[1] + 3, fill=(226, 60, 80))


SPEC = P.spec(
    684, "rojo", "folk", ['UNA CANCIÓN', 'ARRANCÓ UNA', 'REVOLUCIÓN'], 'Portugal', 'revolucion', '¿¡UNA CANCIÓN!?',
    fondos=[(None, 117), ('Era la senal', 97), ('Cayo una', 98)],
    poses=[(None, 'señala'), ('revolucion', 'susto'), ('Portugal', 'explica'), ('Suena', 'explica'), ('Era la senal', 'susto'), ('Los locutores', 'explica'), ('claveles', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Portugal', 'Era la senal', 'LISBOA, 1974:', 'SUENA LA RADIO'), ('Era la senal', 'Cayo una', '¡ERA LA CLAVE', 'SECRETA!'), ('Cayo una', 'Que cancion', 'LA REVOLUCIÓN DE', 'LOS CLAVELES')],
    preg=('Que cancion', '¿Qué canción te', 'cambió la vida?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'e': 'Era la señal', 'c': 'Cayó una'})
