"""
generar_pixel_art.py
--------------------
Genera todos los gráficos pixel art de la interfaz (íconos, destellos, fondo,
ícono de la aplicación) a partir de matrices de caracteres. No hay imágenes
externas: cada sprite está definido aquí y se escala con "vecino más cercano"
para conservar los píxeles nítidos.

Uso:   python assets/generar_pixel_art.py      (también regenera recursos.qrc)
Luego: pyside6-rcc assets/recursos.qrc -o ui/recursos_rc.py
(build/build_win.bat ya hace ambos pasos).
"""

import math
from pathlib import Path

from PIL import Image

carpetaAssets = Path(__file__).resolve().parent
carpetaIconos = carpetaAssets / "iconos"
carpetaDestellos = carpetaAssets / "destellos"
carpetaFondos = carpetaAssets / "fondos"

# Paleta (basada en la sugerida: Snow, Pastel Petal, Electric Rose,
# Dark Raspberry, Rich Mahogany + acentos lavanda/cian/menta retro)
paleta = {
    "k": (58, 15, 36),       # contorno oscuro (mahogany suavizado)
    "o": (137, 35, 91),      # Dark Raspberry
    "p": (241, 2, 145),      # Electric Rose
    "r": (255, 105, 185),    # rosa medio
    "l": (255, 202, 228),    # Pastel Petal
    "s": (255, 243, 242),    # Snow
    "w": (255, 255, 255),
    "v": (205, 190, 250),    # lavanda
    "V": (128, 112, 220),    # periwinkle (contorno de destellos)
    "c": (150, 234, 250),    # cian
    "C": (60, 180, 214),     # cian oscuro
    "m": (196, 246, 220),    # menta
    "g": (46, 170, 110),     # verde
    "y": (255, 233, 168),    # mantequilla
}


def desdeMatriz(filas: list, mapaColores: dict | None = None) -> Image.Image:
    """Convierte una lista de cadenas en una imagen RGBA de 1 px por carácter."""
    colores = dict(paleta)
    if mapaColores:
        colores.update(mapaColores)
    alto, ancho = len(filas), max(len(f) for f in filas)
    imagen = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    for y, fila in enumerate(filas):
        for x, caracter in enumerate(fila):
            if caracter in colores:
                imagen.putpixel((x, y), colores[caracter] + (255,))
    return imagen


def escalar(imagen: Image.Image, factor: int) -> Image.Image:
    return imagen.resize((imagen.width * factor, imagen.height * factor), Image.NEAREST)


def guardarIcono(imagen: Image.Image, nombre: str, factorBase: int = 2) -> None:
    """Guarda nombre.png (x factorBase) y nombre@2x.png (x 2*factorBase)."""
    escalar(imagen, factorBase).save(carpetaIconos / f"{nombre}.png")
    escalar(imagen, factorBase * 2).save(carpetaIconos / f"{nombre}@2x.png")


# ---------------------------------------------------------------------------
# Sprites
# ---------------------------------------------------------------------------

destelloGrande = [
    "......V......",
    ".....VwV.....",
    ".....VcV.....",
    "....VwlcV....",
    "...VVlwmVV...",
    ".VVcwwwwlcVV.",
    "VwlcwwwwwmlwV",
    ".VVmlwwwwcVV.",
    "...VVcwlVV...",
    "....VlcwV....",
    ".....VmV.....",
    ".....VwV.....",
    "......V......",
]

destelloChico = [
    "...V...",
    "..VwV..",
    ".VwcwV.",
    "VwclwmV",
    ".VwmwV.",
    "..VwV..",
    "...V...",
]

# Variante rosa de los destellos
mapaDestelloRosa = {"V": paleta["o"], "c": paleta["l"], "m": paleta["r"], "l": paleta["l"]}

corazon = [
    ".oo...oo.",
    "owro.orro",
    "owrrorrro",
    "orrrrrrpo",
    ".orrrrpo.",
    "..orrpo..",
    "...opo...",
    "....o....",
]

corazonVacio = [
    ".oo...oo.",
    "ollo.ollo",
    "olllolllo",
    "olllllllo",
    ".ollllll.",
    "..ollllo.",
    "...olo...",
    "....o....",
]

papelera = [
    "....oooo....",
    ".oooooooooo.",
    ".ollllllllo.",
    ".oooooooooo.",
    "..olrlrlro..",
    "..olrlrlro..",
    "..olrlrlro..",
    "..olrlrlro..",
    "..olrlrlro..",
    "..olrlrlro..",
    "..oooooooo..",
    "............",
]

disquete = [
    "ooooooooooo.",
    "opvvvvvkvpoo",
    "opvvvvvkvppo",
    "opvvvvvvvppo",
    "oppppppppppo",
    "oppppppppppo",
    "opwwwwwwwwpo",
    "opwllllllwpo",
    "opwwwwwwwwpo",
    "opwllllllwpo",
    "opwwwwwwwwpo",
    "oooooooooooo",
]

palomita = [
    "............",
    "..........oo",
    ".........omo",
    "........omo.",
    ".oo....omo..",
    ".omo..omo...",
    "..omoomo....",
    "...ommo.....",
    "....oo......",
    "............",
    "............",
    "............",
]

reproducir = [
    "............",
    "..oo........",
    "..owoo......",
    "..ollloo....",
    "..ollllloo..",
    "..olllllllo.",
    "..olllllllo.",
    "..ollllloo..",
    "..ollloo....",
    "..oloo......",
    "..oo........",
    "............",
]

detener = [
    "............",
    "............",
    "..oooooooo..",
    "..owllllll..",
    "..olllllll..",
    "..olllllll..",
    "..olllllll..",
    "..olllllll..",
    "..olllllll..",
    "..oooooooo..",
    "............",
    "............",
]


def corregirDetener(filas: list) -> list:
    """Cierra el contorno derecho del cuadro de 'detener'."""
    resultado = []
    for fila in filas:
        if fila.startswith("..o") and fila[3] in "wl":
            fila = fila[:9] + "o" + fila[10:]
        resultado.append(fila)
    return resultado


def computadora() -> Image.Image:
    """Computadora retro rosa con carita (32x32), ícono de la aplicación."""
    imagen = Image.new("RGBA", (32, 32), (0, 0, 0, 0))

    def rect(x1, y1, x2, y2, color):
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                imagen.putpixel((x, y), paleta[color] + (255,))

    # Monitor
    rect(3, 2, 28, 22, "k")
    rect(4, 3, 27, 21, "l")
    rect(25, 3, 27, 21, "r")           # sombra derecha
    rect(4, 19, 27, 21, "r")           # sombra inferior
    rect(4, 3, 24, 3, "s")             # brillo superior
    # Pantalla
    rect(7, 5, 22, 17, "k")
    rect(8, 6, 21, 16, "c")
    rect(8, 6, 21, 6, "w")
    rect(8, 7, 8, 16, "w")
    # Carita
    rect(11, 9, 11, 11, "k")
    rect(18, 9, 18, 11, "k")
    rect(10, 13, 10, 13, "k")
    rect(19, 13, 19, 13, "k")
    rect(11, 14, 18, 14, "k")
    rect(12, 12, 12, 12, "p")          # chapitas
    rect(17, 12, 17, 12, "p")
    # Botón de encendido
    rect(23, 19, 24, 20, "p")
    # Cuello
    rect(12, 22, 19, 24, "k")
    rect(13, 22, 18, 23, "r")
    # Base
    rect(5, 24, 26, 29, "k")
    rect(6, 25, 25, 28, "l")
    rect(6, 27, 25, 28, "r")
    rect(8, 26, 15, 26, "o")           # ranura de disquete
    rect(22, 26, 23, 26, "p")
    return imagen


def fondoPuntos() -> Image.Image:
    """Mosaico de puntos tipo semitono para el fondo de la ventana."""
    tamano = 28
    fondo = paleta["s"] + (255,)
    punto = (255, 221, 236, 255)
    puntoChico = (250, 232, 243, 255)
    imagen = Image.new("RGBA", (tamano, tamano), fondo)
    for y in range(4, 7):
        for x in range(4, 7):
            imagen.putpixel((x, y), punto)
    for y in range(18, 20):
        for x in range(18, 20):
            imagen.putpixel((x, y), puntoChico)
    return imagen


def generarCuadrosDestello() -> None:
    """Cuadros de animación (escala creciente/decreciente) en dos colores."""
    for nombreVariante, mapa in (("lila", None), ("rosa", mapaDestelloRosa)):
        grande = desdeMatriz(destelloGrande, mapa)
        chico = desdeMatriz(destelloChico, mapa)
        cuadros = [escalar(chico, 1), escalar(chico, 2), escalar(grande, 2), escalar(grande, 3)]
        for indice, cuadro in enumerate(cuadros):
            cuadro.save(carpetaDestellos / f"destello_{nombreVariante}_{indice}.png")


def generarIcoAplicacion(imagen: Image.Image) -> None:
    tamanos = [16, 24, 32, 48, 64, 128, 256]
    imagenGrande = imagen.resize((256, 256), Image.NEAREST)
    imagenGrande.save(carpetaAssets / "icon.ico", sizes=[(t, t) for t in tamanos])



# ---------------------------------------------------------------------------
# Botones funcionales de barra de título y de la barra de tareas
# ---------------------------------------------------------------------------

def botonTitulo(glifo: str) -> list:
    """Botón 9x9: '_' minimizar, 'o' maximizar, 'r' restaurar, 'x' cerrar."""
    filas = [list("ooooooooo")] + [list("olllllllo") for _ in range(7)] + [list("ooooooooo")]
    if glifo == "_":
        for x in range(2, 7):
            filas[6][x] = "o"
    elif glifo == "o":
        for x in range(2, 7):
            filas[2][x] = filas[6][x] = "o"
        for y in range(2, 7):
            filas[y][2] = filas[y][6] = "o"
    elif glifo == "r":
        # Dos cuadros de 3x3 traslapados en una esquina
        for (x0, y0) in ((4, 2), (2, 4)):
            for k in range(3):
                filas[y0][x0 + k] = filas[y0 + 2][x0 + k] = "o"
                filas[y0 + k][x0] = filas[y0 + k][x0 + 2] = "o"
    elif glifo == "x":
        for i in range(5):
            filas[2 + i][2 + i] = "p"
            filas[2 + i][6 - i] = "p"
    return ["".join(f) for f in filas]


iconoAjustes = [
    "..ooo.......",
    "ooopoooooooo",
    "..ooo.......",
    "............",
    "........ooo.",
    "ooooooooopoo",
    "........ooo.",
    "............",
    ".....ooo....",
    "oooooopooooo",
    ".....ooo....",
    "............",
]

iconoLista = [
    "............",
    ".pp.ooooooo.",
    ".pp.ooooooo.",
    "............",
    "............",
    ".pp.ooooo...",
    ".pp.ooooo...",
    "............",
    "............",
    ".pp.oooooo..",
    ".pp.oooooo..",
    "............",
]

iconoLupa = [
    "............",
    "..ooo.......",
    ".owwco......",
    "owcccco.....",
    "occccco.....",
    "occccco.....",
    ".occcoo.....",
    "..oooooo....",
    "......ooo...",
    ".......ooo..",
    "........ooo.",
    ".........oo.",
]

iconoHex = [
    "oooooooooooo",
    "okkkkkkkkkko",
    "okpkpkpkpkko",
    "okkkkkkkkkko",
    "okpkkpkpkpko",
    "okkkkkkkkkko",
    "okppkkpkppko",
    "okkkkkkkkkko",
    "oooooooooooo",
    "....oooo....",
    "..oooooooo..",
    "............",
]

iconoBarras = [
    "............",
    "....ooo.....",
    "....opo.....",
    "....opo.ooo.",
    "....opo.opo.",
    "ooo.opo.opo.",
    "opo.opo.opo.",
    "opo.opo.opo.",
    "opo.opo.opo.",
    "opo.opo.opo.",
    "oooooooooooo",
    "............",
]

# ---------------------------------------------------------------------------
# Tipos de red (tarjetas del selector de red), 16x16
# ---------------------------------------------------------------------------

redCable = [
    "................",
    "..oooooooooooo..",
    "..ollllllllllo..",
    "..olkkkkkkkklo..",
    "..olykykykyklo..",
    "..olkkkkkkkklo..",
    "..olkkkkkkkklo..",
    "..ollkkkkkkllo..",
    "..olllkkkklllo..",
    "..ollllllllllo..",
    "..oooooooooooo..",
    "......oooo......",
    "......olpo......",
    "......olpo......",
    "......olpo......",
    "......oooo......",
]

redCasa = [
    "................",
    ".......oo.......",
    "......oppo......",
    ".....oppppo.....",
    "....oppppppo....",
    "...oppppppppo...",
    "..oppppppppppo..",
    ".oooooooooooooo.",
    "...ollllllllo...",
    "...olccllpplo...",
    "...olccllpplo...",
    "...olllllpplo...",
    "...olllllpplo...",
    "...oooooooooo...",
    "................",
    "................",
]

redNube = [
    "................",
    "................",
    "......VVVV......",
    ".....VwwwwV.....",
    "...VVVwwwwwwV...",
    "..VwwwwwwwwwwV..",
    ".VwwwwwwwwwwwwV.",
    ".VwwwwwwwwwwwvV.",
    ".VvwwwwwwwwwvvV.",
    "..VvvvvvvvvvvV..",
    "...VVVVVVVVVV...",
    "................",
    "................",
    "................",
    "................",
    "................",
]


def redInalambrica() -> list:
    """Abanico Wi-Fi: tres arcos y un punto (generado por distancia)."""
    tamano = 16
    centroX, centroY = 7.5, 13.5
    filas = []
    for y in range(tamano):
        fila = ""
        for x in range(tamano):
            dx, dy = x - centroX, y - centroY
            distancia = math.hypot(dx, dy)
            angulo = math.degrees(math.atan2(-dy, dx))
            enAbanico = 35 <= angulo <= 145
            if distancia <= 1.3:
                fila += "o"
            elif enAbanico and abs(distancia - 4.5) <= 0.75:
                fila += "p"
            elif enAbanico and abs(distancia - 8.0) <= 0.75:
                fila += "r"
            elif enAbanico and abs(distancia - 11.5) <= 0.75:
                fila += "o"
            else:
                fila += "."
        filas.append(fila)
    return filas


flechaAbajo = [
    "ooooooo",
    ".ooooo.",
    "..ooo..",
    "...o...",
]


def generarQrc() -> None:
    """Lista todos los recursos (íconos, destellos, fondo, fuentes) en recursos.qrc."""
    archivos = sorted(
        ruta.relative_to(carpetaAssets).as_posix()
        for carpeta in ("iconos", "destellos", "fondos", "fuentes")
        for ruta in (carpetaAssets / carpeta).glob("*")
        if ruta.suffix in (".png", ".ttf")
    )
    lineas = ['<!DOCTYPE RCC>', '<RCC version="1.0">',
              ' <!-- Generado por generar_pixel_art.py. Compilar con: '
              'pyside6-rcc assets/recursos.qrc -o ui/recursos_rc.py -->',
              ' <qresource prefix="/">']
    lineas += [f"  <file>{archivo}</file>" for archivo in archivos]
    lineas += [" </qresource>", "</RCC>", ""]
    (carpetaAssets / "recursos.qrc").write_text("\n".join(lineas), encoding="utf-8")


def main() -> None:
    for carpeta in (carpetaIconos, carpetaDestellos, carpetaFondos):
        carpeta.mkdir(parents=True, exist_ok=True)

    guardarIcono(desdeMatriz(reproducir), "iniciar")
    guardarIcono(desdeMatriz(corregirDetener(detener), {"l": paleta["l"]}), "detener")
    guardarIcono(desdeMatriz(papelera), "limpiar")
    guardarIcono(desdeMatriz(disquete), "guardar")
    guardarIcono(desdeMatriz(palomita), "validar")
    guardarIcono(desdeMatriz(destelloGrande), "actualizar", 2)
    guardarIcono(desdeMatriz(corazon), "corazon")
    guardarIcono(desdeMatriz(corazonVacio), "corazon_vacio")
    guardarIcono(desdeMatriz(destelloChico, mapaDestelloRosa), "destello_titulo")


    # Casilla de verificación (indicador marcado)
    casilla = desdeMatriz([
        "........",
        "......oo",
        ".....ow.",
        "o...ow..",
        "ow.ow...",
        ".oow....",
        "..o.....",
        "........",
    ], {"o": paleta["w"], "w": paleta["w"]})
    guardarIcono(casilla, "casilla")

    pc = computadora()
    escalar(pc, 1).save(carpetaIconos / "computadora_32.png")
    escalar(pc, 2).save(carpetaIconos / "computadora.png")
    escalar(pc, 4).save(carpetaIconos / "computadora@2x.png")
    escalar(pc, 5).save(carpetaIconos / "computadora_grande.png")
    generarIcoAplicacion(pc)

    for glifo, nombre in (("_", "minimizar"), ("o", "maximizar"), ("r", "restaurar"), ("x", "cerrar")):
        guardarIcono(desdeMatriz(botonTitulo(glifo)), f"boton_{nombre}")
    for matriz, nombre in ((iconoAjustes, "panel_configuracion"), (iconoLista, "panel_paquetes"),
                           (iconoLupa, "panel_detalles"), (iconoHex, "panel_payload"),
                           (iconoBarras, "panel_estadisticas")):
        guardarIcono(desdeMatriz(matriz), nombre)
    for matriz, nombre in ((redCable, "red_cable"), (redCasa, "red_local"), (redNube, "red_virtual"),
                           (redInalambrica(), "red_inalambrica")):
        guardarIcono(desdeMatriz(matriz), nombre)
    guardarIcono(desdeMatriz([
        "......o",
        ".......",
        "....o.o",
        ".......",
        "..o.o.o",
        ".......",
        "o.o.o.o",
    ]), "agarradera")
    guardarIcono(desdeMatriz(flechaAbajo), "flecha_abajo")
    guardarIcono(desdeMatriz(list(reversed(flechaAbajo))), "flecha_arriba")

    fondoPuntos().save(carpetaFondos / "puntos.png")
    generarCuadrosDestello()
    generarQrc()
    print("Pixel art generado en", carpetaAssets)


if __name__ == "__main__":
    main()
