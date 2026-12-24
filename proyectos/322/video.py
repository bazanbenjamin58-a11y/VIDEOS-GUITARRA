"""322 La banda del Titanic."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=322, nombre='La banda del Titanic', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Siguieron tocando mientras el Titanic se hundía! Eran ocho músicos, dirigidos por el violinista Wallace Hartley. Tocaron en cubierta para calmar a la gente, y ninguno se salvó. El violín de Hartley apareció en un altillo, en dos mil seis. ¡Lo subastaron por novecientas mil libras! ¿Vos hubieras seguido tocando?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ABRIL DE 1912", AC)
    for j in range(18):
        k = 0.5 + 0.5 * math.sin(t * 3 + j * 1.9)
        tp.circle(44 + (j * 97) % 396, 88 + (j * 41) % 110, 1.4 + 1.8 * k, fill=(220, 236, 255))
    a = -9 - 7 * (0.5 - 0.5 * math.cos(t * 0.8))
    f = P.giro(226, 240 + 10 * math.sin(t * 0.8), 1, a)
    for i in range(4):
        x = -86 + i * 48
        tp.poly([f(x, -84), f(x + 24, -84), f(x + 28, -40), f(x - 2, -40)], fill=(226, 150, 60), outline=(20, 24, 34), w=3)
        tp.poly([f(x, -84), f(x + 24, -84), f(x + 25, -70), f(x - 1, -70)], fill=(30, 34, 46))
        for j in range(2):
            u = (t * 0.5 + j / 2 + i * 0.2) % 1
            px, py = f(x + 12, -92)
            if py - 40 * u > 72:
                tp.circle(px + 16 * u, py - 40 * u, 5 + 9 * u, fill=P.lerp3((120, 130, 150), CARD, u))
    tp.poly([f(-128, -42), f(118, -42), f(126, -8), f(-134, -8)], fill=(238, 240, 246), outline=(20, 24, 34), w=3)
    tp.poly([f(-172, -8), f(160, -8), f(140, 46), f(-150, 46)], fill=(44, 50, 70), outline=(150, 160, 184), w=4)
    tp.line([f(-170, -4), f(158, -4)], 5, (226, 180, 80))
    for i in range(11):
        tp.circle(*f(-116 + i * 22, -26), 5, fill=(255, 220, 110))
        tp.circle(*f(-128 + i * 25, 14), 5, fill=(255, 220, 110))
    P.notas(tp, t, 330, 420, 200, 116, 2, WHITE, 0.7)
    P.notas(tp, t + 0.8, 50, 90, 200, 116, 2, WHITE, 0.7)
    for j, c in enumerate(((52, 110, 170), (34, 80, 138), (20, 54, 104))):
        yb = 268 + j * 26
        tp.poly([(24, 358)] + [(24 + i * 14.4, yb + 6 * math.sin(i * 0.6 + t * (1.6 + 0.5 * j) + j * 2)) for i in range(31)] + [(456, 358)], fill=c)


SPEC = P.spec(
    322, "cian", "vals", ['EL TITANIC SE', 'HUNDÍA Y ELLOS', 'TOCABAN IGUAL'], 'Eran', 'hundia', '¡SIGUIERON!',
    fondos=[(None, 136), ('Tocaron en', 131), ('violin de', 114)],
    poses=[(None, 'señala'), ('hundia', 'susto'), ('Eran', 'explica'), ('Tocaron en', 'explica'), ('Lo subastaron', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eran', 'Tocaron en', 'OCHO MÚSICOS Y', 'WALLACE HARTLEY'), ('Tocaron en', 'violin de', 'TOCABAN PARA', 'CALMAR A LA GENTE'), ('violin de', 'Vos', 'SU VIOLÍN APARECIÓ', 'EN UN ALTILLO')],
    preg=('Vos', '¿Hubieras seguido', 'tocando?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
