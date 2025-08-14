@echo off
chcp 65001 >nul
echo ================================================
echo   CONSTRUCCION COMPLETA - MONITOR DE RED
echo ================================================
echo.
echo ⚠️  IMPORTANTE: Este script debe ejecutarse como ADMINISTRADOR
echo.
pause

echo Paso 1: Verificando que estemos en la carpeta correcta...
if not exist "ventana_ip.py" (
    echo ❌ ERROR: No se encuentra el archivo ventana_ip.py
    echo.
    echo Asegúrate de que este script .bat esté en la misma carpeta
    echo que tu archivo ventana_ip.py
    echo.
    pause
    exit /b 1
)

echo ✓ Archivo ventana_ip.py encontrado
echo.

echo Paso 2: Instalando todas las dependencias...
echo (Esto puede tomar varios minutos...)
echo.

pip install --upgrade pip --quiet
if errorlevel 1 (
    echo ❌ Error actualizando pip
    pause
    exit /b 1
)

echo Instalando PyInstaller...
pip install pyinstaller --quiet
if errorlevel 1 (
    echo ❌ Error instalando PyInstaller
    pause 
    exit /b 1
)

echo Instalando dependencias básicas...
pip install scapy plyer psutil requests beautifulsoup4 --quiet
if errorlevel 1 (
    echo ❌ Error instalando dependencias básicas
    pause
    exit /b 1
)

echo Instalando Reportlab...
pip install reportlab --quiet
if errorlevel 1 (
    echo ❌ Error instalando Reportlab
    pause
    exit /b 1
)

echo Instalando Pefile...
pip install pefile --quiet
if errorlevel 1 (
    echo ❌ Error instalando Pefile
    pause
    exit /b 1
)

echo Instalando Androguard...
pip install androguard --quiet
if errorlevel 1 (
    echo ❌ Error instalando Androguard
    pause
    exit /b 1
)

echo Instalando LXML...
pip install lxml --quiet
if errorlevel 1 (
    echo ❌ Error instalando LXML
    pause
    exit /b 1
)

echo.
echo ✓ Todas las dependencias instaladas
echo.

echo Paso 3: Verificando que todo funcione...

python -c "import androguard.misc; print('✓ Androguard OK')" 2>nul || (
    echo ❌ Androguard no funciona correctamente
    echo Intentando solución alternativa...
    pip uninstall androguard -y --quiet
    pip install androguard==3.4.0a1 --quiet
    python -c "import androguard.misc; print('✓ Androguard OK (versión alternativa)')" 2>nul || (
        echo ❌ Androguard sigue fallando, continuando sin él...
        set ANDROGUARD_ERROR=1
    )
)

python -c "import reportlab.pdfgen; print('✓ Reportlab OK')" 2>nul || (
    echo ❌ Error con reportlab
    set REPORTLAB_ERROR=1
)

python -c "import pefile; print('✓ Pefile OK')" 2>nul || (
    echo ❌ Error con pefile
    set PEFILE_ERROR=1
)

python -c "import scapy.all; print('✓ Scapy OK')" 2>nul || (
    echo ❌ Error con scapy
    set SCAPY_ERROR=1
)

echo.
echo Paso 4: Creando ejecutable...
echo (Esto tomará varios minutos, por favor espera...)
echo.

rem Limpiar builds anteriores
if exist "build" rmdir /s /q "build" 2>nul
if exist "dist" rmdir /s /q "dist" 2>nul
if exist "*.spec" del /q "*.spec" 2>nul

rem Crear ejecutable con configuración completa
pyinstaller ^
    --onefile ^
    --windowed ^
    --name "MonitorRed_Completo" ^
    --icon=icono.ico ^
    --hidden-import psutil ^
    --hidden-import requests ^
    --hidden-import bs4 ^
    --hidden-import zipfile ^
    --hidden-import plyer.platforms.win.notification ^
    --hidden-import scapy.all ^
    --hidden-import scapy.layers.dns ^
    --hidden-import scapy.layers.l2 ^
    --hidden-import reportlab.lib.pagesizes ^
    --hidden-import reportlab.pdfgen.canvas ^
    --hidden-import pefile ^
    --hidden-import androguard ^
    --hidden-import androguard.misc ^
    --hidden-import androguard.core.androconf ^
    --hidden-import androguard.core.bytecodes.apk ^
    --hidden-import lxml.etree ^
    --collect-all androguard ^
    --collect-all reportlab ^
    --copy-metadata androguard ^
    --copy-metadata reportlab ^
    --copy-metadata lxml ^
    --add-data "*.csv;." ^
    --distpath dist ^
    --workpath build ^
    --specpath . ^
    ventana_ip.py

echo.
if exist "dist\MonitorRed_Completo.exe" (
    echo ================================================
    echo   ¡EJECUTABLE CREADO EXITOSAMENTE!
    echo ================================================
    echo.
    echo 📁 Ubicación: dist\MonitorRed_Completo.exe
    echo.
    
    for %%F in ("dist\MonitorRed_Completo.exe") do (
        set size=%%~zF
        echo 📏 Tamaño: %%~zF bytes
    )
    
    echo.
    echo ✅ FUNCIONALIDADES INCLUIDAS:
    echo [✓] Monitoreo de red en tiempo real
    echo [✓] Gestión de firewall de Windows
    echo [✓] Análisis de conexiones activas
    echo [✓] Historial de eventos
    echo [✓] Notificaciones del sistema
    echo [✓] Análisis de exposición IP
    
    if not defined ANDROGUARD_ERROR (
        echo [✓] Análisis completo de APK
    ) else (
        echo [⚠] Análisis básico de APK
    )
    
    if not defined REPORTLAB_ERROR (
        echo [✓] Exportación a PDF
    ) else (
        echo [⚠] Exportación a texto/CSV
    )
    
    if not defined PEFILE_ERROR (
        echo [✓] Análisis completo de EXE
    ) else (
        echo [⚠] Análisis básico de EXE
    )
    
    echo.
    echo 📋 INSTRUCCIONES DE USO:
    echo 1. Copia el archivo MonitorRed_Completo.exe a cualquier computadora
    echo 2. NO necesita Python instalado
    echo 3. SIEMPRE ejecutar como administrador (clic derecho → "Ejecutar como administrador")
    echo 4. El primer arranque puede tardar 10-30 segundos
    echo 5. Windows Defender podría mostrar una advertencia (es normal)
    echo.
    echo ¿Quieres probar el ejecutable ahora? (S/N)
    set /p respuesta=
    if /i "%respuesta%"=="S" (
        echo.
        echo Ejecutando MonitorRed_Completo.exe como administrador...
        powershell -Command "Start-Process '%cd%\dist\MonitorRed_Completo.exe' -Verb RunAs" 2>nul || (
            echo No se pudo ejecutar automáticamente.
            echo Navega a la carpeta 'dist' y ejecuta manualmente como administrador.
        )
    )
    
    echo.
    echo ✅ ¡PROCESO COMPLETADO!
    
) else (
    echo ================================================
    echo   ❌ ERROR: NO SE PUDO CREAR EL EJECUTABLE
    echo ================================================
    echo.
    echo POSIBLES CAUSAS:
    echo 1. 💾 Espacio insuficiente en disco
    echo 2. 🛡️  Antivirus bloqueando PyInstaller
    echo 3. 🔒 Permisos insuficientes (¿ejecutaste como admin?)
    echo 4. 💻 RAM insuficiente (se requieren ~4GB disponibles)
    echo 5. 📦 Alguna dependencia falló
    echo.
    echo SOLUCIONES:
    echo 1. Libera espacio en disco (necesitas ~500MB)
    echo 2. Deshabilita temporalmente el antivirus
    echo 3. Cierra otros programas para liberar RAM
    echo 4. Ejecuta este script como administrador
    echo.
    echo Si el problema persiste, revisa los mensajes de error arriba
    echo o usa la versión con funciones adaptativas.
)

echo.
echo Presiona cualquier tecla para salir...
pause >nul