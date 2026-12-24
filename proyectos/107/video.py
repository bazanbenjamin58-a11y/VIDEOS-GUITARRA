"""107 Torres, el padre de la criolla moderna — historia de la guitarra, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
CAOBA = (100, 40, 25)
DORA = (250, 190, 90)
ABETO = (235, 200, 140)
TINTA = (70, 35, 20)

CFG = dict(num=107, nombre="Tu criolla tiene la forma de Torres", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Tu criolla tiene la forma que definió un carpintero de Almería. Antonio de Torres, a mediados del "
                 "mil ochocientos, agrandó el cuerpo y perfeccionó las varetas en abanico de la tapa. Casi todas las "
                 "criollas de hoy siguen su diseño. ¿La tuya tiene abanico?",
           sub=dict(comun.SUB, hi=DORA, stroke_col=CAOBA, shadow=CAOBA))


def abanico(tp, w, h, t, ki):
    cx, cy = w / 2, 215
    # tapa vista de frente (dos óvalos)
    tp.circle(cx, cy - 75, 95, fill=ABETO, outline=TINTA, w=3)
    tp.circle(cx, cy + 70, 125, fill=ABETO, outline=TINTA, w=3)
    tp.circle(cx, cy - 55, 38, fill=(60, 35, 20))
    k = smooth(ramp(t, 0.3, 1.5))
    n = int(1 + k * 6)
    ox, oy = cx, cy - 5
    for i in range(n):
        a = math.radians(55 + i * 70 / 6)
        tp.line([(ox + 20 * math.cos(a), oy + 20 * math.sin(a)),
                 (ox + 165 * math.cos(a), oy + 165 * math.sin(a))], 7, (170, 110, 60))
    tp.text(cx, 30, "VARETAS EN ABANICO", "arialblack", 30, TINTA)


SPEC = dict(
    num=107, acabado=True, musica="blues",
    tema=dict(barra=CAOBA, num=DORA, num_txt=CAOBA, gancho_borde=CAOBA, card=(252, 244, 230), borde=CAOBA,
              tinta=TINTA, estilo="cuaderno", acento=(180, 70, 40)),
    gancho=[("TU CRIOLLA", WHITE), ("TIENE LA FORMA", DORA), ("DE UN CARPINTERO", WHITE)],
    gancho_hasta="antonio",
    error=None,
    fondos=[(None, 156), ("antonio", 80), ("casi", 98)],
    vivo=True, transicion="circulo", ambiente="hojas",
    poses=[(None, "señala"), ("antonio", "explica"), ("agrando", "explica"), ("casi", "festeja"),
           ("tuya", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(abanico, "casi", x=705, w=480, h=420, y=1040),
        tarjeta("antonio", "casi", "ANTONIO DE TORRES", "ALMERÍA, 1800s", (180, 70, 40), s1=42, s2=46, w=600, h=180),
        tarjeta("casi", "tuya", "CASI TODAS", "SIGUEN SU DISEÑO", (180, 70, 40), s1=50, s2=44, w=580, h=180),
        pregunta_card("tuya", "¿La tuya tiene", "abanico?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
