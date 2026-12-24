"""364 La música que hacía temblar la tierra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=364, nombre='La música que hacía temblar la tierra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 70),
           texto='¡Tocaron tan fuerte que parecía que la tierra se partía! Fue el día que hicieron rey a Salomón. Sonó la trompeta, y la gente salió atrás de él, tocando flautas. El ruido llegó hasta otra fiesta: la del hermano que quería el trono. ¡Y se fueron todos corriendo! ¿Tu recital más ruidoso?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "1 REYES 1:40", AC)
    g = 0.5 + 0.5 * math.sin(t * 2.2)
    s0 = 3.4 * math.sin(t * 34) * (0.4 + 0.6 * g)
    y0 = 306 + s0
    tp.poly([(24, 356), (24, y0), (206, y0), (222, y0 + 18), (212, y0 + 32), (228, 356)], fill=(150, 104, 66))
    tp.poly([(456, 356), (456, y0), (274, y0), (258, y0 + 16), (270, y0 + 30), (252, 356)], fill=(150, 104, 66))
    tp.poly([(206, y0), (222, y0 + 18), (212, y0 + 32), (228, 356), (252, 356), (270, y0 + 30), (258, y0 + 16), (274, y0)], fill=(16, 10, 14))
    tp.line([(24, y0), (206, y0)], 7, (120, 180, 90))
    tp.line([(274, y0), (456, y0)], 7, (120, 180, 90))
    for i in range(5):
        x = 48 + i * 34
        y = y0 - 7 * abs(math.sin(t * 7 + i))
        P.monigote(tp, x, y, 0.7, ((226, 90, 60), (90, 150, 220), (240, 180, 60), (130, 190, 110), (190, 110, 200))[i], pelo=((40, 28, 22), (120, 60, 30))[i % 2], brazos=(70, 70), pant=((226, 90, 60), (90, 150, 220), (240, 180, 60), (130, 190, 110), (190, 110, 200))[i])
        tp.line([(x - 4, y - 63), (x + 28, y - 50)], 6, (255, 230, 160))
    x = 356
    y = y0 - 4 * abs(math.sin(t * 7))
    tp.poly([(x - 60, y - 18), (x - 54, y - 56), (x + 34, y - 60), (x + 56, y - 92), (x + 78, y - 84), (x + 84, y - 66), (x + 58, y - 56), (x + 44, y - 18)], fill=(150, 130, 120), outline=(12, 14, 20), w=4)
    for d in (-50, -34, 20, 36):
        tp.line([(x + d, y - 22), (x + d + 5 * math.sin(t * 9 + d), y0)], 9, (130, 110, 100))
    for d in (-1, 1):
        tp.line([(x + 60 + d * 4, y - 88), (x + 58 + d * 8, y - 112)], 7, (150, 130, 120))
    P.monigote(tp, x - 8, y - 32, 1.0, (130, 60, 170), pelo=(60, 36, 24), brazos=(40, 130), boca=0.3, pant=(130, 60, 170))
    tp.poly([(x - 27, y - 156), (x - 30, y - 182), (x - 18, y - 170), (x - 8, y - 188), (x + 2, y - 170), (x + 14, y - 182), (x + 11, y - 156)], fill=(255, 210, 80), outline=(12, 14, 20), w=3)
    P.notas(tp, t, 50, 230, 206, 92, 5, AC, 0.7)
    for j in range(3):
        v = (t * 1.4 + j / 3) % 1
        tp.line([(240 + (20 + 60 * v) * math.cos(q), y0 - 4 - (20 + 60 * v) * math.sin(q)) for q in [math.radians(a) for a in range(30, 151, 15)]], 5, P.lerp3((255, 210, 120), CARD, v))


SPEC = P.spec(
    364, "cian", "epica", ['TOCARON TAN', 'FUERTE QUE', 'TEMBLÓ TODO'], 'Fue el', 'partia', '¡TIEMBLA!',
    fondos=[(None, 164), ('Sono', 153), ('El ruido', 112)],
    poses=[(None, 'señala'), ('partia', 'susto'), ('Fue el', 'explica'), ('Sono', 'festeja'), ('El ruido', 'explica'), ('Tu recital', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Fue el', 'Sono', 'SALOMÓN,', 'EL NUEVO REY'), ('Sono', 'El ruido', 'TROMPETA Y', 'MUCHAS FLAUTAS'), ('El ruido', 'Tu recital', 'ARRUINÓ LA', 'OTRA FIESTA')],
    preg=('Tu recital', '¿Tu recital más', 'ruidoso?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
