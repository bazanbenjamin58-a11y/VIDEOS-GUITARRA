"""416 La canción que suena sola en el desierto."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=416, nombre='La canción que suena sola en el desierto', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡Alguien dejó sonando Africa, de Toto, en el medio del desierto! Un artista, Max Siedentopf, puso seis parlantes en el Namib, con energía solar, y un reproductor que solo tiene ese tema. ¿Dónde está? No lo quiso decir. ¿Qué canción dejarías sonando para siempre?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "REPETIR… PARA SIEMPRE", AC, m=35)
    B = (66, 34, 18)
    tp.rect(28, 80, 452, 362, fill=(255, 212, 140))
    tp.rect(28, 80, 452, 128, fill=(255, 190, 120))
    P.rayos(tp, 362, 138, 40, 54 + 5 * math.sin(t * 4), 14, (255, 242, 200), t, 6)
    tp.circle(362, 138, 34, fill=(255, 246, 214))
    D = lambda y, a, f, p, c: tp.poly([(28, 362)] + [(28 + i * 21.2, y + a * math.sin(i * f + p)) for i in range(21)] + [(452, 362)], fill=c)
    D(206, 20, 0.34, 0.4, (240, 160, 88))
    D(244, 16, 0.42, 2.2, (228, 138, 66))
    for j, (x, y, s) in enumerate(((92, 236, 0.8), (232, 218, 0.7), (344, 240, 0.8))):
        for k in range(3):
            u = (t * 0.9 + k / 3 + j * 0.2) % 1
            c = P.lerp3((255, 250, 230), (255, 206, 132), u)
            for a in ((200, 250), (290, 340)):
                tp.arc(x, y - 6, (26 + 38 * u) * s + 8, a[0], a[1], 4, c)
        b = 1 + 0.05 * math.sin(t * 13 + j)
        tp.rect(x - 15 * s, y + 24 * s, x + 15 * s, y + 92 * s, fill=(250, 246, 238), outline=B, w=3)
        tp.rect(x - 26 * s * b, y - 34 * s * b, x + 26 * s * b, y + 26 * s, fill=(46, 44, 56), outline=B, w=3, r=5)
        tp.circle(x, y + 4 * s, 16 * s * b, fill=(120, 124, 140), outline=(20, 20, 28), w=3)
        tp.circle(x, y - 21 * s, 7 * s, fill=(120, 124, 140))
    D(306, 10, 0.5, 1.0, (212, 118, 52))
    f = P.giro(108, 326, 1, -14)
    tp.line([(108, 330), (108, 356)], 7, B)
    tp.poly([f(-62, -24), f(62, -24), f(62, 24), f(-62, 24)], fill=(40, 84, 160), outline=B, w=4)
    for i in range(1, 4):
        tp.line([f(-62 + i * 31, -22), f(-62 + i * 31, 22)], 3, (150, 190, 240))
    tp.line([f(-60, 0), f(60, 0)], 3, (150, 190, 240))
    tp.line([(164, 330), (206, 338), (232, 334)], 5, B)
    tp.rect(230, 302, 420, 354, fill=(250, 246, 238), outline=B, w=5, r=10)
    tp.text(338, 322, "AFRICA", "arialblack", 23, AC)
    p = (t * 0.22) % 1
    tp.rect(300, 338, 404, 344, fill=(226, 214, 200), r=3)
    tp.rect(300, 338, 300 + 104 * p, 344, fill=AC, r=3)
    q = t * 160
    tp.arc(264, 328, 14, q, q + 290, 5, B)
    a = math.radians(q + 290)
    x, y = 264 + 14 * math.cos(a), 328 + 14 * math.sin(a)
    g = P.giro(x, y, 1, q + 290 + 90)
    tp.poly([g(9, 0), g(-5, -8), g(-5, 8)], fill=B)


SPEC = P.spec(
    416, "naranja", "pop", ['DEJÓ SONANDO UN', 'TEMA SIN PARAR', 'EN EL DESIERTO'], 'artista', 'desierto', '¡DESIERTO!',
    fondos=[(None, 94), ('solar', 106), ('Donde', 123)],
    poses=[(None, 'señala'), ('desierto', 'susto'), ('artista', 'explica'), ('solar', 'explica'), ('Donde', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('artista', 'solar', 'MAX SIEDENTOPF:', '6 PARLANTES'), ('solar', 'Donde', 'ENERGÍA SOLAR Y', 'UN SOLO TEMA'), ('Donde', 'Que cancion', 'EL LUGAR EXACTO ES', 'UN SECRETO')],
    preg=('Que cancion', '¿Qué canción', 'dejarías vos?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
