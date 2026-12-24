"""700 El video que dejó chico al contador."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=700, nombre='El video que dejó chico al contador', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 80),
           texto='¡Este video dejó chico al contador de YouTube! Gangnam Style, del surcoreano Psy. El contador llegaba hasta dos mil ciento cuarenta y siete millones, y nadie imaginó que eso podía quedar corto. ¡Quedó corto! En dos mil catorce lo agrandaron: ahora aguanta más de nueve trillones de vistas. Nueve, con dieciocho ceros atrás. ¿Cuántas de esas vistas son tuyas?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("q", "e"), 2.3)
    B = (20, 40, 56)
    P.tit(tp, w, ("¡A GALOPAR!", "¡CRAC!", "NUEVE Y 18 CEROS")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(255, 170, 190))
        for i in range(12):
            a = i * math.pi / 6 + t * 0.3
            tp.poly([(min(446, max(34, p_)), min(360, max(82, q_))) for p_, q_ in ((240, 230), (240 + 330 * math.cos(a), 230 + 330 * math.sin(a)), (240 + 330 * math.cos(a + 0.26), 230 + 330 * math.sin(a + 0.26)))], fill=(255, 200, 120))
        tp.rect(34, 336, 446, 360, fill=(240, 120, 150))
        for x, e, f in ((102, 0.7, 1), (378, 0.7, 2), (240, 1.0, 0)):
            j = abs(math.sin(t * 6 + f))
            y = 350 - 15 * j * e
            c = (80, 180, 220) if f == 0 else (WHITE if f == 1 else (120, 200, 110))
            P.figura(tp, x, y, e, c, pelo=(30, 26, 30), brazos=(-30, -30), codos=(-30, -30), boca=0.8, falda=None, largo=False, pant=(40, 40, 60), lentes=False, borde=B)
            h = y - 162 * e
            for d in (-1, 1):
                tp.ellipse(x + d * 13 * e - 12 * e, h - 10 * e, x + d * 13 * e + 12 * e, h + 9 * e, fill=(20, 20, 26), outline=B, w=2 * e)
            tp.line([(x - 26 * e, h - 5 * e), (x + 26 * e, h - 5 * e)], 4 * e, B)
            g = 8 * math.sin(t * 12 + f) * e
            for d in (-1, 1):
                p_ = [(x + d * 32 * e, y - 122 * e), (x + d * 42 * e, y - 88 * e), (x - d * 7 * e, y - 94 * e + g)]
                tp.line(p_, 24 * e, B)
                tp.line(p_, 16 * e, c)
                tp.circle(*p_[-1], 10 * e, fill=(244, 206, 170), outline=B, w=3 * e)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(30, 40, 70))
        r = 4 * math.sin(t * 40)
        tp.rect(48 + r, 178, 432 + r, 268, fill=(16, 18, 28), outline=(200, 210, 226), w=7, r=10)
        n = "2147483647"
        for i, c in enumerate(n):
            x = 74 + i * 37 + r
            q = P.giro(x, 223, 1, (0 if i < 6 else (-12, 14, -9, 18)[i - 6]))
            tp.poly([q(-16, -31), q(16, -31), q(16, 31), q(-16, 31)], fill=(230, 60, 60), outline=B, w=3)
            tp.text(q(0, 0)[0], q(0, 0)[1] + (0 if i < 6 else 7 * math.sin(t * 9 + i)), c, "arialblack", 35, WHITE)
        tp.line([(300, 170), (322, 200), (306, 224), (334, 250), (320, 276)], 6, (255, 230, 120))
        for i in range(7):
            u = (t * 1.1 + i / 7) % 1
            a = -2.6 + i * 0.7
            tp.poly([(324 + (30 + 90 * u) * math.cos(a) + p_, 214 + (30 + 34 * u) * math.sin(a) + q_) for p_, q_ in ((-7, 0), (0, -8), (8, 2), (1, 7))], fill=(255, 206, 90), outline=B, w=2)
        tp.text(240, 130, "¡NO ENTRA MÁS!", "arialblack", 30, (255, 220, 110))
        tp.text(240, 316, "LÍMITE ALCANZADO", "arialblack", 22, (230, 240, 250))
    else:
        tp.rect(34, 82, 446, 360, fill=(30, 40, 70))
        m_ = min(18, int(P.tramo(t, TT, "e", 2.6, 2.8) * 20))
        tp.text(72, 170, "9", "arialblack", 74, (255, 220, 90))
        for i in range(18):
            x, y = 134 + (i % 9) * 34, 150 + (i // 9) * 44
            on = i < m_
            tp.ellipse(x - 13, y - 17, x + 13, y + 17, outline=(90, 220, 255) if on else (70, 84, 120), w=8)
        tp.poly([(210, 244), (210, 324), (280, 284)], fill=(230, 50, 50))
        tp.rect(170, 232, 316, 340, outline=(230, 50, 50), w=9, r=22)
        for d in (-1, 1):
            for i in range(2):
                q = (243 + d * (110 + i * 34), 286 + 5 * math.sin(t * 5 + i))
                tp.circle(q[0], q[1] - 16, 11, fill=(244, 206, 170), outline=B, w=3)
                tp.poly([(q[0] - 14, q[1] + 30), (q[0] - 10, q[1] - 4), (q[0] + 10, q[1] - 4), (q[0] + 14, q[1] + 30)], fill=((255, 150, 170), (120, 200, 110))[i], outline=B, w=3)


SPEC = P.spec(
    700, "cian", "pop", ['ESTE VIDEO', 'DEJÓ CHICO AL', '¡CONTADOR!'], 'Gangnam', 'contador', '¿¡TANTO!?',
    fondos=[(None, 99), ('El contador', 111), ('En dos mil', 86)],
    poses=[(None, 'señala'), ('contador', 'susto'), ('Gangnam', 'explica'), ('El contador', 'explica'), ('Quedo corto', 'susto'), ('En dos mil', 'explica'), ('dieciocho', 'festeja'), ('Cuantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Gangnam', 'Quedo corto', 'GANGNAM STYLE,', 'DE PSY'), ('Quedo corto', 'Nueve, con', 'SE PASÓ DEL', 'LÍMITE EN 2014'), ('Nueve, con', 'Cuantas', 'AHORA AGUANTA', '9 TRILLONES')],
    preg=('Cuantas', '¿Cuántas de esas', 'vistas son tuyas?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'q': 'Quedó corto', 'e': 'Nueve, con'})
