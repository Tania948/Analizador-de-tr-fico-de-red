===============================================================================
  ANALIZADOR DE TRÁFICO DE RED SNIFFER
  Python + Scapy + interfaz gráfica Qt (PySide6, diseñada en Qt Creator)
  Proyecto 3 - Redes de Computadoras - ESCOM IPN
===============================================================================

-------------------------------------------------------------------------------
 PARA USARLO (Windows, sin instalar nada)
-------------------------------------------------------------------------------
  1. Descomprime el ZIP.
  2. Abre la carpeta y da doble clic en:
         Analizador de trafico de red Sniffer.exe
  3. Acepta el permiso de Administrador (sin él no se puede capturar).
  4. Si aparece "Falta un componente: Npcap", pulsa "Instalar Npcap".
     Se descarga del sitio oficial y se abre su instalador: pulsa
     "I Agree" -> "Install" -> "Finish". El analizador se reinicia solo.
     (Si tienes Wireshark instalado, normalmente ya tienes Npcap.)
  5. En "¿Qué red quieres analizar?" toca la tarjeta de tu red (la que
     dice "más activa" suele ser la que usas) y pulsa "Analizar esta red".

  Si Windows muestra "Windows protegió su PC": pulsa "Más información" y
  luego "Ejecutar de todas formas". Aparece porque el programa no está
  firmado digitalmente.

  Npcap no viene dentro del ZIP porque su licencia gratuita no permite
  redistribuirlo ni instalarlo en modo silencioso; por eso el programa lo
  descarga e instala con tu permiso la primera vez.


-------------------------------------------------------------------------------
 QUÉ HACE
-------------------------------------------------------------------------------
Captura paquetes en tiempo real en la red que elijas, aplica filtros BPF
durante la captura, muestra cada paquete en una tabla, desglosa sus capas
(Ethernet, IPv4, TCP/UDP/ICMP, DNS/HTTP/HTTPS), muestra su carga útil en
hexadecimal + ASCII, dibuja estadísticas por protocolo y guarda la captura en
formato .pcap para abrirla en Wireshark.

La ventana funciona como un pequeño escritorio: cada panel se mueve desde su
barra de título, se agranda desde la esquina y tiene botones de minimizar,
maximizar y cerrar. Abajo hay una barra de tareas con una pestaña por panel.
"Ver -> Ordenar ventanas" (Ctrl+R) los acomoda de nuevo.


-------------------------------------------------------------------------------
 GENERAR EL .EXE (solo quien desarrolla)
-------------------------------------------------------------------------------
  Opción A - En Windows (requiere Python 3.10+ de python.org):
      Doble clic en  build\build_win.bat
      Crea su propio entorno virtual, instala todo, compila la interfaz,
      genera el .exe y deja el ZIP en  build\Analizador_Sniffer_Windows.zip

  Opción B - GitHub Actions (sin Windows):
      Cada push a la rama main compila el .exe en una máquina Windows de
      GitHub y lo publica en la sección "Releases" del repositorio, con un
      enlace de descarga para compartir.

  PyInstaller solo genera ejecutables para el sistema en el que se ejecuta;
  un .exe de Windows se compila en Windows.


-------------------------------------------------------------------------------
 EJECUTAR DESDE EL CÓDIGO FUENTE
-------------------------------------------------------------------------------
  Terminal COMO ADMINISTRADOR en la carpeta del proyecto:
      python -m venv venv
      venv\Scripts\activate
      pip install -r requirements.txt
      python main.py
  En Linux:  sudo venv/bin/python main.py   (usa libpcap; no necesita Npcap)


-------------------------------------------------------------------------------
 ESTRUCTURA
-------------------------------------------------------------------------------
  main.py                 Arranque, pantalla de carga y coordinación UI <-> core.
                          Un QTimer (equivalente a root.after() de Tkinter)
                          vacía la cola de paquetes cada 100 ms.
  core/                   LÓGICA DE RED (Python + Scapy)
    sniffer_engine.py     Interfaces, BPF, AsyncSniffer + queue.Queue, tráfico por
                          interfaz (psutil), diagnóstico y Npcap.
    packet_parser.py      Base de sniffer.py + DNS, HTTP, HTTPS/TLS y Hex/ASCII.
    pcap_manager.py       Búfer acotado de paquetes y exportación .pcap.
  vistas/                 COMPORTAMIENTO DE LA INTERFAZ (Python)
    escritorio.py         Ventanas movibles: minimizar, maximizar, cerrar, ordenar.
    selector_red.py       Pantalla "¿Qué red quieres analizar?".
    graficas.py           Gráficas pixel (colores definidos en el .ui).
    destellos.py          Destellos pixel art al cargar.
  ui/                     DISEÑO (Qt Creator)
    mainwindow.ui         Ventana principal, paneles, menús y hoja de estilos.
    pantalla_carga.ui     Pantalla de carga.
    selector_red.ui       Selector de red.
    tarjeta_red.ui        Tarjeta de cada red.
    ui_*.py, recursos_rc.py   GENERADOS desde los .ui y el .qrc. No editar.
  assets/                 recursos.qrc, pixel art, fuentes (SIL OFL) e icon.ico.
  captures/               Archivos .pcap de evidencia.
  docs/                   Manuales, cumplimiento del PDF, BPF, PyQt y pruebas.
  build/build_win.bat     Genera el .exe y el ZIP.
  .github/workflows/      Compilación automática en GitHub Actions.

  Lo visual (colores, fuentes, bordes, íconos, colores de la tabla y de las
  gráficas) está en los .ui; Python solo tiene lógica. No hay código C++.


-------------------------------------------------------------------------------
 EDITAR LA INTERFAZ EN QT CREATOR
-------------------------------------------------------------------------------
  1. Abre cualquier ui/*.ui en Qt Creator (modo Design). Los íconos salen de
     assets/recursos.qrc y el estilo está en la propiedad styleSheet.
     Los 5 paneles están en "pilaPaneles" (una página por panel); al ejecutar,
     Python los convierte en ventanas movibles.
  2. Regenera el código Python (o ejecuta build\build_win.bat):
       pyside6-rcc assets/recursos.qrc -o ui/recursos_rc.py
       pyside6-uic --from-imports ui/mainwindow.ui -o ui/ui_mainwindow.py
       (igual para pantalla_carga, selector_red y tarjeta_red)
  3. No cambies los objectName (btnIniciar, tblPaquetes, ...): Python los usa.


-------------------------------------------------------------------------------
 VALIDACIÓN CON WIRESHARK
-------------------------------------------------------------------------------
  * Guarda la captura (Ctrl+S) y ábrela en Wireshark (Archivo > Abrir).
  * Compara número de paquetes, MAC/IP, puertos, protocolo y longitud.
  * En vivo: usa en Wireshark el MISMO filtro como "filtro de captura".
  * docs/plan_de_pruebas.md tiene las 11 pruebas del documento.
  * captures/ejemplo_sintetico.pcap tiene 13 paquetes FABRICADOS con Scapy
    para probar sin red; no sustituye las evidencias reales.


-------------------------------------------------------------------------------
 SOLUCIÓN DE PROBLEMAS
-------------------------------------------------------------------------------
  No aparecen redes / "Falta un componente"  -> "Instalar Npcap" o npcap.com.
  "Permiso denegado"                          -> Ejecutar como Administrador.
  "Filtro BPF inválido"                       -> Ej.: "tcp port 80", no "tcp prt 80".
  No aparece HTTP     -> Casi todo es HTTPS; usa  python -m http.server 80
                         en otra PC de la red y visítala.
  Solo veo mi tráfico -> En redes con switch solo llega el tráfico propio,
                         broadcast y multicast, aunque haya modo promiscuo.
  Ayuda -> Diagnóstico muestra si Scapy detecta las redes y si Npcap funciona.
