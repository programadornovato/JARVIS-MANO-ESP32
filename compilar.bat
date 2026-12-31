@echo off
rem =====================================================================
rem  compilar.bat : compila el programa y deja firmware\firmware.bin
rem  (un solo archivo para grabar en 0x0 con https://esptool.spacehuhn.com)
rem
rem  Usa el Arduino IDE 2, su core ESP32 1.0.6 y la libreria
rem  "ESP32 BLE Keyboard". No instala ni cambia nada.
rem =====================================================================
setlocal
set "ROOT=%~dp0"
set "CLI=%LOCALAPPDATA%\Programs\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe"
set "PKG=%LOCALAPPDATA%\Arduino15\packages\esp32"
set "CORE=%PKG%\hardware\esp32\1.0.6"
set "ESPTOOL=%PKG%\tools\esptool_py\4.5.1\esptool.exe"
set "FQBN=esp32:esp32:esp32:PartitionScheme=default,FlashMode=dio,FlashFreq=40,FlashSize=4M"
set "BUILD=%TEMP%\build_jarvis_mano"
set "OUT=%ROOT%firmware"
set "APP=%BUILD%\ACELEROMETRO JARVIS ESP32.ino"

if not exist "%CLI%" echo [ERROR] No encuentro arduino-cli. Instala el Arduino IDE 2.& exit /b 1
if not exist "%CORE%" echo [ERROR] Falta el core ESP32 1.0.6 en el Arduino IDE.& exit /b 1
if not exist "%ESPTOOL%" echo [ERROR] Falta esptool 4.5.1.& exit /b 1

echo Compilando...
"%CLI%" compile -j 0 --fqbn %FQBN% --libraries "%ROOT%..\libraries" --build-path "%BUILD%" "%ROOT%."
if errorlevel 1 echo [ERROR] La compilacion fallo.& exit /b 1

rem Oculta el usuario de Windows que queda en las rutas y rehace el .bin
powershell -NoProfile -Command "$e=[Text.Encoding]::GetEncoding(28591); $f=$env:APP+'.elf'; $t=[IO.File]::ReadAllText($f,$e); $u=$env:USERNAME; [IO.File]::WriteAllText($f,$t.Replace('\Users\'+$u+'\','\Users\'+('x'*$u.Length)+'\'),$e)"
if errorlevel 1 echo [ERROR] No se pudo limpiar el firmware.& exit /b 1
"%ESPTOOL%" --chip esp32 elf2image --flash_mode dio --flash_freq 40m --flash_size 4MB -o "%APP%.bin" "%APP%.elf"
if errorlevel 1 echo [ERROR] No se pudo crear el programa.& exit /b 1

if not exist "%OUT%" mkdir "%OUT%"
"%ESPTOOL%" --chip esp32 merge_bin -o "%OUT%\firmware.bin" --flash_mode dio --flash_freq 40m --flash_size 4MB --fill-flash-size 4MB 0x1000 "%CORE%\tools\sdk\bin\bootloader_dio_40m.bin" 0x8000 "%APP%.partitions.bin" 0xe000 "%CORE%\tools\partitions\boot_app0.bin" 0x10000 "%APP%.bin"
if errorlevel 1 echo [ERROR] No se pudo unir el firmware.& exit /b 1
echo.
echo Listo: %OUT%\firmware.bin  (grabar en 0x0)
endlocal
exit /b 0
