"""241 Dos Oscar y no lee música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=241, nombre='Dos Oscar y no lee música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 60),
           texto='¡Ganó dos Oscar, y no sabe leer música! Gustavo Santaolalla, argentino, compone todo de oído. Con una guitarra y un ronroco, que es como un charango grande, hizo la música de Secreto en la Montaña y de Babel. ¡Dos años seguidos, dos estatuillas! ¿Vos leés música, o tocás de oído?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TODO DE OÍDO", COLOR)
    for j, (x, a) in enumerate(((92, "2006"), (388, "2007"))):
        g = 0.5 + 0.5 * math.sin(t * 3 + j * 3)
        P.rayos(tp, x, 178, 74, 90 + 8 * g, 12, (255, 224, 140), t * (1 if j else -1), 5)
        oro, osc = (246, 200, 80), (190, 138, 36)
        tp.circle(x, 120, 16, fill=oro, outline=osc, w=3)
        tp.poly([(x - 26, 142), (x + 26, 142), (x + 19, 192), (x + 12, 248), (x - 12, 248), (x - 19, 192)], fill=oro, outline=osc, w=4)
        tp.line([(x, 164), (x, 244)], 5, osc)
        tp.line([(x - 18, 166), (x + 18, 166)], 5, osc)
        tp.rect(x - 34, 248, x + 34, 262, fill=osc, r=4)
        tp.rect(x - 38, 262, x + 38, 296, fill=(60, 48, 34), outline=osc, w=3, r=4)
        tp.text(x, 279, a, "arialblack", 21, COLOR)
    f = P.giro(240, 214, 1, 10 + 4 * math.sin(t * 4))
    tp.poly([f(-8, -30), f(-8, -88), f(8, -88), f(8, -30)], fill=(96, 58, 34), outline=WHITE, w=3)
    tp.poly([f(-17, -86), f(-15, -132), f(15, -132), f(17, -86)], fill=(130, 80, 44), outline=WHITE, w=3)
    pts = [f((44 + 9 * math.cos(2 * a)) * math.sin(a) * (0.82 if math.cos(a) > 0 else 1), 18 - 52 * math.cos(a)) for a in [i * math.pi / 18 for i in range(37)]]
    tp.poly(pts, fill=(206, 134, 66), outline=WHITE, w=4)
    tp.circle(*f(0, 4), 13, fill=(46, 28, 18))
    for d in (-8, -3, 3, 8):
        tp.line([f(d, -126), f(d, 50)], 1.5, (240, 236, 220))
    for x in range(8):
        a = 22 + (x * 62 + t * 40) % 496 - 30
        if 22 < a < 420:
            tp.rect(a, 314, a + 40, 350, fill=(190, 170, 130), r=4)
    for y in (308, 356):
        tp.line([(22, y), (458, y)], 6, (90, 76, 50))


SPEC = P.spec(
    241, "oro", "milonga", ['GANÓ DOS OSCAR', 'Y NO SABE', 'LEER MÚSICA'], 'Gustavo', 'leer musica', '¡DE OÍDO!',
    fondos=[(None, 104), ('ronroco', 79), ('seguidos', 91)],
    poses=[(None, 'señala'), ('leer musica', 'susto'), ('Gustavo', 'explica'), ('ronroco', 'explica'), ('seguidos', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Gustavo', 'ronroco', 'GUSTAVO', 'SANTAOLALLA'), ('ronroco', 'seguidos', 'GUITARRA', 'Y RONROCO'), ('seguidos', 'Vos', 'DOS AÑOS SEGUIDOS,', 'DOS ESTATUILLAS')],
    preg=('Vos', '¿Leés música o', 'tocás de oído?'),
    lado='der', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
