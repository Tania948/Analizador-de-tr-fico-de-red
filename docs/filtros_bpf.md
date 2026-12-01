# Filtros BPF: explicación solicitada (Módulo 2)

## ¿Qué es un filtro BPF?
BPF (*Berkeley Packet Filter*) es un lenguaje de expresiones para elegir qué paquetes se capturan. Ejemplos: `tcp port 443`, `udp port 53`, `host 192.168.1.10`. La biblioteca de captura (libpcap en Linux, Npcap en Windows) compila la expresión a un pequeño programa de *bytecode*. Ese programa revisa cada trama y decide si se acepta o se descarta.

## ¿En qué momento se aplica?
Se aplica **durante la captura, antes de que el paquete llegue a Python**. En el programa, la expresión se pasa a `AsyncSniffer(filter=...)` (lo mismo que `sniff(filter=...)` del documento). Npcap/libpcap ejecuta el filtro en el controlador o el kernel. Scapy solo recibe los paquetes que cumplen la condición.

Antes de iniciar, `MotorCaptura.validarFiltro()` compila la expresión con `compile_filter()`. Si la sintaxis es incorrecta, muestra el error y no arranca la captura.

## Diferencia entre filtrar durante la captura y después
| | Durante la captura (BPF) | Después de capturar (p. ej. filtro de visualización en Wireshark o `lfilter` en Scapy) |
|---|---|---|
| Dónde se evalúa | Controlador/kernel (Npcap, libpcap) | En la aplicación, en Python |
| Paquetes descartados | Nunca se copian a la aplicación | Se copian, se decodifican y luego se ocultan |
| Recuperación | Lo que no pasó el filtro se pierde | Se puede cambiar el filtro y volver a ver todo |
| Costo | Muy bajo | Proporcional a todo el tráfico |

## Ventajas de BPF para reducir el trabajo del programa
* Menos copias del kernel al espacio de usuario y menos paquetes que decodifica Scapy, que es relativamente lento.
* Menor uso de CPU y de memoria: la `queue.Queue` y el búfer de PCAP solo guardan tráfico relevante.
* Menos riesgo de perder paquetes en ráfagas, porque la aplicación no se satura con tráfico que no interesa.
* El `.pcap` generado es más pequeño y contiene solo la evidencia de la prueba.

## Filtros mínimos incluidos en la interfaz
| Filtro | Expresión | Función |
|---|---|---|
| HTTP | `tcp port 80` | Tráfico TCP del puerto 80 |
| HTTPS | `tcp port 443` | Tráfico TCP del puerto 443 |
| DNS | `udp port 53` | Consultas y respuestas DNS sobre UDP |
| ICMP | `icmp` | Mensajes ICMP |
| TCP | `tcp` | Solo TCP |
| UDP | `udp` | Solo UDP |
| IP específica | `host <IP>` | Tráfico desde o hacia una IP |
| Red específica | `net <red>/24` | Tráfico de una red |
| Puerto específico | `port 443` | Tráfico TCP o UDP de un puerto |

Nota: `host 192.168.1.10` captura los paquetes donde esa IP es origen **o** destino. `src host 192.168.1.10` solo captura aquellos donde es **origen**.
