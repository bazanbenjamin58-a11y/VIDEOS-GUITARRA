"""376 Cómo hacer chillar la guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=376, nombre='Cómo hacer chillar la guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 74),
           texto='¿Cómo hacen los rockeros para que la guitarra chille? Agarrá la púa bien cortita, que casi no asome. Cuando pegás, rozá la cuerda con el costado del pulgar, apenas. Con distorsión, ¡sale un chillido! Movés la mano un centímetro, y cambia la nota. ¿Te salió, o seguís peleando?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡QUE CHILLE!", AC)
    c = (t * 1.1) % 1
    y0 = 256
    hit = c > 0.35
    g = max(0, 1 - (c - 0.35) / 0.65) if hit else 0
    tp.line([(26, y0)] + [(26 + k * 10.75, y0 + 15 * g * math.sin(k * 0.95 + t * 60) * math.sin(math.pi * k / 40)) for k in range(41)], 7, (255, 236, 190))
    d = -22 * (1 - smooth(min(1, c / 0.35))) + (16 * smooth(min(1, (c - 0.35) * 4)) if hit else 0)
    x, y = 232, y0 - 6 + d
    if hit:
        for i in range(9):
            q = i * 2 * math.pi / 9 + 0.3
            r0, r1 = 24 + 40 * (1 - g), 34 + 74 * (1 - g)
            tp.line([(x + 8 + r0 * math.cos(q), y0 + r0 * math.sin(q)), (x + 8 + r1 * math.cos(q), y0 + r1 * math.sin(q))], 7, P.lerp3(CARD, (255, 214, 90), g))
        s = 26 + 22 * g
        tp.text(362, 170 - 26 * (1 - g), "¡IIIH!", "arialblack", s, P.lerp3((120, 100, 60), (255, 214, 90), g))
    f = P.giro(x, y, 1, 14)
    tp.poly([f(-22, -34), f(22, -34), f(16, -10), f(0, 10), f(-16, -10)], fill=(226, 60, 70), outline=(24, 18, 10), w=3)
    tp.poly(P.suave([f(-104, -128), f(-30, -120), f(24, -84), f(38, -44), f(24, -20), f(2, -16), f(-24, -30), f(-60, -56), f(-116, -70)]), fill=(236, 188, 150), outline=(24, 18, 10), w=4)
    tp.poly(P.suave([f(24, -76), f(38, -48), f(28, -24), f(10, -26), f(10, -56)]), fill=(250, 220, 196), outline=(24, 18, 10), w=2)
    tp.text(240, 334, "PÚA + PULGAR A LA VEZ", "arialblack", 26, WHITE)


SPEC = P.spec(
    376, "oro", "rock", ['¿CÓMO HACEN', 'CHILLAR LA', 'GUITARRA?'], 'Agarra', 'chille', '¡IIIIH!',
    fondos=[(None, 103), ('Con distorsion', 96), ('Moves', 87)],
    poses=[(None, 'señala'), ('chille', 'susto'), ('Agarra', 'explica'), ('Con distorsion', 'festeja'), ('Moves', 'explica'), ('Te salio', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Agarra', 'Con distorsion', 'PÚA CORTITA +', 'ROCE DEL PULGAR'), ('Con distorsion', 'Moves', 'CON DISTORSIÓN', 'SALE EL CHILLIDO'), ('Moves', 'Te salio', '1 CENTÍMETRO,', 'OTRA NOTA')],
    preg=('Te salio', '¿Te salió, o', 'seguís peleando?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
