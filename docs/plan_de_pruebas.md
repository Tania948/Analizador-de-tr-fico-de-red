# Plan de pruebas mínimas (sección 7 del documento)

Para cada prueba se registra: captura de pantalla del sniffer, el `.pcap` guardado en `captures/` y una captura de pantalla de Wireshark con el mismo archivo.

Para comparar, en Wireshark se abre el `.pcap` generado (Archivo > Abrir) y se comparan el número de paquetes, las direcciones MAC e IP, los puertos, el protocolo y la longitud. Si se compara una captura en vivo, se usa en Wireshark el **mismo filtro BPF como filtro de captura**.

| No. | Prueba | Filtro BPF | Cómo generar tráfico (Windows) | Qué se debe observar | Evidencia |
|---|---|---|---|---|---|
| 1 | Captura general | *(vacío)* | Navegar, `ping 8.8.8.8`, `nslookup www.ipn.mx` | Tabla con protocolos distintos (TCP, UDP, DNS, ICMP, ARP…); barra de estado con el conteo por protocolo | `prueba01_general.pcap` |
| 2 | Filtro TCP | `tcp` | Abrir cualquier página web | Solo filas TCP/HTTP/HTTPS | `prueba02_tcp.pcap` |
| 3 | Filtro UDP | `udp` | `nslookup www.ipn.mx` | Solo UDP/DNS | `prueba03_udp.pcap` |
| 4 | Filtro ICMP | `icmp` | `ping -n 4 8.8.8.8` | Pares *Solicitud de eco (tipo 8)* / *Respuesta de eco (tipo 0)* con el mismo id y seq | `prueba04_icmp.pcap` |
| 5 | Filtro DNS | `udp port 53` | `nslookup www.ipn.mx` y `nslookup www.google.com` | Columna Info con el dominio consultado; detalle "CAPA 7 - DNS" con pregunta y respuestas | `prueba05_dns.pcap` |
| 6 | Filtro HTTP | `tcp port 80` | En otra PC: `python -m http.server 80`; desde el equipo de prueba abrir `http://IP_DEL_SERVIDOR/` | Info con `GET / HTTP/1.1` y `HTTP/1.0 200 OK`; detalle "CAPA 7 - HTTP" con método, ruta, Host y cabeceras | `prueba06_http.pcap` |
| 6b | HTTPS (sin descifrar) | `tcp port 443` | Abrir `https://www.ipn.mx` | Protocolo HTTPS; Info `Client Hello … SNI: www.ipn.mx`; el contenido aparece como "Datos de aplicación (cifrados)" | `prueba06b_https.pcap` |
| 7 | Filtro por IP | `host <IP>` (preset "IP específica") | Hacer ping a esa IP | Solo paquetes con esa IP como origen o destino | `prueba07_host.pcap` |
| 8 | Análisis de payload | `tcp port 80` | Igual que la prueba 6 | Sección 4 con el texto `GET / HTTP/1.1` legible en la columna ASCII; con la casilla de trama completa se ven también los encabezados | Captura de pantalla |
| 9 | Guardar PCAP | cualquiera | — | Botón *Guardar PCAP* → archivo creado en `captures/` | Archivo `.pcap` |
| 10 | Validación Wireshark | — | Abrir el `.pcap` de la prueba 9 | Mismo número de paquetes y mismos campos que en el sniffer | Captura de pantalla de Wireshark |
| 11 | Interfaz sin bloqueo | *(vacío)* | `ping -t 8.8.8.8` mientras se captura | Durante la captura se puede mover y redimensionar la ventana, seleccionar filas y ver detalles; *Detener* responde de inmediato aunque no llegue tráfico | Video o capturas de pantalla |

## Observaciones esperadas al comparar con Wireshark
* **Números de secuencia TCP:** el sniffer muestra valores absolutos. Wireshark muestra valores relativos por defecto (Preferencias > Protocolos > TCP > *Relative sequence numbers*). Hay que desactivar esa opción para que coincidan.
* **Checksums de paquetes salientes:** con la descarga de checksum (*offloading*) de la tarjeta de red, los paquetes que envía tu equipo pueden mostrar un checksum "incorrecto" en ambas herramientas. Es normal.
* **Tiempo:** la columna Tiempo muestra la hora de captura. En el panel de detalle aparece el tiempo relativo al primer paquete, igual que la columna *Time* de Wireshark.
* **Red con switch:** solo se ve el tráfico propio, el broadcast y el multicast, aunque el modo promiscuo esté activado.
