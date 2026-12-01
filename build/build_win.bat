@echo off
REM ==========================================================================
REM  build_win.bat - Genera el .exe del Analizador de trafico de red Sniffer y su ZIP
REM
REM  Uso: doble clic sobre este archivo (o ejecutarlo desde cualquier carpeta).
REM  Unico requisito: Python 3.10 o superior instalado (python.org).
REM
REM  Pasos que realiza:
REM    1. Busca Python y crea un entorno virtual propio en build\venv
REM    2. Instala las dependencias de requirements.txt
REM    3. Compila los recursos y las interfaces de Qt Creator:
REM         assets\recursos.qrc -> ui\recursos_rc.py   (pyside6-rcc)
REM         ui\*.ui             -> ui\ui_*.py           (pyside6-uic)
REM    4. Genera build\dist\%NOMBRE%\%NOMBRE%.exe (PyInstaller)
REM    5. Copia README.txt y captures\ junto al .exe
REM    6. Crea build\Analizador_Sniffer_Windows.zip
REM ==========================================================================
setlocal EnableExtensions
title Analizador de trafico de red Sniffer - generando ejecutable
cd /d "%~dp0\.."
set "RAIZ=%CD%"
set "VENV=%RAIZ%\build\venv"
set "VPY=%VENV%\Scripts\python.exe"
set "NOMBRE=Analizador de trafico de red Sniffer"
set "ZIP=%RAIZ%\build\Analizador_Sniffer_Windows.zip"

echo.
echo  ==== Analizador de trafico de red Sniffer: generar ejecutable ====
echo.

REM ---------------------------------------------------------------- 1. Python
set "PYTHON="
where py >nul 2>nul
if not errorlevel 1 set "PYTHON=py -3"
if not defined PYTHON (
    where python >nul 2>nul
    if not errorlevel 1 set "PYTHON=python"
)
if not defined PYTHON goto :sinPython
%PYTHON% -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if errorlevel 1 goto :sinPython

echo [1/6] Preparando entorno virtual en build\venv ...
if not exist "%VPY%" (
    %PYTHON% -m venv "%VENV%"
    if errorlevel 1 goto :error
)

REM ---------------------------------------------------------- 2. Dependencias
echo [2/6] Instalando dependencias (la primera vez tarda unos minutos) ...
"%VPY%" -m pip install --upgrade pip --quiet
"%VPY%" -m pip install -r "%RAIZ%\requirements.txt" --quiet
if errorlevel 1 goto :error

REM ------------------------------------------------- 3. Recursos e interfaz Qt
echo [3/6] Compilando recursos e interfaz de Qt Creator ...
"%VENV%\Scripts\pyside6-rcc.exe" "%RAIZ%\assets\recursos.qrc" -o "%RAIZ%\ui\recursos_rc.py"
if errorlevel 1 goto :error
for %%F in (mainwindow pantalla_carga selector_red tarjeta_red) do (
    "%VENV%\Scripts\pyside6-uic.exe" --from-imports "%RAIZ%\ui\%%F.ui" -o "%RAIZ%\ui\ui_%%F.py"
    if errorlevel 1 goto :error
)

REM --------------------------------------------------------- 4. PyInstaller
echo [4/6] Generando el ejecutable con PyInstaller ...
REM --onedir   : carpeta con el .exe y sus DLL (arranca rapido, menos falsos positivos de antivirus)
REM --windowed : sin ventana de consola
REM --uac-admin: Windows pide permisos de Administrador al abrir el .exe (necesario para capturar)
REM --collect-submodules: Scapy carga sus capas dinamicamente; asi no se pierden
REM --exclude-module: dependencias opcionales de Scapy que no se usan (pesan mucho)
if exist "%RAIZ%\build\dist\%NOMBRE%" rmdir /s /q "%RAIZ%\build\dist\%NOMBRE%"
"%VPY%" -m PyInstaller --noconfirm --clean --onedir --windowed --uac-admin ^
  --name "%NOMBRE%" ^
  --icon "%RAIZ%\assets\icon.ico" ^
  --distpath "%RAIZ%\build\dist" ^
  --workpath "%RAIZ%\build\work" ^
  --specpath "%RAIZ%\build" ^
  --paths "%RAIZ%" ^
  --collect-submodules scapy.layers ^
  --collect-submodules scapy.arch ^
  --collect-submodules scapy.libs ^
  --exclude-module matplotlib --exclude-module numpy --exclude-module scipy ^
  --exclude-module pandas --exclude-module IPython --exclude-module PIL ^
  --exclude-module tkinter --exclude-module pkg_resources ^
  "%RAIZ%\main.py"
if errorlevel 1 goto :error

REM ------------------------------------------------------- 5. Archivos extra
echo [5/6] Copiando README y capturas de ejemplo ...
copy /y "%RAIZ%\README.txt" "%RAIZ%\build\dist\%NOMBRE%\" >nul
xcopy /e /i /y "%RAIZ%\captures" "%RAIZ%\build\dist\%NOMBRE%\captures" >nul

REM ------------------------------------------------------------------ 6. ZIP
echo [6/6] Creando el ZIP ...
REM Se usa zipfile de Python: Compress-Archive de PowerShell 5 guarda rutas con "\"
if exist "%ZIP%" del /q "%ZIP%"
"%VPY%" -c "import shutil, sys; shutil.make_archive(sys.argv[1], 'zip', sys.argv[2], sys.argv[3])" "%RAIZ%\build\Analizador_Sniffer_Windows" "%RAIZ%\build\dist" "%NOMBRE%"
if errorlevel 1 goto :error

echo.
echo  Listo :)
echo    Ejecutable : build\dist\%NOMBRE%\%NOMBRE%.exe
echo    ZIP        : build\Analizador_Sniffer_Windows.zip
echo.
echo  Si el equipo no tiene Npcap, el programa ofrece descargarlo e instalarlo.
goto :fin

:sinPython
echo.
echo  No se encontro Python 3.10 o superior.
echo  Instalalo desde https://www.python.org/downloads/
echo  (marca la casilla "Add Python to PATH") y vuelve a ejecutar este archivo.
goto :error

:error
echo.
echo  *** La compilacion fallo. Revisa los mensajes anteriores. ***
if not defined CI pause
exit /b 1

:fin
if not defined CI pause
endlocal
