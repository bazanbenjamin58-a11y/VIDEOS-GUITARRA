"""82 Carol of the Bells habla de un pájaro — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=82, nombre="Carol of the Bells habla de un pájaro", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Carol of the Bells, la de Mi pobre angelito, no habla de campanas… ¡habla de una golondrina! Nació en Ucrania como un canto de Año Nuevo: una golondrina anuncia un año lleno de abundancia. Se estrenó en Kiev en mil novecientos dieciséis. ¿La reconocés?",
           sub=SUB_N)

def golondrina(tp, w, h, t, ki):
    tp.rect(0, 0, w, h, fill=(30, 45, 90), r=18)
    for j in range(14):
        x = (j * 41 + 7) % w
        y = (j * 61 + t * 60) % h
        tp.circle(x, y, 3 + j % 2, fill=(230, 235, 255))
    for j, x in enumerate((90, 175)):
        by = 112 + 6 * math.sin(t * 6 + j)
        tp.poly([(x - 32, by + 30), (x - 22, by - 18), (x, by - 34), (x + 22, by - 18), (x + 32, by + 30)],
                fill=DORADO, outline=TINTA, w=4)
        tp.circle(x, by + 38, 9, fill=TINTA)
    tp.line([(48, 62), (220, 172)], 11, ROJO_N)
    a = t * 2.0
    cx, cy = w / 2 + 70 + 100 * math.cos(a), h / 2 + 40 + 55 * math.sin(a)
    fl = math.sin(t * 14)
    nav = (20, 24, 55)
    tp.poly([(cx + 26, cy), (cx + 66, cy - 16), (cx + 46, cy), (cx + 66, cy + 16)], fill=nav)
    tp.ellipse(cx - 36, cy - 13, cx + 36, cy + 13, fill=nav)
    tp.ellipse(cx - 26, cy - 2, cx + 20, cy + 12, fill=(245, 240, 230))
    tp.poly([(cx - 12, cy - 4), (cx + 6, cy - 50 * fl - 8), (cx + 22, cy - 4)], fill=nav)
    tp.circle(cx - 36, cy - 4, 14, fill=nav)
    tp.circle(cx - 40, cy + 5, 6, fill=ROJO_N)
    tp.poly([(cx - 50, cy - 6), (cx - 62, cy - 2), (cx - 50, cy)], fill=DORADO)
    tp.circle(cx - 40, cy - 8, 3, fill=WHITE)
    tp.text(w / 2, h - 36, "UCRANIA · 1916", "arialblack", 34, DORADO)


SPEC = dict(
    num=82, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("CAROL OF THE BELLS", WHITE), ("HABLA DE…", ROJO_N), ("¡UN PÁJARO!", WHITE)],
    gancho_hasta="Nacio",
    error="golondrina",
    sello=("¡GOLONDRINA!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 23), ("Nacio", 16), ("estreno", 36)],
    poses=[(None, "piensa"), ("golondrina", "susto"), ("Nacio", "explica"), ("anuncia", "brazos_arriba"),
           ("estreno", "explica"), ("reconoces", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(golondrina, "Nacio", x=705, w=480, h=400, y=1040),
        tarjeta("Nacio", "estreno", "UCRANIA", "CANTO DE AÑO NUEVO", ROJO_N, s1=52, s2=38, w=580, h=180),
        tarjeta("estreno", "reconoces", "KIEV, 1916", "«SHCHEDRYK»", VERDE_N, s1=52, s2=40, w=540, h=180),
        pregunta_card("reconoces", "¿La reconocés", "de la película?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
