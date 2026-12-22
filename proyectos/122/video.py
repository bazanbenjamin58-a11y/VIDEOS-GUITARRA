"""122 Sublime Gracia en guitarra — melodía tradicional "New Britain" (1829, dominio público), en Sol, primera posición."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mastil_video import hacer

RE, MI, SOL, LA, SI, RE2 = (4, 0), (4, 2, "DEDO 2"), (3, 0), (3, 2, "DEDO 2"), (2, 0), (2, 3, "DEDO 3")
n = lambda *xs: [(d, *nota) for d, nota in xs]
CANCION = dict(
    num=122, titulo="SUBLIME GRACIA", bajada="SOLO USÁS 2 TRASTES", cierre="GUARDALO Y PRACTICALO", bpm=92,
    notas=n((1, RE), (2, SOL), (.5, SI), (.5, SOL), (2, SI), (1, LA), (2, SOL), (1, MI), (2, RE),
            (1, RE), (2, SOL), (.5, SI), (.5, SOL), (2, SI), (1, LA), (5, RE2),
            (1, SI), (1.5, RE2), (.5, SI), (.5, RE2), (.5, SI), (2, SOL), (1, RE), (1.5, MI), (.5, SOL), (.5, SOL), (.5, MI), (2, RE),
            (1, RE), (2, SOL), (.5, SI), (.5, SOL), (2, SI), (1, LA), (3, SOL)),
    acordes=[(7, "SOL"), (3, "DO"), (3, "SOL"), (3, "SOL"), (3, "MI m"), (6, "RE"),
             (6, "SOL"), (3, "DO"), (3, "SOL"), (3, "MI m"), (2, "SOL"), (1, "RE"), (3, "SOL")])
if __name__ == "__main__":
    hacer(CANCION, sys.argv[1] if len(sys.argv) > 1 else "listos/122 Sublime Gracia en guitarra.mp4")
