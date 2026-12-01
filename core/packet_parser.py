"""
packet_parser.py
----------------
Disección de paquetes por capas.

Punto de partida: la función analizar_paquete() del programa base sniffer.py
proporcionado en el documento del proyecto. Se conserva exactamente la misma
extracción de campos (y las mismas etiquetas) para:

    - CAPA 2 - TRAMA ETHERNET : MAC Origen, MAC Destino, Tipo (EtherType)
    - CAPA 3 - ENCABEZADO IPv4: IP Origen, IP Destino, TTL, Longitud Total,
                                Protocolo ID
    - CAPA 4 - TRANSPORTE     : TCP (puertos, Seq, Ack, Flags),
                                UDP (puertos, longitud), ICMP (tipo, código),
                                Otro (ID de protocolo)

y se amplía con:

    - Capa de aplicación: consultas/respuestas DNS, peticiones/respuestas HTTP
      (texto claro) e identificación de conexiones HTTPS/TLS SIN descifrarlas
      (solo se lee el encabezado TLS y el nombre del servidor, SNI).
    - Resumen de una fila para la tabla de paquetes.
    - Formateo de la carga útil en hexadecimal + ASCII.

Este módulo NO captura ni almacena nada: solo interpreta un objeto Packet de
Scapy y devuelve estructuras de datos simples (dict / list / str) que la
interfaz gráfica únicamente muestra.
"""

from datetime import datetime

from scapy.all import ARP, DNS, ICMP, IP, TCP, UDP, Ether, IPv6, Padding
from scapy.packet import Packet


# ---------------------------------------------------------------------------
# Tablas de apoyo
# ---------------------------------------------------------------------------

nombresEtherType = {
    0x0800: "IPv4",
    0x0806: "ARP",
    0x86DD: "IPv6",
    0x8100: "VLAN 802.1Q",
    0x88CC: "LLDP",
}

nombresProtocoloIp = {1: "ICMP", 2: "IGMP", 6: "TCP", 17: "UDP", 58: "ICMPv6"}

nombresTipoIcmp = {
    0: "Respuesta de eco (Echo Reply)",
    3: "Destino inalcanzable",
    4: "Disminución de origen (Source Quench)",
    5: "Redirección",
    8: "Solicitud de eco (Echo Request)",
    11: "Tiempo excedido (TTL)",
    12: "Problema de parámetros",
    13: "Solicitud de marca de tiempo",
    14: "Respuesta de marca de tiempo",
}

# Bits de las banderas TCP en el orden en que se muestran
banderasTcp = [
    (0x02, "SYN"),
    (0x10, "ACK"),
    (0x01, "FIN"),
    (0x04, "RST"),
    (0x08, "PSH"),
    (0x20, "URG"),
    (0x40, "ECE"),
    (0x80, "CWR"),
]

metodosHttp = (
    b"GET ", b"POST ", b"PUT ", b"DELETE ", b"HEAD ",
    b"OPTIONS ", b"PATCH ", b"CONNECT ", b"TRACE ",
)

tiposRegistroTls = {
    20: "Change Cipher Spec",
    21: "Alerta",
    22: "Handshake",
    23: "Datos de aplicación (cifrados)",
}

tiposHandshakeTls = {
    1: "Client Hello",
    2: "Server Hello",
    4: "New Session Ticket",
    11: "Certificate",
    12: "Server Key Exchange",
    14: "Server Hello Done",
    16: "Client Key Exchange",
}

versionesTls = {
    0x0300: "SSL 3.0",
    0x0301: "TLS 1.0",
    0x0302: "TLS 1.1",
    0x0303: "TLS 1.2",
    0x0304: "TLS 1.3",
}

puertosHttps = (443, 8443)


# ---------------------------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------------------------

def formatearHexAscii(datos: bytes, bytesPorLinea: int = 16) -> str:
    """Devuelve el volcado clásico: desplazamiento | bytes en hex | ASCII.

    Los bytes no imprimibles se reemplazan por '.' en la columna ASCII.
    """
    if not datos:
        return ""
    lineas = []
    mitad = bytesPorLinea // 2
    for desplazamiento in range(0, len(datos), bytesPorLinea):
        bloque = datos[desplazamiento:desplazamiento + bytesPorLinea]
        hexIzquierda = " ".join(f"{b:02x}" for b in bloque[:mitad])
        hexDerecha = " ".join(f"{b:02x}" for b in bloque[mitad:])
        textoHex = f"{hexIzquierda:<{mitad * 3 - 1}}  {hexDerecha}"
        textoAscii = "".join(chr(b) if 32 <= b < 127 else "." for b in bloque)
        lineas.append(
            f"{desplazamiento:04x}   {textoHex:<{bytesPorLinea * 3}}  {textoAscii}"
        )
    return "\n".join(lineas)


def _quitarRelleno(paquete: Packet, datos: bytes) -> bytes:
    """Elimina el relleno (padding) Ethernet que Scapy deja al final."""
    if paquete.haslayer(Padding):
        relleno = bytes(paquete[Padding].load)
        if relleno and datos.endswith(relleno):
            return datos[: len(datos) - len(relleno)]
    return datos


def obtenerDatosAplicacion(paquete: Packet) -> bytes:
    """Bytes que van después del encabezado de transporte (la carga útil)."""
    if paquete.haslayer(TCP):
        datos = bytes(paquete[TCP].payload)
    elif paquete.haslayer(UDP):
        datos = bytes(paquete[UDP].payload)
    elif paquete.haslayer(ICMP):
        datos = bytes(paquete[ICMP].payload)
    elif paquete.haslayer(IP):
        datos = bytes(paquete[IP].payload)
    else:
        datos = bytes(paquete.payload)
    return _quitarRelleno(paquete, datos)


def _texto(valor) -> str:
    """Convierte bytes/nombres DNS a texto legible."""
    if isinstance(valor, bytes):
        valor = valor.decode("utf-8", errors="replace")
    return str(valor).rstrip(".") if isinstance(valor, str) else str(valor)


def _listaRegistros(campo) -> list:
    """Normaliza las secciones de DNS (qd, an) a una lista de registros."""
    if campo is None:
        return []
    if isinstance(campo, list):
        return list(campo)
    # Versiones antiguas de Scapy encadenan los registros como capas
    registros = []
    actual = campo
    while isinstance(actual, Packet) and actual.name != "NoPayload":
        registros.append(actual)
        actual = actual.payload
    return registros


def _nombresBanderasTcp(valorBanderas: int) -> list:
    return [nombre for bit, nombre in banderasTcp if valorBanderas & bit]


def _hexadecimal(valor, digitos: int = 4) -> str:
    """Formatea un número como 0x...; devuelve '-' si no existe."""
    return "-" if valor is None else f"0x{int(valor):0{digitos}x}"


def _puertoConocido(puerto: int, puertos) -> bool:
    return puerto in puertos


# ---------------------------------------------------------------------------
# Clase principal
# ---------------------------------------------------------------------------

class AnalizadorPaquetes:
    """Extrae la información por capas de cada paquete capturado."""

    # ------------------------------------------------------------------
    # Extracción base (equivalente a analizar_paquete de sniffer.py)
    # ------------------------------------------------------------------

    def extraerEthernet(self, paquete: Packet) -> dict | None:
        # --- CAPA 2: TRAMA ETHERNET ---
        if not paquete.haslayer(Ether):
            return None
        eth = paquete[Ether]
        return {
            "macOrigen": eth.src,
            "macDestino": eth.dst,
            "etherType": eth.type,
        }

    def extraerIpv4(self, paquete: Packet) -> dict | None:
        # --- CAPA 3: ENCABEZADO IP ---
        if not paquete.haslayer(IP):
            return None
        ip = paquete[IP]
        return {
            "ipOrigen": ip.src,
            "ipDestino": ip.dst,
            "ttl": ip.ttl,
            "longitudTotal": ip.len,
            "protocoloId": ip.proto,
            # Campos adicionales del encabezado IPv4
            "version": ip.version,
            "longitudEncabezado": ip.ihl * 4 if ip.ihl else None,
            "tos": ip.tos,
            "identificacion": ip.id,
            "banderas": str(ip.flags),
            "desplazamientoFragmento": ip.frag,
            "checksum": ip.chksum,
        }

    def extraerTransporte(self, paquete: Packet) -> dict:
        # --- CAPA 4: TRANSPORTE / CONTROL ---
        if paquete.haslayer(TCP):
            tcp = paquete[TCP]
            datos = _quitarRelleno(paquete, bytes(tcp.payload))
            return {
                "protocolo": "TCP",
                "puertoOrigen": tcp.sport,
                "puertoDestino": tcp.dport,
                "secuencia": tcp.seq,
                "acuse": tcp.ack,
                "banderas": str(tcp.flags),
                "nombresBanderas": _nombresBanderasTcp(int(tcp.flags)),
                "longitudEncabezado": tcp.dataofs * 4 if tcp.dataofs else None,
                "ventana": tcp.window,
                "checksum": tcp.chksum,
                "longitudDatos": len(datos),
            }
        if paquete.haslayer(UDP):
            udp = paquete[UDP]
            return {
                "protocolo": "UDP",
                "puertoOrigen": udp.sport,
                "puertoDestino": udp.dport,
                "longitudUdp": udp.len,
                "checksum": udp.chksum,
            }
        if paquete.haslayer(ICMP):
            icmp = paquete[ICMP]
            resultado = {
                "protocolo": "ICMP",
                "tipo": icmp.type,
                "nombreTipo": nombresTipoIcmp.get(icmp.type, "Otro tipo"),
                "codigo": icmp.code,
                "checksum": icmp.chksum,
            }
            if icmp.type in (0, 8):
                resultado["identificador"] = icmp.id
                resultado["secuencia"] = icmp.seq
            return resultado
        protocoloId = paquete[IP].proto if paquete.haslayer(IP) else None
        return {"protocolo": "Otro", "protocoloId": protocoloId}

    # ------------------------------------------------------------------
    # Ampliación: capa de aplicación
    # ------------------------------------------------------------------

    def extraerDns(self, paquete: Packet) -> dict | None:
        if not paquete.haslayer(DNS):
            return None
        dns = paquete[DNS]
        preguntas = [
            {"nombre": _texto(r.qname), "tipo": r.sprintf("%qtype%")}
            for r in _listaRegistros(dns.qd)
            if hasattr(r, "qname")
        ]
        respuestas = []
        for r in _listaRegistros(dns.an):
            if not hasattr(r, "rrname"):
                continue
            respuestas.append({
                "nombre": _texto(r.rrname),
                "tipo": r.sprintf("%type%"),
                "ttl": getattr(r, "ttl", ""),
                "dato": _texto(getattr(r, "rdata", "")),
            })
        return {
            "idTransaccion": dns.id,
            "esRespuesta": bool(dns.qr),
            "codigoRespuesta": dns.sprintf("%rcode%"),
            "preguntas": preguntas,
            "respuestas": respuestas,
        }

    def extraerHttp(self, paquete: Packet) -> dict | None:
        """Detecta HTTP en texto claro dentro de la carga útil TCP."""
        if not paquete.haslayer(TCP):
            return None
        datos = obtenerDatosAplicacion(paquete)
        esPeticion = datos.startswith(metodosHttp)
        esRespuesta = datos.startswith(b"HTTP/1.")
        if not (esPeticion or esRespuesta):
            return None

        encabezado = datos.split(b"\r\n\r\n", 1)[0].decode("latin-1", errors="replace")
        lineas = encabezado.split("\r\n")
        primeraLinea = lineas[0]
        cabeceras = {}
        for linea in lineas[1:]:
            if ":" in linea:
                clave, valor = linea.split(":", 1)
                cabeceras[clave.strip()] = valor.strip()

        partes = primeraLinea.split(" ", 2)
        resultado = {
            "esPeticion": esPeticion,
            "primeraLinea": primeraLinea,
            "cabeceras": cabeceras,
        }
        if esPeticion:
            resultado["metodo"] = partes[0]
            resultado["ruta"] = partes[1] if len(partes) > 1 else ""
            resultado["version"] = partes[2] if len(partes) > 2 else ""
            resultado["host"] = cabeceras.get("Host", "")
        else:
            resultado["version"] = partes[0]
            resultado["codigoEstado"] = partes[1] if len(partes) > 1 else ""
            resultado["frase"] = partes[2] if len(partes) > 2 else ""
        return resultado

    def extraerTls(self, paquete: Packet) -> dict | None:
        """Identifica una conexión HTTPS (TLS) SIN descifrar su contenido.

        Solo se leen los primeros bytes del registro TLS: tipo, versión y,
        en el Client Hello, la extensión SNI (nombre del servidor), que viaja
        en texto claro durante el saludo inicial.
        """
        if not paquete.haslayer(TCP):
            return None
        tcp = paquete[TCP]
        if not (_puertoConocido(tcp.sport, puertosHttps)
                or _puertoConocido(tcp.dport, puertosHttps)):
            return None
        datos = obtenerDatosAplicacion(paquete)
        if len(datos) < 5 or datos[0] not in tiposRegistroTls or datos[1] != 3:
            return None

        versionRegistro = (datos[1] << 8) | datos[2]
        resultado = {
            "tipoRegistro": tiposRegistroTls[datos[0]],
            "versionRegistro": versionesTls.get(versionRegistro, hex(versionRegistro)),
            "longitudRegistro": (datos[3] << 8) | datos[4],
            "tipoHandshake": None,
            "servidorSni": None,
        }
        if datos[0] == 22 and len(datos) > 5:
            resultado["tipoHandshake"] = tiposHandshakeTls.get(datos[5], f"Tipo {datos[5]}")
            if datos[5] == 1:
                resultado["servidorSni"] = self._extraerSni(datos)
        return resultado

    @staticmethod
    def _extraerSni(datos: bytes) -> str | None:
        """Recorre el Client Hello hasta la extensión server_name (tipo 0)."""
        try:
            posicion = 5 + 4          # encabezado de registro + de handshake
            posicion += 2 + 32        # versión del cliente + random
            posicion += 1 + datos[posicion]                                    # session id
            posicion += 2 + int.from_bytes(datos[posicion:posicion + 2], "big")  # cipher suites
            posicion += 1 + datos[posicion]                                    # compresión
            finExtensiones = posicion + 2 + int.from_bytes(datos[posicion:posicion + 2], "big")
            posicion += 2
            while posicion + 4 <= min(finExtensiones, len(datos)):
                tipoExtension = int.from_bytes(datos[posicion:posicion + 2], "big")
                longitudExtension = int.from_bytes(datos[posicion + 2:posicion + 4], "big")
                posicion += 4
                if tipoExtension == 0:
                    longitudNombre = int.from_bytes(datos[posicion + 3:posicion + 5], "big")
                    nombre = datos[posicion + 5:posicion + 5 + longitudNombre]
                    return nombre.decode("ascii", errors="replace")
                posicion += longitudExtension
        except (IndexError, ValueError):
            pass
        return None

    def extraerArp(self, paquete: Packet) -> dict | None:
        if not paquete.haslayer(ARP):
            return None
        arp = paquete[ARP]
        return {
            "operacion": "Solicitud (who-has)" if arp.op == 1 else "Respuesta (is-at)",
            "codigoOperacion": arp.op,
            "macEmisor": arp.hwsrc,
            "ipEmisor": arp.psrc,
            "macObjetivo": arp.hwdst,
            "ipObjetivo": arp.pdst,
        }

    # ------------------------------------------------------------------
    # Identificación del protocolo
    # ------------------------------------------------------------------

    def identificarProtocolo(self, paquete: Packet) -> str:
        """Protocolo de la capa más alta reconocida (como en Wireshark)."""
        if self.extraerHttp(paquete):
            return "HTTP"
        if self.extraerTls(paquete):
            return "HTTPS"
        if paquete.haslayer(DNS):
            return "DNS"
        if paquete.haslayer(TCP):
            return "TCP"
        if paquete.haslayer(UDP):
            return "UDP"
        if paquete.haslayer(ICMP):
            return "ICMP"
        if paquete.haslayer(ARP):
            return "ARP"
        if paquete.haslayer(IPv6):
            return "IPv6"
        return "Otro"

    # ------------------------------------------------------------------
    # Resumen para la tabla de paquetes
    # ------------------------------------------------------------------

    def obtenerResumen(self, paquete: Packet, numero: int) -> dict:
        """Fila de la tabla con las columnas mínimas que pide el proyecto."""
        ethernet = self.extraerEthernet(paquete)
        ipv4 = self.extraerIpv4(paquete)
        transporte = self.extraerTransporte(paquete)
        protocolo = self.identificarProtocolo(paquete)

        ipOrigen = ipDestino = ""
        if ipv4:
            ipOrigen, ipDestino = ipv4["ipOrigen"], ipv4["ipDestino"]
        elif paquete.haslayer(IPv6):
            ipOrigen, ipDestino = paquete[IPv6].src, paquete[IPv6].dst
        elif paquete.haslayer(ARP):
            ipOrigen, ipDestino = paquete[ARP].psrc, paquete[ARP].pdst

        return {
            "numero": numero,
            "tiempo": datetime.fromtimestamp(float(paquete.time)).strftime("%H:%M:%S.%f"),
            "macOrigen": ethernet["macOrigen"] if ethernet else "",
            "macDestino": ethernet["macDestino"] if ethernet else "",
            "ipOrigen": ipOrigen,
            "ipDestino": ipDestino,
            "protocolo": protocolo,
            "puertoOrigen": transporte.get("puertoOrigen", ""),
            "puertoDestino": transporte.get("puertoDestino", ""),
            "longitud": len(paquete),
            "info": self._generarInfo(paquete, transporte),
        }

    def _generarInfo(self, paquete: Packet, transporte: dict) -> str:
        http = self.extraerHttp(paquete)
        if http:
            return http["primeraLinea"]

        tls = self.extraerTls(paquete)
        if tls:
            if tls["tipoHandshake"]:
                texto = f"{tls['tipoHandshake']} ({tls['versionRegistro']})"
                if tls["servidorSni"]:
                    texto += f"  SNI: {tls['servidorSni']}"
                return texto
            return f"{tls['tipoRegistro']} ({tls['versionRegistro']})"

        dns = self.extraerDns(paquete)
        if dns:
            pregunta = dns["preguntas"][0] if dns["preguntas"] else {"tipo": "", "nombre": ""}
            if not dns["esRespuesta"]:
                return f"Consulta DNS 0x{dns['idTransaccion']:04x} {pregunta['tipo']} {pregunta['nombre']}"
            datosRespuesta = ", ".join(r["dato"] for r in dns["respuestas"][:3])
            texto = f"Respuesta DNS 0x{dns['idTransaccion']:04x} {pregunta['tipo']} {pregunta['nombre']}"
            if dns["codigoRespuesta"] != "ok":
                texto += f" [{dns['codigoRespuesta']}]"
            return texto + (f" → {datosRespuesta}" if datosRespuesta else "")

        protocolo = transporte["protocolo"]
        if protocolo == "TCP":
            banderas = ", ".join(transporte["nombresBanderas"])
            return (f"{transporte['puertoOrigen']} → {transporte['puertoDestino']} [{banderas}] "
                    f"Seq={transporte['secuencia']} Ack={transporte['acuse']} "
                    f"Win={transporte['ventana']} Len={transporte['longitudDatos']}")
        if protocolo == "UDP":
            longitudDatos = max((transporte["longitudUdp"] or 8) - 8, 0)
            return f"{transporte['puertoOrigen']} → {transporte['puertoDestino']} Len={longitudDatos}"
        if protocolo == "ICMP":
            texto = f"{transporte['nombreTipo']} (tipo={transporte['tipo']}, código={transporte['codigo']})"
            if "identificador" in transporte:
                texto += f" id=0x{transporte['identificador']:04x} seq={transporte['secuencia']}"
            return texto

        arp = self.extraerArp(paquete)
        if arp:
            if arp["codigoOperacion"] == 1:
                return f"¿Quién tiene {arp['ipObjetivo']}? Responder a {arp['ipEmisor']}"
            return f"{arp['ipEmisor']} está en {arp['macEmisor']}"
        return paquete.summary()

    # ------------------------------------------------------------------
    # Detalle por capas para el panel de información detallada
    # ------------------------------------------------------------------

    def obtenerDetalles(self, paquete: Packet, numero: int, tiempoInicial: float | None = None) -> list:
        """Lista ordenada de secciones: [{"titulo": str, "campos": [(campo, valor)]}]."""
        secciones = []
        momento = datetime.fromtimestamp(float(paquete.time))
        camposTrama = [
            ("Número", numero),
            ("Momento de captura", momento.strftime("%Y-%m-%d %H:%M:%S.%f")),
        ]
        if tiempoInicial is not None:
            camposTrama.append(("Tiempo desde el inicio", f"{float(paquete.time) - tiempoInicial:.6f} s"))
        camposTrama += [
            ("Longitud de la trama", f"{len(paquete)} bytes"),
            ("Capas detectadas", " / ".join(capa.__name__ for capa in paquete.layers())),
        ]
        secciones.append({"titulo": "Trama", "campos": camposTrama})

        ethernet = self.extraerEthernet(paquete)
        if ethernet:
            nombreTipo = nombresEtherType.get(ethernet["etherType"], "Desconocido")
            secciones.append({"titulo": "CAPA 2 - TRAMA ETHERNET", "campos": [
                ("MAC Origen", ethernet["macOrigen"]),
                ("MAC Destino", ethernet["macDestino"]),
                ("Tipo (EtherType)", f"{hex(ethernet['etherType'])} ({nombreTipo})"),
            ]})

        arp = self.extraerArp(paquete)
        if arp:
            secciones.append({"titulo": "ARP (Address Resolution Protocol)", "campos": [
                ("Operación", f"{arp['operacion']} ({arp['codigoOperacion']})"),
                ("MAC Emisor", arp["macEmisor"]),
                ("IP Emisor", arp["ipEmisor"]),
                ("MAC Objetivo", arp["macObjetivo"]),
                ("IP Objetivo", arp["ipObjetivo"]),
            ]})

        ipv4 = self.extraerIpv4(paquete)
        if ipv4:
            nombreProtocolo = nombresProtocoloIp.get(ipv4["protocoloId"], "Otro")
            checksum = ipv4["checksum"]
            secciones.append({"titulo": "CAPA 3 - ENCABEZADO IPv4", "campos": [
                ("IP Origen", ipv4["ipOrigen"]),
                ("IP Destino", ipv4["ipDestino"]),
                ("TTL", ipv4["ttl"]),
                ("Longitud Total", f"{ipv4['longitudTotal']} bytes"),
                ("Protocolo ID", f"{ipv4['protocoloId']} ({nombreProtocolo})"),
                ("Versión", ipv4["version"]),
                ("Longitud del encabezado", f"{ipv4['longitudEncabezado']} bytes"),
                ("Tipo de servicio (ToS)", f"0x{ipv4['tos']:02x}"),
                ("Identificación", f"0x{ipv4['identificacion']:04x} ({ipv4['identificacion']})"),
                ("Banderas", ipv4["banderas"] or "Ninguna"),
                ("Desplazamiento de fragmento", ipv4["desplazamientoFragmento"]),
                ("Checksum", _hexadecimal(checksum)),
            ]})
        elif paquete.haslayer(IPv6):
            ipv6 = paquete[IPv6]
            secciones.append({"titulo": "CAPA 3 - ENCABEZADO IPv6", "campos": [
                ("IP Origen", ipv6.src),
                ("IP Destino", ipv6.dst),
                ("Límite de saltos", ipv6.hlim),
                ("Siguiente encabezado", f"{ipv6.nh} ({nombresProtocoloIp.get(ipv6.nh, 'Otro')})"),
                ("Longitud de carga útil", f"{ipv6.plen} bytes"),
            ]})

        transporte = self.extraerTransporte(paquete)
        if paquete.haslayer(IP) or paquete.haslayer(IPv6):
            secciones.append(self._seccionTransporte(transporte))

        dns = self.extraerDns(paquete)
        if dns:
            camposDns = [
                ("ID de transacción", f"0x{dns['idTransaccion']:04x}"),
                ("Tipo de mensaje", "Respuesta" if dns["esRespuesta"] else "Consulta"),
                ("Código de respuesta", dns["codigoRespuesta"]),
                ("Número de preguntas", len(dns["preguntas"])),
                ("Número de respuestas", len(dns["respuestas"])),
            ]
            for indice, pregunta in enumerate(dns["preguntas"], 1):
                camposDns.append((f"Dominio consultado {indice}", f"{pregunta['nombre']} (tipo {pregunta['tipo']})"))
            for indice, respuesta in enumerate(dns["respuestas"], 1):
                camposDns.append((f"Respuesta {indice}",
                                  f"{respuesta['nombre']} {respuesta['tipo']} → {respuesta['dato']} (TTL {respuesta['ttl']})"))
            secciones.append({"titulo": "CAPA 7 - DNS (Domain Name System)", "campos": camposDns})

        http = self.extraerHttp(paquete)
        if http:
            if http["esPeticion"]:
                camposHttp = [
                    ("Tipo", "Petición HTTP"),
                    ("Método", http["metodo"]),
                    ("Ruta (URI)", http["ruta"]),
                    ("Versión", http["version"]),
                    ("Host", http["host"] or "-"),
                ]
            else:
                camposHttp = [
                    ("Tipo", "Respuesta HTTP"),
                    ("Versión", http["version"]),
                    ("Código de estado", http["codigoEstado"]),
                    ("Frase", http["frase"]),
                ]
            for clave, valor in http["cabeceras"].items():
                camposHttp.append((f"Cabecera: {clave}", valor))
            secciones.append({"titulo": "CAPA 7 - HTTP (texto claro)", "campos": camposHttp})

        tls = self.extraerTls(paquete)
        if tls:
            camposTls = [
                ("Tipo de registro", tls["tipoRegistro"]),
                ("Versión del registro", tls["versionRegistro"]),
                ("Longitud del registro", f"{tls['longitudRegistro']} bytes"),
            ]
            if tls["tipoHandshake"]:
                camposTls.append(("Mensaje de handshake", tls["tipoHandshake"]))
            if tls["servidorSni"]:
                camposTls.append(("Servidor solicitado (SNI)", tls["servidorSni"]))
            camposTls.append(("Contenido", "Cifrado: no se descifra, solo se identifica la conexión"))
            secciones.append({"titulo": "CAPA 7 - HTTPS / TLS", "campos": camposTls})

        datos = obtenerDatosAplicacion(paquete)
        secciones.append({"titulo": "Carga útil (payload)", "campos": [
            ("Longitud", f"{len(datos)} bytes"),
        ]})
        return secciones

    def _seccionTransporte(self, transporte: dict) -> dict:
        protocolo = transporte["protocolo"]
        if protocolo == "TCP":
            banderas = ", ".join(transporte["nombresBanderas"]) or "Ninguna"
            return {"titulo": "CAPA 4 - TRANSPORTE (TCP)", "campos": [
                ("Protocolo", "TCP"),
                ("Puerto Origen", transporte["puertoOrigen"]),
                ("Puerto Destino", transporte["puertoDestino"]),
                ("Secuencia (Seq)", transporte["secuencia"]),
                ("Acuse (Ack)", transporte["acuse"]),
                ("Banderas (Flags)", f"{transporte['banderas']} ({banderas})"),
                ("Longitud del encabezado", f"{transporte['longitudEncabezado']} bytes"),
                ("Ventana", transporte["ventana"]),
                ("Checksum", _hexadecimal(transporte["checksum"])),
                ("Longitud de datos", f"{transporte['longitudDatos']} bytes"),
            ]}
        if protocolo == "UDP":
            return {"titulo": "CAPA 4 - TRANSPORTE (UDP)", "campos": [
                ("Protocolo", "UDP"),
                ("Puerto Origen", transporte["puertoOrigen"]),
                ("Puerto Destino", transporte["puertoDestino"]),
                ("Longitud UDP", f"{transporte['longitudUdp']} bytes"),
                ("Checksum", _hexadecimal(transporte["checksum"])),
            ]}
        if protocolo == "ICMP":
            campos = [
                ("Protocolo", "ICMP"),
                ("Tipo", f"{transporte['tipo']} - {transporte['nombreTipo']}"),
                ("Código", transporte["codigo"]),
                ("Checksum", _hexadecimal(transporte["checksum"])),
            ]
            if "identificador" in transporte:
                campos.append(("Identificador", _hexadecimal(transporte["identificador"])))
                campos.append(("Número de secuencia", transporte["secuencia"]))
            return {"titulo": "CAPA 4 - CONTROL (ICMP)", "campos": campos}
        protocoloId = transporte.get("protocoloId")
        return {"titulo": "CAPA 4 - TRANSPORTE / CONTROL", "campos": [
            ("Protocolo", f"Otro (ID: {protocoloId})" if protocoloId is not None else "Otro"),
        ]}

    # ------------------------------------------------------------------
    # Panel de carga útil
    # ------------------------------------------------------------------

    def formatearPayload(self, paquete: Packet, tramaCompleta: bool = False) -> str:
        """Volcado hexadecimal + ASCII de la carga útil (o de toda la trama)."""
        datos = bytes(paquete) if tramaCompleta else obtenerDatosAplicacion(paquete)
        if not datos:
            return "(El paquete no contiene carga útil en la capa de aplicación)"
        return formatearHexAscii(datos)
