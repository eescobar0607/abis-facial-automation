@echo off
echo Abriendo reporte Allure...
cd /d "%~dp0"

echo Ruta APPDATA: %APPDATA%
echo Verificando allure.bat...
if exist "%APPDATA%\npm\node_modules\allure-commandline\dist\bin\allure.bat" (
    echo allure.bat encontrado OK
) else (
    echo NO encontrado con APPDATA
    dir "%APPDATA%\npm\node_modules\allure-commandline\dist\bin\"
)

set JAVA_HOME=C:\Program Files\Java\jdk-21
set PATH=%JAVA_HOME%\bin;%PATH%

call "%APPDATA%\npm\node_modules\allure-commandline\dist\bin\allure.bat" serve allure-results
pause
