# Cumplimiento del documento del Proyecto 3

Revisión punto por punto de lo que pide el PDF y dónde está en la aplicación.

## Punto de partida (sección 4)
| Pide | Dónde |
|---|---|
| Partir de `sniffer.py` (Ethernet, IPv4, TCP/UDP/ICMP) | `core/packet_parser.py`: `extraerEthernet`, `extraerIpv4` y `extraerTransporte` conservan los mismos campos y etiquetas ("MAC Origen", "Tipo (EtherType)", "Secuencia (Seq)"…) |
| `store=0` | `AsyncSniffer(store=False)` en `core/sniffer_engine.py` |
| 1. Filtrado avanzado | Módulo 2 (abajo) |
| 2. Extracción controlada de la capa de aplicación | DNS, HTTP sin cifrar e identificación de HTTPS (SNI) sin descifrar |
| 3. Almacenamiento en PCAP | `core/pcap_manager.py` con `wrpcap()` |

## Módulo 1. Captura de paquetes
| Pide | Dónde |
|---|---|
| Seleccionar la interfaz | Selector "¿Qué red quieres analizar?" y lista "Interfaz de red" |
| Iniciar / detener | Botones Iniciar y Detener, menú Captura, F5 / F6 |
| Mostrar los paquetes conforme llegan | Tabla "2. Listado de paquetes" (se actualiza cada 100 ms) |
| Identificar el protocolo | Columna Protocolo (TCP, UDP, ICMP, DNS, HTTP, HTTPS, ARP, IPv6, Otro) |
| No acumular paquetes en memoria | `store=False` + búfer acotado ("Máx. paquetes en memoria") |
| Columnas mínimas | No., Tiempo, MAC origen, MAC destino, IP origen, IP destino, Protocolo, Puerto origen, Puerto destino, Longitud (+ Info, extra) |

## Módulo 2. Filtros BPF
| Pide | Dónde |
|---|---|
| Los 9 filtros mínimos | Lista "Filtro BPF" y "¿Qué quieres ver?" del selector |
| IP/red de ejemplo sustituidas | `host` y `net` se llenan con la IP de la interfaz elegida |
| Introducir o seleccionar desde la GUI | Lista de filtros + campo editable + botón Validar |
| Explicación de BPF (4 preguntas) | `docs/filtros_bpf.md` |
| Filtro mal construido | Se valida con `compile_filter()` antes de capturar y se avisa |

## Módulo 5. Interfaz gráfica
| Elemento del PDF | En la app |
|---|---|
| Selector de interfaz | Lista "Interfaz de red" + botón "Elegir red" |
| Botón Iniciar / Detener | Sí |
| Campo de filtro BPF | Sí |
| Tabla de paquetes | Panel 2 |
| Panel de detalles | Panel 3 (Ethernet, IPv4, TCP/UDP/ICMP, DNS/HTTP/HTTPS) |
| Panel Payload (hex y ASCII) | Panel 4 |
| Botón Guardar PCAP | Sí (y Ctrl+S) |
| Indicador de estado | "Detenido / Capturando / Error" + corazón que late |
| Contador de paquetes | "Paquetes: N" |
| Cuatro secciones sugeridas | Paneles 1 a 4 (y 5. Estadísticas, extra) |
| PyQt justificado | `docs/justificacion_pyqt.md` |
| No bloquear la interfaz | AsyncSniffer (hilo) + `queue.Queue` + QTimer (= `root.after()`) |

## Objetivo general: "visualización gráfica"
Panel "5. Estadísticas": barras por protocolo, paquetes por segundo, bytes y duración.

## Requisitos técnicos y de ejecución
| Pide | Dónde |
|---|---|
| Verificar que Scapy detecte interfaces y que Npcap funcione | Ayuda → Diagnóstico |
| Npcap en Windows | Detección automática y asistente de instalación desde npcap.com |
| Permisos de administrador | El `.exe` los pide al abrir (`--uac-admin`) |

## Lo que NO pide el PDF y se agregó
| Agregado | Motivo |
|---|---|
| Casilla "Modo promiscuo" | Demostrar la pregunta 2 de la defensa (captura normal vs. promiscua). Se puede quitar sin afectar nada |
| Columna Info, identificación HTTPS (SNI), ARP, IPv6 | Mostrar más información del paquete |
| Ventanas movibles, selector de red, estadísticas, destellos | Usabilidad y presentación |

## Entregables (sección 8) — estado
| Entregable | Estado |
|---|---|
| Código fuente, aplicación funcional | Listos |
| Manual de instalación / de usuario | `docs/manual_instalacion.md`, `docs/manual_usuario.md` |
| Reporte técnico | **Pendiente del equipo** (necesita sus resultados) |
| Archivos PCAP y evidencias | **Pendiente del equipo**: hacer las 11 pruebas de `docs/plan_de_pruebas.md` |
| Presentación / video | **Pendiente del equipo** (deben aparecer los 4-5 integrantes) |
