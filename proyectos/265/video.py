"""265 La canción que dura un segundo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=265, nombre='La canción que dura un segundo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡La canción más corta del mundo dura un segundo! Se llama You Suffer, es de Napalm Death, y está en el libro Guinness. En uno coma tres segundos entran cuatro palabras y un golpe de guitarra. En lo que dura este video… ¡entraría más de diez veces! ¿Te la sacás?')


def dibujo(tp, w, h, t, ki):
    n = int(t / 1.316) + 1
    u = (t / 1.316) % 1
    P.tit(tp, w, "1,3 SEGUNDOS", COLOR)
    P.rayos(tp, 150, 216, 108, 116 + 8 * (1 - u), 16, COLOR, 0, 6)
    tp.rect(138, 88, 162, 108, fill=(200, 206, 216), outline=WHITE, w=3, r=4)
    tp.circle(150, 216, 100, fill=(240, 244, 238), outline=COLOR, w=9)
    pts = [(150, 216)] + [(150 + 84 * math.sin(q * u * 2 * math.pi / 24), 216 - 84 * math.cos(q * u * 2 * math.pi / 24)) for q in range(25)]
    tp.poly(pts, fill=(190, 240, 110))
    for i in range(12):
        a = i * math.pi / 6
        tp.line([(150 + 76 * math.sin(a), 216 - 76 * math.cos(a)), (150 + 88 * math.sin(a), 216 - 88 * math.cos(a))], 4, (40, 50, 40))
    a = u * 2 * math.pi
    tp.line([(150, 216), (150 + 76 * math.sin(a), 216 - 76 * math.cos(a))], 8, ROJO)
    tp.circle(150, 216, 10, fill=ROJO)
    z = 1 + 0.35 * max(0, 1 - u * 5)
    tp.text(362, 150, "YA SONÓ", "arialblack", 29, WHITE)
    tp.text(362, 218, str(n), "arialblack", 84 * z, COLOR)
    tp.text(362, 284, "VEZ" if n == 1 else "VECES", "arialblack", 29, WHITE)
    P.vibra(tp, 40, 440, 340, 13 * math.exp(-u * 4), t, 6, COLOR)


SPEC = P.spec(
    265, "lima", "rock", ['ESTA CANCIÓN', 'DURA', 'UN SEGUNDO'], 'llama', 'segundo', '¡YA TERMINÓ!',
    fondos=[(None, 103), ('Guinness', 96), ('video', 82)],
    poses=[(None, 'señala'), ('segundo', 'susto'), ('llama', 'explica'), ('Guinness', 'explica'), ('video', 'festeja'), ('sacas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('llama', 'coma', 'YOU SUFFER,', 'NAPALM DEATH'), ('coma', 'video', 'CUATRO PALABRAS', 'Y UN GOLPE'), ('video', 'sacas', 'EN ESTE VIDEO ENTRA', 'MÁS DE 10 VECES')],
    preg=('sacas', '¿Te la', 'sacás?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
