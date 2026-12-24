"""641 El órgano que inventó un relojero."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=641, nombre='El órgano que inventó un relojero', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 74),
           texto='¡Este órgano lo inventó un fabricante de relojes! Laurens Hammond tenía una fábrica en Chicago, y estaba por fundirse. Entonces miró el motorcito que movía las agujas, y pensó: ¿y si hace girar otra cosa? Puso ruedas dentadas frente a un imán, y cada rueda dio una nota. Henry Ford lo escuchó, ¡y encargó seis! ¿Dónde escuchaste un Hammond?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("r", "f"), 2.3)
    B = (34, 24, 14)
    P.tit(tp, w, ("¡SE FUNDE TODO!", "GIRA Y SUENA", "¡DEME SEIS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(236, 214, 170))
        tp.circle(148, 214, 92, fill=(250, 246, 236), outline=B, w=8)
        tp.circle(148, 214, 80, outline=(200, 160, 90), w=3)
        for i in range(12):
            a = i * math.pi / 6
            tp.line([(148 + 66 * math.sin(a), 214 - 66 * math.cos(a)), (148 + 76 * math.sin(a), 214 - 76 * math.cos(a))], 6 if i % 3 == 0 else 3, B)
        a, b = t * 1.6, t * 0.35 + 2
        tp.line([(148, 214), (148 + 60 * math.sin(a), 214 - 60 * math.cos(a))], 6, B)
        tp.line([(148, 214), (148 + 40 * math.sin(b), 214 - 40 * math.cos(b))], 9, B)
        tp.circle(148, 214, 9, fill=(200, 60, 50), outline=B, w=3)
        tp.text(148, 246, "HAMMOND", "arialblack", 13, B)
        tp.rect(276, 100, 430, 226, fill=WHITE, outline=B, w=5, r=4)
        p_ = [(290, 124), (320, 140), (346, 132), (372, 176), (394, 170), (416, 210)]
        n = 1 + (t * 0.8) % 1 * 5.99
        tp.line(p_[:max(2, int(n) + 1)], 7, (214, 50, 50))
        tp.text(384, 118, "VENTAS", "arialblack", 14, B)
        P.figura(tp, 350, 356, 0.86, (90, 90, 110), pelo=(120, 90, 60), brazos=(152, 152), codos=(44, 44), boca=-0.8, falda=None, largo=False, pant=(70, 70, 90), borde=B)
        tp.rect(34, 356, 446, 362, fill=(150, 100, 60))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(60, 48, 40))
        x, y = 158, 222
        n = 14
        a0 = t * 2.4
        tp.poly([(x + (96 if i % 4 in (0, 1) else 80) * math.cos(a0 + i * math.pi / (2 * n)), y + (96 if i % 4 in (0, 1) else 80) * math.sin(a0 + i * math.pi / (2 * n))) for i in range(4 * n)], fill=(214, 200, 170), outline=(250, 230, 180), w=4)
        tp.circle(x, y, 56, fill=(190, 172, 140), outline=B, w=4)
        for i in range(5):
            tp.circle(x + 34 * math.cos(a0 + i * 1.257), y + 34 * math.sin(a0 + i * 1.257), 9, fill=(60, 48, 40))
        tp.circle(x, y, 14, fill=(120, 100, 80), outline=B, w=4)
        tp.rect(268, 206, 340, 238, fill=(214, 60, 50), outline=(250, 230, 180), w=4, r=5)
        tp.rect(262, 210, 286, 234, fill=(230, 234, 240), outline=(250, 230, 180), w=3)
        for i in range(5):
            tp.line([(296 + i * 9, 202), (296 + i * 9, 242)], 4, (240, 170, 80))
        tp.text(304, 184, "IMÁN", "arialblack", 18, (250, 230, 180))
        P.onda(tp, 346, 440, 222, 26, t, (255, 214, 90), 7, 0.13, 0)
        tp.text(384, 298, ("LA", "SI", "DO", "MI")[int(t * 0.8) % 4], "arialblack", 48 + 3 * s, (255, 214, 90))
        P.notas(tp, t, 330, 430, 110, 176, 3, (255, 214, 90), 0.9)
        tp.text(158, 340, "91 RUEDAS", "arialblack", 21, (250, 230, 180))
    else:
        tp.rect(34, 82, 446, 360, fill=(240, 222, 184))
        for i in range(6):
            x, y = 92 + (i % 3) * 78, 136 + (i // 3) * 106 + 3 * math.sin(t * 3 + i)
            tp.rect(x - 33, y - 20, x + 33, y + 36, fill=(146, 88, 50), outline=B, w=4, r=4)
            tp.rect(x - 27, y - 32, x + 27, y - 16, fill=(120, 70, 40), outline=B, w=3)
            for q in range(2):
                tp.rect(x - 28, y - 8 + q * 13, x + 28, y + 2 + q * 13, fill=WHITE, outline=B, w=2)
                for j in range(7):
                    tp.line([(x - 21 + j * 7, y - 8 + q * 13), (x - 21 + j * 7, y + 2 + q * 13)], 1.6, B)
            for d in (-1, 1):
                tp.line([(x + d * 27, y + 36), (x + d * 27, y + 48)], 6, B)
        tp.text(170, 324, "× 6", "arialblack", 40, (200, 60, 50))
        P.figura(tp, 370, 352, 1.12, (70, 80, 100), pelo=(214, 210, 204), brazos=(120 + 6 * s, 22), codos=(20, 10), boca=0.8, falda=None, largo=False, pant=(60, 66, 80), sombrero=(110, 100, 90), borde=B)
        P.notas(tp, t, 300, 330, 250, 330, 2, (200, 60, 50), 0.8)


SPEC = P.spec(
    641, "oro", "blues", ['ESTE ÓRGANO', 'LO INVENTÓ UN', 'RELOJERO'], 'Laurens', 'de relojes', '¿¡DE RELOJES!?',
    fondos=[(None, 81), ('Puso ruedas', 111), ('Henry Ford', 91)],
    poses=[(None, 'señala'), ('de relojes', 'susto'), ('Laurens', 'explica'), ('fundirse', 'susto'), ('Puso ruedas', 'explica'), ('encargo seis', 'festeja'), ('Donde escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Laurens', 'Puso ruedas', 'LAURENS HAMMOND,', 'CHICAGO'), ('Puso ruedas', 'Henry Ford', 'CADA RUEDA,', 'UNA NOTA'), ('Henry Ford', 'Donde escuchaste', 'HENRY FORD', 'COMPRÓ SEIS')],
    preg=('Donde escuchaste', '¿Dónde escuchaste', 'un Hammond?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Puso ruedas', 'f': 'Henry Ford'})
