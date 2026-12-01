# Manual de usuario: Analizador de tráfico de red Sniffer

## 1. Al abrir
1. Aparece la pantalla de carga mientras se prepara Scapy y se detectan las redes.
2. Si falta **Npcap** (solo Windows), aparece el aviso **Falta un componente**. Pulsa **Instalar Npcap** y sigue su asistente; al terminar, el analizador se reinicia solo.
3. Se abre **¿Qué red quieres analizar?**:
   * Cada tarjeta es una red: Wi-Fi, cable, tu propia computadora (loopback) o red virtual. Muestra su IP y MAC, y sus barritas muestran el tráfico en vivo.
   * La insignia **más activa** marca la red con más tráfico en ese momento.
   * Al tocar una tarjeta, a la derecha aparece su información: tipo, IP, MAC, datos recibidos y enviados, y actividad.
   * En **¿Qué quieres ver?** eliges un filtro inicial.
   * **Analizar esta red** (o doble clic en la tarjeta) empieza a capturar. **Solo abrir** la deja elegida sin capturar.

## 2. La ventana principal: un escritorio de paneles
Cada panel es una ventanita:

| Acción | Cómo |
|---|---|
| Mover | Arrastrar desde su barra de título |
| Cambiar tamaño | Arrastrar la esquina inferior derecha |
| Minimizar | Botón ▁ → queda como pestaña en la barra de tareas |
| Maximizar / restaurar | Botón □ o doble clic en la barra de título |
| Cerrar | Botón ✕ → se vuelve a abrir desde **Ver** o **Paneles** |
| Volver a acomodar todo | **Ver → Ordenar ventanas** (Ctrl+R) |

La **barra de tareas** de abajo tiene una pestaña por panel. Clic en un panel minimizado lo restaura; clic en el panel activo lo minimiza. El botón **Paneles** abre el mismo menú que **Ver**. A la derecha aparecen los mensajes y la memoria usada.

## 3. Paneles
### 1. Configuración de captura
| Control | Función |
|---|---|
| Interfaz de red / **Elegir red** | Red en la que se captura; "Elegir red" abre el selector con tarjetas |
| **Actualizar** | Vuelve a detectar las redes |
| Filtro BPF (lista + campo) | Filtros mínimos del documento o una expresión propia. Enter inicia |
| **Validar** | Comprueba la sintaxis; si es inválido, el campo se marca en rojo |
| Modo promiscuo | La tarjeta acepta también tramas para otros equipos (si la red lo permite) |
| **Iniciar / Detener** | F5 / F6 |
| **Limpiar** | Borra la tabla y los paquetes en memoria (Ctrl+L) |
| **Guardar PCAP** | Exporta los paquetes a `.pcap` (Ctrl+S) |
| Indicador de estado | *Detenido* (lavanda), *Capturando* (rosa, el corazón late) o *Error* |
| Contador | Total de paquetes capturados |
| Máx. paquetes en memoria | Cuántos paquetes recientes se conservan |
| Seguir al último paquete | La tabla baja sola |

### 2. Listado de paquetes
Columnas: No., Tiempo, MAC origen y destino, IP origen y destino, Protocolo, Puerto origen y destino, Longitud e Info. El color de la fila depende del protocolo.

### 3. Detalle por capas
Al seleccionar un paquete: Trama, Ethernet, IPv4, TCP/UDP/ICMP y, si corresponde, DNS, HTTP o HTTPS/TLS. Las etiquetas base son las mismas del `sniffer.py` original.

### 4. Carga útil
Muestra el desplazamiento, los bytes en hexadecimal y su ASCII; los bytes no imprimibles aparecen como `.`. La casilla **Mostrar la trama completa** incluye los encabezados.

### 5. Estadísticas
Paquetes, datos, paquetes por segundo, duración, barras por protocolo y gráfica de actividad.

## 4. Menús
* **Archivo:** Elegir red (Ctrl+N), Guardar PCAP (Ctrl+S), Salir.
* **Captura:** Iniciar (F5), Detener (F6), Limpiar (Ctrl+L).
* **Ver:** Ordenar ventanas y mostrar u ocultar cada panel.
* **Ayuda:** Guía rápida (F1), Diagnóstico (comprueba Scapy, Npcap, permisos e interfaces) y Acerca de.
