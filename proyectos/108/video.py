"""108 288 músicos en 24 turnos — Biblia, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from tema_biblia import *
TT = {}

CFG = dict(num=108, nombre="288 músicos en 24 turnos", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="David organizó… ¡doscientos ochenta y ocho músicos para el templo! Los dividió en veinticuatro "
                 "turnos de doce, y sortearon el orden. Tocaban címbalos, arpas y liras. Está en Primera de Crónicas "
                 "veinticinco. ¿Vos te anotarías en algún turno?",
           sub=SUB)


def turnos(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.1, 1.6))
    m = int(k * 24)
    for i in range(24):
        c, r = i % 6, i // 6
        x = 55 + c * ((w - 110) / 5)
        y = 70 + r * 70
        on = i < m
        tp.circle(x, y, 24, fill=DORADO if on else (225, 210, 180), outline=TINTA, w=2)
        if on:
            tp.text(x, y, "12", "arialblack", 20, TINTA)
    tp.text(w / 2, h - 40, "24 × 12 = 288", "arialblack", 42, TERRA)


SPEC = dict(
    num=108, acabado=True, musica="pop", tema=TEMA,
    gancho=[("DAVID ORGANIZÓ", WHITE), ("¡288 MÚSICOS!", DORADO), ("PARA EL TEMPLO", WHITE)],
    gancho_hasta="dividio",
    error="ochenta",
    sello=("¡288!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 164), ("dividio", 153), ("tocaban", 95)],
    vivo=True, transicion="circulo", ambiente="notas",
    poses=[(None, "señala"), ("ochenta", "festeja"), ("dividio", "explica"), ("tocaban", "brazos_arriba"),
           ("cronicas", "explica"), ("anotarias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(turnos, "tocaban", x=705, w=480, h=420, y=1040),
        tarjeta("dividio", "tocaban", "24 TURNOS", "DE 12 MÚSICOS", TERRA, s1=52, s2=44, w=560, h=180),
        tarjeta("tocaban", "anotarias", "CÍMBALOS, ARPAS", "1 CRÓNICAS 25", TERRA, s1=44, s2=46, w=580, h=180),
        pregunta_card("anotarias", "¿Te anotarías", "en algún turno?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
