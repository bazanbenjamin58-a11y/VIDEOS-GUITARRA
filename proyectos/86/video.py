"""86 La Biblia te pide que toques bien — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=86, nombre="La Biblia te pide que toques bien", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="La Biblia te pide que toques bien. Literal: el Salmo treinta y tres, verso tres, dice: Cántenle una canción nueva, toquen con destreza. No alcanza con tocar con ganas: también hay que practicar. ¿Cuántas horas le metés por semana?",
           sub=SUB)

def metronomo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "SALMO 33:3", "arialblack", 40, TERRA)
    guitar(tp, w / 2 - 80, h / 2 + 46, 0.5, -55, "crema")
    mx, my = w - 112, h / 2 + 30
    tp.poly([(mx - 56, my + 100), (mx - 28, my - 96), (mx + 28, my - 96), (mx + 56, my + 100)], fill=MADERA,
            outline=TINTA, w=5)
    tp.rect(mx - 30, my + 40, mx + 30, my + 86, fill=(240, 228, 200), r=6)
    a = math.radians(26 * math.sin(t * math.pi * 2))
    px, py = mx, my + 70
    tp.line([(px, py), (px + 150 * math.sin(a), py - 150 * math.cos(a))], 6, (235, 235, 235))
    tp.circle(px + 105 * math.sin(a), py - 105 * math.cos(a), 12, fill=DORADO, outline=TINTA, w=3)
    tp.text(w / 2, h - 30, "¡A PRACTICAR!", "arialblack", 36, TINTA)


SPEC = dict(
    num=86, acabado=True, musica="rock", tema=TEMA,
    gancho=[("LA BIBLIA", WHITE), ("TE PIDE", DORADO), ("¡QUE TOQUES BIEN!", WHITE)],
    gancho_hasta="Salmo",
    error="destreza",
    sello=("¡CON DESTREZA!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 81), ("Salmo", 107), ("alcanza", 114)],
    vivo=True, transicion="circulo", ambiente="luces",
    poses=[(None, "señala"), ("Salmo", "explica"), ("destreza", "brazos_arriba"), ("alcanza", "explica"),
           ("Cuantas", "señala")],
    toca=[("practicar", "Cuantas", "crema")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(metronomo, "Salmo", x=705, w=480, h=400, y=1050),
        tarjeta("Salmo", "alcanza", "SALMO 33:3 (NVI)", "«TOQUEN CON DESTREZA»", TERRA, s1=44, s2=34, w=620, h=180),
        tarjeta("alcanza", "Cuantas", "GANAS + PRÁCTICA", "= DESTREZA", TERRA, s1=44, s2=46, w=580, h=180),
        pregunta_card("Cuantas", "¿Cuántas horas", "practicás por semana?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
