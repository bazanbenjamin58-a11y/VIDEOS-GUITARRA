"""105 Do-Re-Mi salió de un himno — música, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from tema_biblia import *
TT = {}

CFG = dict(num=105, nombre="Do Re Mi salió de un himno", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Do, re, mi… ¡salieron de un himno! Hace casi mil años, el monje Guido de Arezzo tomó la primera "
                 "sílaba de cada verso de un himno a San Juan: ut, re, mi, fa, sol, la. Después el ut pasó a llamarse "
                 "do. ¿Vos sabías de dónde venían?",
           sub=SUB)


def himno(tp, w, h, t, ki):
    versos = (("UT", " queant laxis"), ("RE", "sonare fibris"), ("MI", "ra gestorum"),
              ("FA", "muli tuorum"), ("SOL", "ve polluti"), ("LA", "bii reatum"))
    for i, (a, b) in enumerate(versos):
        k = smooth(ramp(t, 0.15 * i, 0.15 * i + 0.4))
        if k <= 0:
            continue
        y = 50 + i * 50
        tp.text(110, y, a, "arialblack", 40, TERRA)
        tp.text(300, y, b, "georgia_i", 32, TINTA)
    if t > 1.3:
        tp.line([(75, 64), (145, 36)], 7, ROJO_N)
        tp.text(w / 2, 362, "UT → DO", "arialblack", 44, ROJO_N)


SPEC = dict(
    num=105, acabado=True, musica="pop", tema=TEMA,
    gancho=[("DO, RE, MI…", WHITE), ("SALIERON DE", DORADO), ("¡UN HIMNO!", WHITE)],
    gancho_hasta="hace",
    error="himno",
    sello=("¡UN HIMNO!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 157), ("hace", 108), ("despues", 107)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[(None, "señala"), ("himno", "festeja"), ("hace", "explica"), ("verso", "explica"),
           ("despues", "señala_arriba"), ("venian", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(himno, "despues", x=705, w=480, h=420, y=1040),
        tarjeta("hace", "verso", "GUIDO DE AREZZO", "HACE CASI 1.000 AÑOS", TERRA, s1=44, s2=38, w=600, h=180),
        tarjeta("despues", "venian", "EL «UT»", "PASÓ A SER «DO»", TERRA, s1=52, s2=44, w=560, h=180),
        pregunta_card("venian", "¿Sabías de", "dónde venían?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
