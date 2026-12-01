# Manual de instalación

## Opción A: ejecutable (recomendada, sin Python)
1. Descomprimir `Analizador_Sniffer_Windows.zip`.
2. Abrir `Analizador de trafico de red Sniffer.exe` y aceptar el aviso de permisos de Administrador.
3. Si el equipo no tiene **Npcap**, el programa lo detecta y muestra el aviso **Falta un componente**:
   * **Instalar Npcap**: lo descarga de https://npcap.com y abre su instalador («I Agree» → «Install» → «Finish»). Al terminar, el programa se reinicia solo.
   * **Abrir sitio**: abre la página de descarga para instalarlo a mano.

> Npcap no se incluye en el ZIP porque su licencia gratuita no permite redistribuirlo ni instalarlo en modo silencioso. Si el equipo ya tiene Wireshark, normalmente Npcap ya está instalado.

## Opción B: código fuente
1. Instalar **Python 3.10 o superior** (marcar *Add Python to PATH*).
2. Instalar **Npcap** (solo Windows; en Linux se usa libpcap).
3. Abrir una terminal **como Administrador** en la carpeta `network_sniffer`:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python main.py
   ```
   En Linux: `sudo venv/bin/python main.py`

## Generar el ejecutable
* **En Windows:** doble clic en `build\build_win.bat`. Solo requiere Python; el script instala lo demás y deja el ZIP en `build\Analizador_Sniffer_Windows.zip`.
* **Sin Windows:** cada push a `main` en GitHub compila el `.exe` con GitHub Actions y lo publica en *Releases* con un enlace de descarga.

## Dependencias
| Paquete | Uso |
|---|---|
| scapy ≥ 2.6 | Captura (AsyncSniffer), disección y escritura PCAP |
| PySide6 ≥ 6.5 | Interfaz gráfica (Qt) |
| pyinstaller ≥ 6.0 | Solo para generar el `.exe` |
| Npcap | Controlador de captura en Windows |
| Wireshark | Validación de los `.pcap` |
| psutil | Tráfico en vivo de cada red en el selector |
| pillow (opcional) | Solo para regenerar el pixel art (`assets/generar_pixel_art.py`) |

## Regenerar la interfaz después de editarla en Qt Creator
```
pyside6-rcc assets/recursos.qrc -o ui/recursos_rc.py
pyside6-uic --from-imports ui/mainwindow.ui -o ui/ui_mainwindow.py
pyside6-uic --from-imports ui/pantalla_carga.ui -o ui/ui_pantalla_carga.py
pyside6-uic --from-imports ui/selector_red.ui -o ui/ui_selector_red.py
pyside6-uic --from-imports ui/tarjeta_red.ui -o ui/ui_tarjeta_red.py
```
`build\build_win.bat` hace estos pasos automáticamente.
