"""
pcap_manager.py
---------------
Almacenamiento controlado de paquetes para exportarlos a un archivo PCAP.

La captura usa store=False, así que Scapy no guarda nada por su cuenta. Este
módulo conserva únicamente los últimos N paquetes (límite configurable desde
la interfaz). Cuando se rebasa el límite, el paquete más antiguo se descarta y
se cuenta, de modo que una captura larga no hace crecer la memoria sin fin.

Los paquetes se guardan con su marca de tiempo original, por lo que el archivo
generado con wrpcap() se abre directamente en Wireshark con los mismos tiempos.
"""

from collections import OrderedDict
from pathlib import Path

from scapy.all import wrpcap


class GestorPcap:
    """Búfer acotado {numero: paquete} + exportación a .pcap."""

    def __init__(self, limitePaquetes: int = 10000):
        self._paquetes = OrderedDict()
        self._limitePaquetes = max(1, int(limitePaquetes))
        self.paquetesDescartados = 0

    # ------------------------------------------------------------------
    # Búfer
    # ------------------------------------------------------------------

    def establecerLimite(self, limitePaquetes: int) -> None:
        self._limitePaquetes = max(1, int(limitePaquetes))
        self._recortar()

    def obtenerLimite(self) -> int:
        return self._limitePaquetes

    def agregarPaquete(self, numero: int, paquete) -> None:
        self._paquetes[numero] = paquete
        self._recortar()

    def _recortar(self) -> None:
        while len(self._paquetes) > self._limitePaquetes:
            self._paquetes.popitem(last=False)
            self.paquetesDescartados += 1

    def obtenerPaquete(self, numero: int):
        """Paquete por su número consecutivo, o None si ya se descartó."""
        return self._paquetes.get(numero)

    def limpiar(self) -> None:
        self._paquetes.clear()
        self.paquetesDescartados = 0

    def contar(self) -> int:
        return len(self._paquetes)

    # ------------------------------------------------------------------
    # Exportación
    # ------------------------------------------------------------------

    def obtenerInstantanea(self) -> list:
        """Copia de la lista de paquetes (para guardar en otro hilo sin riesgos)."""
        return list(self._paquetes.values())

    def guardarPcap(self, rutaArchivo: str, paquetes: list | None = None) -> tuple:
        """Escribe los paquetes retenidos (o la instantánea dada) en formato PCAP.

        Devuelve (exito, mensaje).
        """
        if paquetes is None:
            paquetes = self.obtenerInstantanea()
        if not paquetes:
            return False, "No hay paquetes para guardar."
        ruta = Path(rutaArchivo)
        if ruta.suffix.lower() != ".pcap":
            ruta = ruta.with_suffix(".pcap")
        try:
            ruta.parent.mkdir(parents=True, exist_ok=True)
            wrpcap(str(ruta), paquetes)
        except Exception as error:
            return False, f"No se pudo guardar el archivo:\n{error}"

        mensaje = f"Se guardaron {len(paquetes)} paquetes en:\n{ruta}"
        if self.paquetesDescartados:
            mensaje += (f"\n\nNota: {self.paquetesDescartados} paquetes más antiguos ya no estaban "
                        f"en memoria por el límite de {self._limitePaquetes} paquetes.")
        return True, mensaje
