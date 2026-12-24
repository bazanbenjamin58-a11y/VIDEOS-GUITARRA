"""511 El pianista que siguió con una sola mano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=511, nombre='El pianista que siguió con una sola mano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Perdió un brazo en la guerra, y siguió dando conciertos de piano! Paul Wittgenstein perdió el derecho en la Primera Guerra Mundial. Practicó hasta dominar la mano izquierda, y les encargó obras a los mejores. ¡Ravel le escribió un concierto entero para esa mano! ¿Qué habrías hecho vos en su lugar?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.6)
    B = (26, 34, 58)
    P.tit(tp, w, "SOLO LA IZQUIERDA" if c < 0.5 else "PARA LA IZQUIERDA", AC, m=38)
    tp.rect(34, 82, 446, 360, fill=(232, 238, 250))
    tp.rect(34, 322, 446, 360, fill=(190, 160, 140))
    # piano de cola de costado
    tp.poly(P.suave([(222, 176), (300, 160), (400, 168), (436, 200), (430, 236), (222, 236)]), fill=(40, 42, 58), outline=B, w=4)
    tp.poly([(232, 172), (420, 96), (432, 106), (424, 190)], fill=(62, 66, 90), outline=B, w=4)
    tp.line([(318, 168), (330, 136)], 5, (210, 180, 90))
    tp.rect(196, 214, 300, 236, fill=(40, 42, 58), outline=B, w=4)
    for i in range(12):
        on = int(t * 6) % 12 == (i * 5) % 12
        tp.rect(200 + i * 7.6, 204, 207 + i * 7.6, 216, fill=(255, 200, 90) if on else WHITE, outline=B, w=1)
    for x in (240, 404):
        tp.rect(x, 236, x + 12, 330, fill=(40, 42, 58), outline=B, w=3)
        tp.circle(x + 6, 334, 7, fill=(210, 180, 90), outline=B, w=3)
    # banqueta y pianista de perfil
    tp.rect(100, 286, 172, 300, fill=(150, 60, 60), outline=B, w=4, r=5)
    for x in (110, 158):
        tp.rect(x, 300, x + 7, 336, fill=(60, 44, 40))
    m = 2.5 * math.sin(t * 3)
    tp.line([(134, 280), (190, 284), (200, 330)], 25, B)
    tp.line([(134, 280), (190, 284), (200, 328)], 17, (44, 48, 70))
    tp.poly([(196, 324), (226, 326), (226, 338), (190, 338)], fill=B)
    tp.poly(P.suave([(108, 288), (106, 226), (120, 188 + m), (150, 184 + m), (166, 214), (162, 288)]), fill=(52, 58, 88), outline=B, w=5)
    # manga vacía prendida
    tp.poly([(136, 200 + m), (158, 206 + m), (160, 246), (142, 250)], fill=(76, 84, 122), outline=B, w=4)
    tp.circle(151, 246, 4, fill=(250, 210, 90), outline=B, w=2)
    # brazo izquierdo
    q = 9 * math.sin(t * 9)
    tp.line([(140, 206 + m), (176, 236), (222 + q, 206)], 21, B)
    tp.line([(140, 206 + m), (176, 236), (220 + q, 207)], 13, (52, 58, 88))
    tp.circle(226 + q, 202 - 3 * abs(math.sin(t * 12)), 11, fill=(240, 204, 172), outline=B, w=4)
    tp.circle(150, 156 + m, 27, fill=(240, 204, 172), outline=B, w=4)
    tp.poly(P.suave([(124, 160 + m), (122, 138 + m), (140, 124 + m), (166, 128 + m), (176, 142 + m), (158, 142 + m), (142, 146 + m), (136, 162 + m)]), fill=(70, 50, 40), outline=B, w=3)
    tp.circle(164, 154 + m, 3, fill=B)
    tp.arc(166, 162 + m, 7, 30, 120, 3, B)
    # partitura de Ravel
    if c > 0.2:
        z = P.giro(84, 134, 0.92 * smooth(c), -8)
        tp.poly([z(-42, -44), z(42, -44), z(42, 44), z(-42, 44)], fill=(255, 252, 240), outline=B, w=4)
        for i in range(3):
            tp.line([z(-32, -24 + i * 14), z(32, -24 + i * 14)], 2, (150, 150, 170))
            tp.circle(*z(-18 + i * 17, -21 + i * 11), 4, fill=B)
        tp.text(*z(0, 28), "RAVEL", "arialblack", 18 * max(0.3, smooth(c)), AC)
    P.notas(tp, t, 300, 430, 150, 96, 4, AC, 0.75)


SPEC = P.spec(
    511, "azul", "vals", ['PERDIÓ UN BRAZO', 'Y SIGUIÓ', 'CON EL PIANO'], 'Wittgenstein', 'guerra', '¡CON UNA MANO!',
    fondos=[(None, 90), ('Primera', 148), ('Ravel', 142)],
    poses=[(None, 'señala'), ('guerra', 'susto'), ('Wittgenstein', 'explica'), ('Practico', 'explica'), ('Ravel', 'festeja'), ('habrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Wittgenstein', 'Practico', 'PAUL WITTGENSTEIN,', 'PIANISTA'), ('Practico', 'Ravel', 'SOLO LA MANO', 'IZQUIERDA'), ('Ravel', 'habrias', 'UN CONCIERTO', 'PARA ESA MANO')],
    preg=('habrias', '¿Qué habrías', 'hecho vos?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Ravel'})
