"""526 Les llevaban la comida para que no pararan."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=526, nombre='Les llevaban la comida para que no pararan', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡A estos músicos les preparaban la comida para que no dejaran su puesto! Fue en la gran Pascua del rey Josías. El templo estaba lleno, y los cantores, los hijos de Asaf, seguían en su lugar. No tuvieron que moverse: sus compañeros se ocuparon de todo. Segundo de Crónicas treinta y cinco. ¿Quién te ceba mate cuando tocás?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.5)
    B = (56, 32, 20)
    P.tit(tp, w, "¡TODO SERVIDO!" if c > 0.5 else "¡NO PAREN!", AC, m=43)
    tp.rect(28, 82, 452, 362, fill=(255, 230, 188))
    for i in range(5):
        x = 44 + i * 98
        tp.rect(x - 14, 96, x + 14, 300, fill=(250, 214, 160), outline=(214, 160, 100), w=3)
        tp.rect(x - 20, 88, x + 20, 100, fill=(240, 190, 80), outline=(200, 140, 60), w=3)
    tp.rect(28, 296, 452, 362, fill=(214, 160, 112))
    tp.rect(28, 296, 452, 304, fill=(190, 134, 88))
    ropa = ((244, 240, 230), (110, 150, 200), (220, 110, 90))
    for i, x in enumerate((92, 222, 352)):
        y = 330
        s = math.sin(t * 6 + i * 1.4)
        q = 2.5 * math.sin(t * 3 + i)
        tp.poly(P.suave([(x - 36, y), (x - 30, y - 82), (x - 12, y - 106), (x + 12, y - 106), (x + 30, y - 82), (x + 36, y)]), fill=ropa[i], outline=B, w=5)
        tp.circle(x + q, y - 130, 24, fill=((214, 160, 118), (236, 190, 150), (180, 122, 84))[i], outline=B, w=4)
        tp.poly(P.suave([(x - 24 + q, y - 130), (x - 17 + q, y - 106), (x + q, y - 95), (x + 17 + q, y - 106), (x + 24 + q, y - 130), (x + 9 + q, y - 120), (x - 9 + q, y - 120)]), fill=((70, 48, 40), (120, 80, 50), (30, 26, 28))[i], outline=B, w=2)
        tp.poly(P.suave([(x - 27 + q, y - 134), (x - 23 + q, y - 156), (x + q, y - 163), (x + 23 + q, y - 156), (x + 27 + q, y - 134), (x + q, y - 143)]), fill=((200, 70, 60), (240, 190, 80), (90, 140, 110))[i], outline=B, w=4)
        for d in (-1, 1):
            tp.circle(x + d * 8 + q, y - 130, 2.8, fill=B)
        g = abs(math.sin(t * 5 + i))
        tp.ellipse(x - 5 + q, y - 114 - 3 * g, x + 5 + q, y - 112 + 4 * g, fill=(130, 30, 40))
        if i == 1:
            for d in (-1, 1):
                a = 12 + 12 * abs(s)
                tp.line([(x + d * 26, y - 84), (x + d * 42, y - 62), (x + d * a, y - 62)], 17, B)
                tp.line([(x + d * 26, y - 84), (x + d * 42, y - 62), (x + d * a, y - 62)], 10, ropa[i])
                tp.ellipse(x + d * a - 5, y - 84, x + d * a + 5, y - 40, fill=(250, 206, 80), outline=B, w=3)
            if abs(s) < 0.3:
                P.rayos(tp, x, y - 62, 28, 38, 8, AC, t, 4)
        else:
            f = P.giro(x + 2, y - 52, 0.9, -6 + 3 * s)
            tp.line([f(-26, -34), f(-22, 14), f(0, 28), f(22, 14), f(26, -34)], 13, B)
            tp.line([f(-26, -34), f(-22, 14), f(0, 28), f(22, 14), f(26, -34)], 7, (190, 120, 60))
            tp.line([f(-32, -34), f(32, -34)], 11, B)
            tp.line([f(-31, -34), f(31, -34)], 5, (230, 170, 80))
            for e in range(5):
                am = 2 * math.sin(t * 40 + e) if abs(s) > 0.5 else 0
                tp.line([f(-14 + e * 7, -30), f(-14 + e * 7 + am, -4), f(-10 + e * 5, 20)], 2.4, WHITE if i else (250, 240, 200))
            for d in (-1, 1):
                hh = f(d * 12 + 8 * s * d, -6)
                tp.line([(x + d * 26, y - 84), (x + d * 40, y - 58), hh], 16, B)
                tp.line([(x + d * 26, y - 84), (x + d * 40, y - 58), hh], 9, ropa[i])
                tp.circle(hh[0], hh[1], 7, fill=((214, 160, 118), (236, 190, 150), (180, 122, 84))[i], outline=B, w=3)
        P.nota(tp, x + 38 + 6 * math.sin(t * 2 + i), 168 - 50 * ((t * 0.6 + i * 0.33) % 1), 0.75, AC)
        # la bandeja que llega
        if TT:
            u = max(0, min(1, (t - TT["x"] + 0.3 - i * 0.5) / 0.6))
        else:
            u = max(0, min(1, c * 1.6 - i * 0.25))
        if u > 0.01:
            bx, by = x + (1 - smooth(u)) * 70, 342
            if bx < 408:
                tp.ellipse(bx - 40, by - 4, bx + 40, by + 13, fill=(200, 132, 70), outline=B, w=4)
                tp.poly(P.suave([(bx - 30, by + 2), (bx - 26, by - 13), (bx - 10, by - 17), (bx + 4, by - 11), (bx + 6, by + 2)]), fill=(236, 180, 100), outline=B, w=3)
                for e in range(3):
                    tp.line([(bx - 21 + e * 8, by - 12), (bx - 18 + e * 8, by - 4)], 2.4, (190, 124, 60))
                for (a, b) in ((14, -2), (24, -2), (19, -10), (28, -9), (23, -17)):
                    tp.circle(bx + a, by + b, 5.4, fill=(130, 70, 150), outline=B, w=2)


SPEC = P.spec(
    526, "naranja", "folk", ['LES LLEVABAN', 'LA COMIDA PARA', 'QUE NO PARARAN'], 'Pascua', 'comida', '¡NO PAREN!',
    fondos=[(None, 153), ('templo', 164), ('companeros', 162)],
    poses=[(None, 'señala'), ('comida', 'susto'), ('Pascua', 'explica'), ('cantores', 'explica'), ('companeros', 'festeja'), ('ceba', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pascua', 'cantores', 'LA PASCUA DEL', 'REY JOSÍAS'), ('cantores', 'companeros', 'LOS HIJOS DE ASAF,', 'EN SU PUESTO'), ('companeros', 'ceba', '2 CRÓNICAS 35:15,', '¡TODO SERVIDO!')],
    preg=('ceba', '¿Quién te ceba', 'mate al tocar?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'companeros'})
