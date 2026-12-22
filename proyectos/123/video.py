"""123 Noche de Paz en guitarra — Franz Xaver Gruber, 1818 (dominio público)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

CANCION = dict(
    num=123,
    titulo='NOCHE DE PAZ',
    bajada='NOTA POR NOTA',
    cierre='TOCALA EN NOCHEBUENA',
    bpm=124,
    estilo='balada',
    compas=3,
    cuerpo=(150, 28, 38),
    luces=((30, 60, 140), (20, 96, 84)),
    notas='G3:1.5 A3:.5 G3:1 E3:3 G3:1.5 A3:.5 G3:1 E3:3 D4:2 D4:1 B3:3 C4:2 C4:1 G3:3 A3:2 A3:1 C4:1.5 B3:.5 A3:1 G3:1.5 A3:.5 G3:1 E3:3 A3:2 A3:1 C4:1.5 B3:.5 A3:1 G3:1.5 A3:.5 G3:1 E3:3 D4:2 D4:1 F4:1.5 D4:.5 B3:1 C4:3 E4:3 C4:1 G3:1 E3:1 G3:1.5 F3:.5 D3:1 C3:3',
    acordes='DO:12 SOL:6 DO:6 FA:6 DO:6 FA:6 DO:6 SOL:6 DO:9 SOL:3 DO:3')
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/123 Noche de Paz en guitarra.mp4")
