# Justificación del uso de Qt (PySide6) en lugar de Tkinter

El documento del proyecto recomienda Tkinter, pero permite PyQt si se justifica su uso. Usamos **Qt para Python (PySide6)**. Es el binding oficial de Qt y tiene la misma API que PyQt6: los mismos widgets, archivos `.ui` y el mismo modelo de señales. Estas son las razones:

1. **La tabla de paquetes tiene 11 columnas y puede tener miles de filas.** Usamos `QTableView` con un modelo propio (`QAbstractTableModel`): la vista solo dibuja las filas visibles, así que la ventana sigue fluida con 10 000 paquetes. El `ttk.Treeview` de Tkinter crea un elemento por fila y se vuelve lento con capturas grandes.
2. **El diseño está separado de la lógica.** Las ventanas se diseñaron visualmente en Qt Creator (`ui/mainwindow.ui`, `ui/pantalla_carga.ui`, `ui/selector_red.ui`, `ui/tarjeta_red.ui`) con sus cuatro secciones, divisores redimensionables y hoja de estilos. Los íconos y fuentes pixel se integran con el sistema de recursos de Qt (`assets/recursos.qrc`), así que el ejecutable no depende de archivos sueltos. Esos archivos solo contienen presentación. La captura, los filtros y el análisis están en `core/` (Python). Con Tkinter, el diseño tendría que escribirse a mano en el mismo código.
3. **La concurrencia es ordenada.** `QTimer` es el equivalente directo de `root.after()`. Se ejecuta en el hilo principal y vacía la `queue.Queue` que llena `AsyncSniffer` desde su propio hilo. Se respeta así lo que pide el documento: captura en segundo plano y actualización de la interfaz sin bloqueo.
4. **Ventanas dentro de la aplicación.** `QMdiArea` permite que cada sección sea una ventana que se mueve, minimiza, maximiza y cierra, algo que Tkinter no trae resuelto.
5. **Los paneles de detalle son jerárquicos.** `QTreeWidget` muestra cada capa (Ethernet, IPv4, TCP/UDP/ICMP, DNS/HTTP) como un nodo que se puede expandir, igual que en Wireshark.
6. **Se puede distribuir.** PyInstaller empaqueta PySide6 sin configuración extra y con `--uac-admin` el `.exe` pide permisos de Administrador, que son necesarios para capturar.
7. **Licencia.** PySide6 se distribuye bajo LGPL, así que se puede repartir el ejecutable sin restricciones adicionales para un proyecto académico.

Desventaja reconocida: PySide6 se instala aparte (`pip install PySide6`) y aumenta el tamaño del ejecutable (unos 200 MB en `--onedir`). Para este proyecto lo compensan el rendimiento de la tabla y la separación diseño/lógica.

> Si se requiere usar PyQt6 en lugar de PySide6, basta con cambiar los `import` de `PySide6` por `PyQt6`, `Signal` por `pyqtSignal`, y generar la interfaz con `pyuic6`.
