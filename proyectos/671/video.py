"""671 Castañuelas: macho y hembra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=671, nombre='Castañuelas: macho y hembra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 76),
           texto='¡Las castañuelas vienen en pareja: macho y hembra! El macho es más grave, va en la mano izquierda y marca el ritmo. La hembra es más aguda, va en la derecha, y hace el repiqueteo. ¿Y el nombre? Viene de castaña, ¡porque se parecen! Y cuentan que los fenicios ya las tocaban hace tres mil años. ¿Probaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "f"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("ÉL Y ELLA", "¡SE PARECEN!", "¡TACA-TACA A BORDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cast(x, y, e, ab, c, c2, cara=0):
        for d in (-1, 1):
            z = P.giro(x, y, e, d * ab)
            P0 = P.suave([z(d * 6, -58), z(d * 30, -44), z(d * 38, -8), z(d * 34, 30), z(d * 18, 54), z(d * 3, 44), z(d * 3, -40)])
            tp.poly(P0, fill=c if d < 0 else c2, outline=B, w=5 * e)
        tp.line([(x - 13 * e, y - 54 * e), (x, y - 70 * e), (x + 13 * e, y - 54 * e)], 7 * e, (200, 40, 50))
        tp.circle(x, y - 72 * e, 7 * e, fill=(255, 206, 70), outline=B, w=3 * e)
        if cara:
            for d in (-1, 1):
                q = P.giro(x, y, e, d * ab)(d * 18, -10)
                tp.circle(*q, 5.4 * e, fill=WHITE, outline=B, w=2 * e)
                tp.circle(q[0], q[1] + 1, 2.4 * e, fill=B)
                if cara == 2:
                    for j in (-1, 0, 1):
                        tp.line([(q[0] + j * 4 * e, q[1] - 6 * e), (q[0] + j * 7 * e, q[1] - 12 * e)], 2.4 * e, B)
            if cara == 1:
                q = (x, y + 14 * e)
                for d in (-1, 1):
                    tp.poly([(q[0], q[1]), (q[0] + d * 12 * e, q[1] - 6 * e), (q[0] + d * 26 * e, q[1] + 2 * e), (q[0] + d * 12 * e, q[1] + 5 * e)], fill=B)
            else:
                tp.ellipse(x - 9 * e, y + 12 * e, x + 9 * e, y + 22 * e, fill=(230, 60, 80), outline=B, w=2 * e)
    if k == 0:
        for i, (x0, c) in enumerate(((44, (180, 210, 236)), (245, (255, 206, 206)))):
            tp.rect(x0, 82, x0 + 201, 360, fill=c)
        a1 = 9 * max(0, math.sin(t * 6)) + 2
        a2 = 9 * max(0, math.sin(t * 22)) + 2
        cast(144, 224, 1.12, a1, (120, 70, 44), (140, 84, 54), 1)
        cast(346, 220, 0.94, a2, (196, 110, 70), (212, 128, 84), 2)
        tp.text(144, 316, "GRAVE", "arialblack", 27, (40, 80, 150))
        tp.text(144, 344, "IZQUIERDA", "arialblack", 18, B)
        tp.text(346, 316, "AGUDA", "arialblack", 27, (200, 40, 90))
        tp.text(346, 344, "DERECHA", "arialblack", 18, B)
        tp.line([(245, 82), (245, 360)], 5, WHITE)
        if a1 < 3:
            tp.text(144, 112, "¡TAC!", "arialblack", 25, (40, 80, 150))
        tp.text(346, 112, "TIRIRÍ", "arialblack", 21 + 2 * s, (200, 40, 90))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(255, 226, 180))
        for i in range(6):
            u = (t * 0.25 + i / 6) % 1
            x, y = 70 + i * 68 + 14 * math.sin(t * 2 + i), 92 + 230 * u
            z = P.giro(x, y, 1, 40 * math.sin(t * 2 + i))
            tp.poly([z(0, -12), z(9, 0), z(0, 12), z(-9, 0)], fill=((230, 140, 50), (210, 90, 40))[i % 2])
        x, y = 134, 226 + 3 * s
        tp.poly(P.suave([(x, y - 66), (x + 34, y - 44), (x + 58, y - 4), (x + 48, y + 38), (x, y + 50), (x - 48, y + 38), (x - 58, y - 4), (x - 34, y - 44)]), fill=(130, 66, 36), outline=B, w=6)
        tp.poly(P.suave([(x - 46, y + 30), (x, y + 18), (x + 46, y + 30), (x + 30, y + 46), (x, y + 50), (x - 30, y + 46)]), fill=(220, 180, 130), outline=B, w=4)
        tp.poly([(x - 34, y - 6), (x - 22, y - 34), (x - 15, y - 32), (x - 26, y - 2)], fill=(190, 120, 80))
        tp.text(240, 226, "=", "arialblack", 48, (200, 40, 50))
        cast(346, 228, 1.1, 3 + 6 * max(0, math.sin(t * 9)), (120, 70, 44), (140, 84, 54))
        tp.text(134, 322, "CASTAÑA", "arialblack", 24, B)
        tp.text(346, 322, "CASTAÑUELA", "arialblack", 22, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(160, 214, 236))
        tp.circle(396, 122, 24, fill=(255, 226, 120))
        o = 5 * math.sin(t * 1.6)
        for i in range(2):
            y0 = 300 + i * 26
            tp.poly([(44, 360)] + [(44 + j * 13.4, y0 + 6 * math.sin(j * 0.8 + t * 2 + i * 1.6)) for j in range(31)] + [(446, 360)], fill=((60, 130, 190), (40, 104, 166))[i]) if i == 0 else None
        z = P.giro(244, 270 + o, 1, 2 * math.sin(t * 1.3))
        tp.line([z(0, 20), z(0, -170)], 11, B)
        tp.poly([z(-78, -156), z(78, -156), z(86, -64), z(0, -52), z(-86, -64)], fill=(140, 50, 140), outline=B, w=5)
        for d in (-52, 0, 52):
            tp.poly([z(d - 11, -155), z(d + 11, -155), z(d + 12, -58), z(d - 12, -58)], fill=(240, 220, 200))
        tp.poly([z(-150, -20), z(-128, 34), z(120, 34), z(156, -36), z(132, -2), z(-126, -2)], fill=(160, 96, 56), outline=B, w=6)
        tp.circle(*z(136, 6), 8, fill=WHITE, outline=B, w=3)
        tp.circle(*z(137, 6), 3.4, fill=B)
        for i, d in enumerate((-92, -30, 36, 92)):
            x, y = z(d, -20)
            y -= 4 * abs(math.sin(t * 6 + i))
            for q in (-1, 1):
                tp.line([(x + q * 9, y + 14), (x + q * 21, y - 12)], 9, B)
                tp.line([(x + q * 9, y + 14), (x + q * 21, y - 12)], 5, (200, 146, 106))
                g = 4 + 5 * abs(math.sin(t * 12 + i))
                for r in (-1, 1):
                    zz = P.giro(x + q * 22, y - 22, 1, r * g)
                    tp.poly([zz(r, -9), zz(r * 9, -5), zz(r * 9, 7), zz(r, 10)], fill=(120, 70, 44), outline=B, w=2)
            tp.circle(x, y - 2, 14, fill=(200, 146, 106), outline=B, w=3)
            tp.poly([(x - 13, y + 1), (x + 13, y + 1), (x + 9, y + 14), (x, y + 18), (x - 9, y + 14)], fill=(40, 30, 30))
            tp.ellipse(x - 4, y + 4, x + 4, y + 10, fill=(200, 60, 60))
        tp.poly([(44, 360)] + [(44 + j * 13.4, 318 + 6 * math.sin(j * 0.8 + t * 2.4 + 1.6)) for j in range(31)] + [(446, 360)], fill=(40, 104, 166))


SPEC = P.spec(
    671, "rojo", "milonga", ['CASTAÑUELAS:', 'HAY MACHO', 'Y HEMBRA'], 'El macho', 'pareja', '¿¡MACHO Y HEMBRA!?',
    fondos=[(None, 156), ('Y el nombre', 85), ('Y cuentan', 163)],
    poses=[(None, 'señala'), ('pareja', 'susto'), ('El macho', 'explica'), ('La hembra', 'explica'), ('Y el nombre', 'susto'), ('se parecen', 'festeja'), ('Y cuentan', 'explica'), ('Probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El macho', 'Y el nombre', 'GRAVE: IZQUIERDA', 'AGUDA: DERECHA'), ('Y el nombre', 'Y cuentan', 'VIENE DE', 'CASTAÑA'), ('Y cuentan', 'Probaste', '¿DE LOS FENICIOS?', '3000 AÑOS')],
    preg=('Probaste', '¿Probaste', 'alguna vez?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'Y el nombre', 'f': 'Y cuentan que'})
