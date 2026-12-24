"""307 El autor que perdió La cumparsita."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=307, nombre='El autor que perdió La cumparsita', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 62),
           texto='¡El autor del tango más famoso lo vendió, y perdió la plata en las carreras! Gerardo Matos Rodríguez era un estudiante uruguayo, de unos veinte años. Escribió La cumparsita como marcha, para una comparsa de carnaval. Después peleó años para recuperar los derechos. ¿Te la sabés en guitarra?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA CUMPARSITA", AC)
    tp.rect(30, 326, 450, 350, fill=(196, 150, 96))
    for i in range(9):
        x = 36 + (i * 52 - t * 210) % 412
        tp.line([(x, 338), (min(x + 20, 446), 338)], 5, (150, 104, 60))
    tp.line([(30, 296), (450, 296)], 7, WHITE)
    for i in range(6):
        x = 34 + (i * 80 - t * 210) % 412
        tp.line([(x, 292), (x, 326)], 7, WHITE)

    def caballo(x, y, s, col, crin, num, f):
        c = t * 13 + f
        y += 6 * s * math.sin(c)
        for j, (dx, fa) in enumerate(((-34, 0.0), (-26, 0.7), (28, 2.6), (36, 3.3))):
            q = 0.75 * math.sin(c + fa)
            rx, ry = x + (dx + 26 * math.sin(q)) * s, y + (18 + 26 * math.cos(q)) * s
            q2 = q - 0.7 * max(0, math.cos(c + fa))
            tp.line([(x + dx * s, y + 10 * s), (rx, ry), (rx + 22 * math.sin(q2) * s, ry + 22 * math.cos(q2) * s)], 9 * s, TINTA if j % 3 else crin)
        tp.poly([(x - 44 * s, y - 8 * s), (x - 74 * s, y - 16 * s + 5 * math.sin(c)), (x - 82 * s, y + 6 * s), (x - 46 * s, y + 4 * s)], fill=crin)
        tp.ellipse(x - 50 * s, y - 24 * s, x + 46 * s, y + 24 * s, fill=col, outline=TINTA, w=4)
        tp.poly([(x + 22 * s, y - 16 * s), (x + 58 * s, y - 60 * s), (x + 98 * s, y - 46 * s), (x + 94 * s, y - 32 * s), (x + 66 * s, y - 34 * s), (x + 46 * s, y + 8 * s)], fill=col, outline=TINTA, w=4)
        tp.line([(x + 22 * s, y - 20 * s), (x + 54 * s, y - 60 * s)], 9 * s, crin)
        tp.poly([(x + 54 * s, y - 60 * s), (x + 58 * s, y - 76 * s), (x + 68 * s, y - 58 * s)], fill=col, outline=TINTA, w=3)
        tp.circle(x + 74 * s, y - 46 * s, 3.4 * s, fill=TINTA)
        tp.rect(x - 22 * s, y - 24 * s, x + 14 * s, y + 6 * s, fill=WHITE, outline=TINTA, w=3, r=4)
        tp.text(x - 4 * s, y - 9 * s, num, "arialblack", 22 * s, AC)
    caballo(196 + 26 * math.sin(t * 1.1), 200, 0.95, (120, 74, 44), (60, 36, 22), "1", 0)
    caballo(262 + 34 * math.sin(t * 0.8 + 2), 252, 1.15, (222, 206, 176), (120, 90, 60), "7", 2)
    for j in range(6):
        u = (t * 0.6 + j / 6) % 1
        f = P.giro(176 - 146 * u, 112 + 60 * math.sin(j * 2.2) * 0.5 + 60 * u + 18 * math.sin(t * 5 + j), 1, 40 * math.sin(t * 4 + j))
        if u < 0.94:
            tp.poly([f(-20, -11), f(20, -11), f(20, 11), f(-20, 11)], fill=(128, 176, 104), outline=(60, 100, 50), w=3)
            tp.circle(*f(0, 0), 6, fill=(214, 236, 190))


SPEC = P.spec(
    307, "lacre", "milonga", ['VENDIÓ EL TANGO', 'MÁS FAMOSO Y', 'LO PERDIÓ TODO'], 'Gerardo', 'plata', '¡PERDIÓ TODO!',
    fondos=[(None, 143), ('Escribio', 144), ('Despues', 115)],
    poses=[(None, 'señala'), ('plata', 'susto'), ('Gerardo', 'explica'), ('Escribio', 'festeja'), ('Despues', 'explica'), ('Te la', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Gerardo', 'Escribio', 'UN ESTUDIANTE', 'DE MONTEVIDEO'), ('Escribio', 'Despues', 'NACIÓ COMO MARCHA', 'DE CARNAVAL'), ('Despues', 'Te la', 'AÑOS PELEANDO', 'POR SUS DERECHOS')],
    preg=('Te la', '¿Te la sabés', 'en guitarra?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
