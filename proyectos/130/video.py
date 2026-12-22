"""130 Océanos en guitarra con 4 acordes — estrofa, llevada a Mi menor (solo progresión, sin melodía ni letra)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=130,
    tipo='acordes',
    cierre='TOCALA EN TU IGLESIA',
    compas=4,
    titulo='OCÉANOS',
    bajada='HILLSONG',
    voz=('¡Así se toca Océanos, de Hillsong, con solo cuatro acordes!', 'Guardalo, practicalo, ¡y tocala en tu iglesia!'),
    bpm=66,
    estilo='pop',
    cuerpo=(24, 96, 130),
    luces=((16, 70, 130), (20, 120, 130)),
    acordes='MI_m:4 RE:2 SOL:2 RE:4 DO:4 MI_m:4 RE:2 SOL:2 RE:4 DO:4 ',
    golpes=((0, 'd'), (1.5, 'u'), (2, 'd'), (3, 'd'), (3.5, 'u')))
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/130 Océanos en guitarra con 4 acordes.mp4")
