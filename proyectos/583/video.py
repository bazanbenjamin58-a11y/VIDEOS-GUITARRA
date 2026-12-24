"""583 La obra que su autor prohibió."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=583, nombre='La obra que su autor prohibió', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 74),
           texto='¡Este compositor prohibió su propia obra! Camille Saint-Saëns escribió El carnaval de los animales como un chiste para sus amigos: hay tortugas bailando cancán en cámara lenta, y hasta pianistas enjaulados. Tenía miedo de que no lo tomaran en serio, y pidió que se publicara recién después de su muerte. ¡Solo dejó salir El cisne! ¿Vos qué animal serías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "c"), 2.3)
    B = (28, 40, 40)
    P.tit(tp, w, ("CANCÁN DE TORTUGAS", "PIANISTAS EN LA JAULA", "EL CISNE SÍ")[k], AC, m=36)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(140, 40, 60))
        for d in (-1, 1):
            tp.poly([(240 + d * 212, 82), (240 + d * 150, 82), (240 + d * 176, 320), (240 + d * 212, 320)], fill=(190, 60, 76), outline=B, w=3)
        tp.rect(28, 314, 452, 360, fill=(190, 130, 84), outline=B, w=4)
        for i, x in enumerate((110, 240, 370)):
            q = max(0, math.sin(t * 1.6 + i * 0.5))
            y = 322
            tp.line([(x - 13, y - 34), (x - 16, y)], 19, B)
            tp.line([(x - 13, y - 34), (x - 16, y - 2)], 12, (130, 190, 110))
            tp.line([(x + 14, y - 34), (x + 30 + 22 * q, y - 6 - 52 * q)], 19, B)
            tp.line([(x + 14, y - 34), (x + 30 + 22 * q, y - 6 - 52 * q)], 12, (130, 190, 110))
            tp.poly([(x - 48, y - 30), (x + 48, y - 30), (x + 36, y - 50), (x - 36, y - 50)], fill=(250, 170, 190), outline=B, w=4)
            for j in range(7):
                tp.circle(x - 42 + j * 14, y - 29, 8, fill=WHITE, outline=B, w=2)
            tp.ellipse(x - 38, y - 116, x + 38, y - 40, fill=(90, 140, 80), outline=B, w=5)
            for dx, dy in ((0, -92), (-18, -72), (18, -72), (0, -60)):
                tp.circle(x + dx, y + dy, 9, fill=(120, 176, 100), outline=B, w=2.5)
            for d in (-1, 1):
                tp.line([(x + d * 32, y - 88), (x + d * 56, y - 104 + 8 * math.sin(t * 1.6 + i))], 15, B)
                tp.line([(x + d * 32, y - 88), (x + d * 56, y - 104 + 8 * math.sin(t * 1.6 + i))], 9, (130, 190, 110))
            tp.circle(x, y - 132, 21, fill=(130, 190, 110), outline=B, w=4)
            for d in (-1, 1):
                tp.circle(x + d * 8, y - 137, 5, fill=WHITE, outline=B, w=2)
                tp.circle(x + d * 8, y - 137, 2, fill=B)
            tp.arc(x, y - 128, 8, 20, 160, 3, B)
            tp.poly([(x - 5, y - 150), (x - 3, y - 172), (x + 10, y - 184), (x + 16, y - 176), (x + 8, y - 160), (x + 4, y - 150)], fill=(255, 214, 90), outline=B, w=2.6)
        P.notas(tp, t * 0.5, 60, 420, 155, 111, 4, (255, 226, 150), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 180))
        tp.rect(28, 324, 452, 360, fill=(200, 170, 110))
        P.figura(tp, 240, 336, 0.84, (40, 40, 54), pelo=(230, 226, 220), brazos=(60 + 20 * s, 60 - 20 * s), codos=(40, 40), boca=-0.8, falda=None, largo=False, borde=B)
        tp.rect(110, 280, 370, 340, fill=(60, 44, 44), outline=B, w=5, r=6)
        P.teclado(tp, 120, 288, 360, 332, 12, [int(t * 6) % 12, int(t * 8 + 4) % 12], AC, B)
        for i in range(11):
            x = 58 + i * 36.4
            tp.line([(x, 104), (x, 346)], 11, B)
            tp.line([(x, 104), (x, 346)], 5, (180, 186, 200))
        for y in (100, 346):
            tp.rect(44, y - 9, 436, y + 9, fill=(150, 156, 170), outline=B, w=4, r=4)
        tp.rect(150, 110, 330, 144, fill=(255, 236, 180), outline=B, w=4, r=6)
        tp.text(240, 127, "NO TIRAR COMIDA", "arialblack", 14.5, (190, 60, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(90, 100, 170))
        tp.circle(366, 136, 34, fill=(255, 240, 206))
        tp.rect(28, 256, 452, 360, fill=(70, 110, 180))
        for i in range(9):
            x = 50 + (i * 97 + t * 12) % 360
            tp.line([(x, 274 + (i % 5) * 18), (x + 34, 274 + (i % 5) * 18)], 4, (130, 170, 226))
        x, y = 218 + 22 * math.sin(t * 0.7), 276 + 3 * s
        tp.poly(P.suave([(x - 92, y - 18), (x - 104, y - 44), (x - 62, y - 62), (x - 10, y - 58), (x + 44, y - 34), (x + 56, y - 4), (x + 20, y + 20), (x - 50, y + 20)]), fill=WHITE, outline=B, w=5)
        tp.poly(P.suave([(x - 78, y - 26), (x - 70, y - 66), (x - 20, y - 62), (x + 18, y - 30), (x - 10, y - 4), (x - 50, y - 4)]), fill=(232, 238, 248), outline=B, w=3.5)
        cu = [(x + 40, y - 14), (x + 66, y - 40), (x + 56, y - 74), (x + 44, y - 100), (x + 56, y - 122), (x + 76, y - 118)]
        tp.line(cu, 23, B)
        tp.line(cu, 15, WHITE)
        tp.circle(x + 76, y - 118, 13, fill=WHITE, outline=B, w=4)
        tp.poly([(x + 86, y - 124), (x + 112, y - 112), (x + 86, y - 110)], fill=(255, 160, 60), outline=B, w=3)
        tp.circle(x + 79, y - 121, 2.6, fill=B)
        P.notas(tp, t * 0.7, 50, 180, 200, 120, 4, (255, 236, 170), 1.0)


SPEC = P.spec(
    583, "verde", "vals", ['PROHIBIÓ SU', 'OBRA MÁS', 'FAMOSA'], 'Camille', 'propia', '¡LA SUYA!',
    fondos=[(None, 91), ('tortugas', 127), ('miedo', 107)],
    poses=[(None, 'señala'), ('propia', 'susto'), ('Camille', 'explica'), ('tortugas', 'explica'), ('El cisne', 'festeja'), ('animal serias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Camille', 'tortugas', 'SAINT-SAËNS, 1886:', 'ERA UN CHISTE'), ('tortugas', 'miedo', 'TORTUGAS BAILANDO', 'CANCÁN (LENTO)'), ('miedo', 'animal serias', 'SOLO SE PUBLICÓ', 'EL CISNE')],
    preg=('animal serias', '¿Vos qué animal', 'serías?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'pianistas', 'c': 'miedo'})
