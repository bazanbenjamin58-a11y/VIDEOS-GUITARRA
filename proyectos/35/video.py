"""35 Zurdo: mirá esto antes de comprar — voz Kore."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun
from comun import PINK, GREEN, RED, NAVY, WHITE

CFG = dict(num=35, nombre="Zurdo, mirá esto antes de comprar", voz="Kore", rate="+12%", max_voz=31.5, max_dur=33.5,
           tail=0.9,
           texto="Si sos zurdo, un error muy común es comprar una guitarra de diestro y aprender con ella a la fuerza. "
                 "Antes de pagar, agarrala con las dos manos y probá el mástil como si fuera tuya: si la mano que "
                 "aprieta el mástil queda incómoda o no llega a las cuerdas, no es tu guitarra, aunque suene bien. Y si "
                 "te dan ganas de dar vuelta una diestra, primero preguntá en la tienda si tiene modelos para zurdos. "
                 "No hay una sola respuesta, pero sí una regla: probá antes de comprar.",
           sub=comun.SUB)

SPEC = dict(
    fondos=[(None, 38), ("agarrala", 19), ("tienda", 40)],
    poses=[("zurdo", "explica"), ("pagar", "explica"), ("incomoda", "encoge"), ("vuelta", "piensa"),
           ("pregunta", "señala_arriba"), ("respuesta", "explica"), ("regla", "festeja")],
    toca=[("diestro", "pagar", "crema"), ("agarrala", "incomoda", "crema"), ("regla", None, "crema")],
    gira=[("agarrala", -1), ("incomoda", 1), ("regla", -1)],
    caras=[("diestro", "pagar", "preocupa"), ("incomoda", ("guitarra", 1), "preocupa"), ("regla", None, "feliz")],
    cards=[
        dict(a="error", b="pagar", x=640, y=500, w=600, h=210, ang=-2, icon=("check", False), icon_right=True,
             i="fuerza", shadow=RED, sfx="buzz",
             lines=[("Error común:", 34, RED), ("guitarra de diestro", 32, NAVY), ("a la fuerza", 32, NAVY)]),
        dict(a="pagar", b="vuelta", x=620, y=460, w=600, h=160, ang=2, icon=("txt", "!", PINK), shadow=PINK,
             lines=[("Antes de pagar:", 36, NAVY), ("probala en tus manos", 32, PINK)]),
        dict(a="incomoda", b="vuelta", x=680, y=660, w=580, h=160, ang=-2, icon=("txt", "?", RED), shadow=RED,
             lines=[("¿Incómoda?", 40, NAVY), ("¿No llegás a las cuerdas?", 24, NAVY)]),
        dict(a=("guitarra", 1), b="vuelta", x=680, y=860, w=580, h=160, ang=2, icon=("check", False), icon_right=True,
             shadow=RED, sfx="buzz", lines=[("No es tu guitarra", 36, RED), ("aunque suene bien", 28, NAVY)]),
        dict(a="vuelta", b="regla", x=600, y=470, w=560, h=170, ang=-2, icon=("guitar", "crema"), shadow=NAVY,
             lines=[("¿Dar vuelta", 40, NAVY), ("una diestra?", 40, NAVY)]),
        dict(a="pregunta", b="regla", x=640, y=710, w=620, h=170, ang=2, icon=("check", True), icon_right=True,
             shadow=GREEN, sfx="ding", lines=[("Preguntá por", 36, NAVY), ("modelos para zurdos", 30, GREEN)]),
        dict(a="regla", b=None, x=560, y=520, w=620, h=230, ang=-2, shadow=PINK,
             lines=[("PROBÁ", 76, PINK), ("ANTES DE COMPRAR", 44, NAVY)]),
    ],
)


def setup(ctx):
    comun.setup(ctx, SPEC)


def frame(ctx, t):
    img, p, J = comun.base(ctx, t)
    comun.draw_cards(ctx, t, img)
    return img, comun.camera(t)


def audio(ctx):
    return comun.audio(ctx)
