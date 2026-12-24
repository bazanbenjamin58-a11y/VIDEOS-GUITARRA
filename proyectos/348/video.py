"""348 El rey que se sumó a una banda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=348, nombre='El rey que se sumó a una banda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡El primer rey de Israel se cruzó con una banda, y terminó en el medio! Samuel se lo había avisado a Saúl: vas a ver profetas bajando del cerro, con arpa, pandero, flauta y salterio. Y pasó tal cual. Ese mismo día, dice la Biblia, Dios le cambió el corazón. ¿Vos te sumarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BAJANDO DEL CERRO", AC)
    tp.poly([(24, 358), (24, 196), (110, 202), (456, 336), (456, 358)], fill=(206, 170, 106))
    tp.poly([(24, 358), (24, 216), (106, 222), (456, 350), (456, 358)], fill=(184, 144, 84))
    for x, y in ((70, 330), (150, 336), (232, 344)):
        tp.ellipse(x - 14, y - 7, x + 14, y + 7, fill=(150, 112, 64))

    def suelo(x):
        return 202 + (x - 110) * 134 / 346 if x > 110 else 198
    f = t * 5
    ropas = ((226, 90, 60), (90, 140, 200), (120, 170, 90), (180, 110, 180))
    for i in range(4):
        x = 84 + i * 70 + 8 * math.sin(t * 0.9)
        y = suelo(x) + 6 - 6 * abs(math.sin(f + i))
        P.monigote(tp, x, y, 0.8, ropas[i], pelo=(60, 40, 30), brazos=(70, 70) if i != 1 else (130 + 20 * math.sin(f * 2), 60), boca=0.4 * abs(math.sin(f + i)), pant=ropas[i])
        hx, hy = x + 24, y - 46
        if i == 0:
            tp.line([(hx - 10, hy - 22), (hx - 14, hy + 16), (hx + 12, hy + 16), (hx + 8, hy - 26)], 5, (190, 130, 40))
            for k in range(4):
                tp.line([(hx - 9 + k * 5, hy - 18), (hx - 9 + k * 5, hy + 14)], 2, (250, 240, 210))
        elif i == 1:
            tp.circle(hx - 52, hy - 34, 13, fill=(250, 240, 220), outline=(170, 90, 40), w=4)
        elif i == 2:
            tp.line([(x - 4, y - 74), (x + 34, y - 60)], 7, (240, 220, 160))
        else:
            tp.poly([(hx - 14, hy - 12), (hx + 14, hy - 12), (hx + 20, hy + 14), (hx - 20, hy + 14)], fill=(190, 130, 40), outline=TINTA, w=3)
            for k in range(4):
                tp.line([(hx - 9 + k * 6, hy - 10), (hx - 11 + k * 7, hy + 12)], 2, (250, 240, 210))
    x = 390
    P.monigote(tp, x, 340 - 9 * abs(math.sin(f)), 1.3, (120, 50, 140), pelo=(30, 24, 22), brazos=(150 + 14 * math.sin(f), 150 - 14 * math.sin(f)), boca=0.7, pant=(120, 50, 140))
    P.notas(tp, t, 236, 330, 168, 112, 3, AC, 0.7)
    tp.text(390, 128, "SAÚL", "arialblack", 24, TINTA)


SPEC = P.spec(
    348, "naranja", "folk", ['EL PRIMER REY', 'SE SUMÓ A UNA', 'BANDA'], 'Samuel', 'banda', '¡CON LA BANDA!',
    fondos=[(None, 159), ('Y paso', 112), ('Ese mismo', 124)],
    poses=[(None, 'señala'), ('banda', 'susto'), ('Samuel', 'explica'), ('Y paso', 'explica'), ('Ese mismo', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Samuel', 'Y paso', 'ARPA, PANDERO,', 'FLAUTA Y SALTERIO'), ('Y paso', 'Ese mismo', 'SAÚL SE METIÓ', 'EN EL MEDIO'), ('Ese mismo', 'Vos', 'DIOS LE CAMBIÓ', 'EL CORAZÓN')],
    preg=('Vos', '¿Vos te', 'sumarías?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
