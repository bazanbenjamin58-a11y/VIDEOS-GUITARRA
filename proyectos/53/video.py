"""53 David y el arpa — sección "Historias de la Biblia", música folk, tarjetas de pergamino."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL
from formato36 import tarjeta, cta_card
TT = {}
TINTA = (70, 40, 20)
DORADO = (214, 160, 60)
TERRA = (180, 80, 40)
MADERA = (150, 95, 50)

CFG = dict(num=53, nombre="David y el arpa", voz="Charon", rate="+6%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿David tocaba el arpa? ¡Casi! La Biblia cuenta que, cuando el rey Saúl estaba atormentado, David "
                 "tocaba y Saúl se calmaba. Está en Primera de Samuel, capítulo dieciséis. Pero el instrumento, en "
                 "hebreo, se llama kinnor: una lira chica, de madera, que se llevaba en brazos, como una guitarra. "
                 "Mandáselo a ese amigo que toca para calmarse.",
           sub=dict(comun.SUB, hi=(255, 196, 90), stroke_col=(60, 30, 12), shadow=(60, 30, 12)))


def lira(tp, w, h, t, ki):
    tp.text(w * 0.72, 60, "KINNOR", "arialblack", 48, TERRA)
    cx, by = w * 0.3, h - 22
    tp.rect(cx - 90, by - 90, cx + 90, by, fill=MADERA, outline=TINTA, w=5, r=26)           # caja
    tp.line([(cx - 70, by - 80), (cx - 105, by - 205)], 16, MADERA)                           # brazos
    tp.line([(cx + 70, by - 80), (cx + 95, by - 215)], 16, MADERA)
    tp.line([(cx - 120, by - 200), (cx + 112, by - 218)], 14, TINTA)                          # yugo
    for j in range(5):
        x0 = cx - 40 + j * 20
        top = by - 205 - 4 * j
        vib = 3 * math.sin(t * 30 + j) * (0.5 + 0.5 * math.sin(t * 2))
        tp.line([(x0, by - 40), (x0 + 6 + vib, top)], 3, (240, 225, 190))
    tp.text(w * 0.72, h / 2 - 20, "lira chica", "arialblack", 34, TINTA)
    tp.text(w * 0.72, h / 2 + 30, "de madera", "arialblack", 34, TINTA)
    kk = pop(t, TT["brazos"] - 0.1, 0.3)
    if kk > 0:
        tp.text(w * 0.72, h / 2 + 80, "en brazos", "arialblack", 34 * kk, TERRA)


SPEC = dict(
    num=53,
    acabado=True,
    musica="folk",
    tema=dict(barra=(95, 52, 25), num=DORADO, num_txt=(50, 25, 10), gancho_borde=(70, 38, 18), card=(242, 228, 196),
              borde=(120, 75, 35), tinta=TINTA, estilo="pergamino", acento=TERRA),
    gancho=[("¿DAVID TOCABA", DORADO), ("EL ARPA?", WHITE)],
    gancho_hasta="Biblia",
    error="Casi",
    sello=("¡CASI!", (225, 130, 30)),
    sello_sfx="chime",
    fondos=[(None, 94), ("Samuel", 95), ("kinnor", 123)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[("Casi", "encoge"), ("Biblia", "explica"), ("calmaba", "señala_arriba"), ("instrumento", "explica"),
           ("Mandaselo", "señala")],
    toca=[("guitarra", "Mandaselo", "criolla")],
    caras=[("Casi", None, "feliz")],
    cards=[
        tarjeta("Biblia", "instrumento", "1 Samuel 16:23", "SAÚL SE CALMABA", TERRA, s1=44, s2=42,
                w=620, h=180),
        dict(a="instrumento", b="Mandaselo", x=570, y=600, w=620, h=360, ang=-1.5, shadow=TERRA, draw=lira),
        cta_card("Mandaselo", "a ese amigo que", "toca para calmarse"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(brazos="brazos"))
