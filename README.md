# JARVIS CON LA MANO 🖐️ — ESP32 + MPU-6050

Giras la mano y **la ventana cambia de monitor**. El ESP32 se conecta por Bluetooth y Windows 11 lo ve como un teclado: **no se instala nada en la PC**.

> 🚧 **Versión 1.1.0 en pruebas:** ya detecta gestos y mueve ventanas en una placa real; falta terminar de probar todo.

## 🧰 Materiales

| Componente | Notas |
|---|---|
| ESP32 normal de 38 pines | No sirven el S2 ni el S3 con este `firmware.bin` |
| MPU-6050 (GY-521) | Acelerómetro y giroscopio; aquí se usa el giroscopio |
| Botón pulsador | |
| Cable USB **de datos** | Para grabar y dar corriente |
| Power bank (opcional) | Algunos se apagan solos porque el ESP32 gasta poco |

## 🔌 Conexiones

![Diagrama](diagrama.png)

| De | A |
|---|---|
| MPU-6050 VCC | **3V3** |
| MPU-6050 GND | GND (junto a G23) |
| MPU-6050 SCL | **G22** |
| MPU-6050 SDA | **G21** |
| Botón | **G4** y GND (junto a G21) |

El dibujo es de la placa de **38 pines**. Si la tuya es de 30, los pines están en otro lugar: guíate por el **nombre** (G21 también puede decir D21).

Paso a paso animado: **[ver la presentación](https://programadornovato.github.io/JARVIS-MANO-ESP32/PRESENTACION_JARVIS.html)** (ENTER avanza).

## ⚡ Grabar el firmware

1. Conecta el ESP32 y abre https://esptool.spacehuhn.com en Chrome o Edge. Pulsa **Connect**.
2. Pulsa **Erase** y espera. Esto borra lo que tenía la placa.
3. Dirección **`0x0`**, elige **[`firmware.bin`](firmware/firmware.bin)** y pulsa **Program**.
4. Pulsa **Disconnect** y presiona **EN**.

Si no conecta, mantén pulsado **BOOT** mientras pulsas **Connect**.

## 🖥️ Conectar a Windows 11

1. Configuración > **Bluetooth y dispositivos** > **Agregar dispositivo** > **Bluetooth**.
2. Elige **JARVIS Mano**.

Si vuelves a grabar el ESP32, quita el dispositivo de Windows y agrégalo otra vez.

## 🖐️ Usarlo

Pon el sensor plano sobre la mano, con los chips hacia arriba y la **flecha Y hacia los dedos**. Al encender, deja la mano quieta 3 segundos.

**Mantén pulsado el botón, gira la mano y suelta.** Cada pulsación hace un solo gesto, en la ventana activa.

| Gesto | Atajo | Resultado |
|---|---|---|
| Izquierda / derecha | Win + Shift + ← / → | Cambia de monitor |
| Arriba | Win + ↑ | Maximiza |
| Abajo | Win + ↓ | Restaura; otra vez, minimiza |

## 👀 Ver el movimiento en vivo

Abre **[VER_MOVIMIENTO](https://programadornovato.github.io/JARVIS-MANO-ESP32/VER_MOVIMIENTO.html)** en Chrome o Edge con el ESP32 conectado por USB, pulsa **Conectar ESP32** y elige su puerto. Muestra el giro, el botón, el Bluetooth, el sensor y el gesto detectado. Necesita el firmware 1.1.0.

Si tu placa tiene LED en G2, se queda fijo al presionar el botón y parpadea al detectar un gesto.

## 🩺 Problemas comunes

| Síntoma | Solución |
|---|---|
| Sensor "Sin señal" o "No encuentro el MPU-6050" | Cable flojo o pines sin soldar: revisa VCC, GND, SDA y SCL |
| Nunca dice "Sensor listo" | Deja la mano quieta mientras calibra |
| Izquierda y derecha no hacen nada | Hacen falta dos monitores |
| Se mueve al revés | Cambia `INVERTIR_HORIZONTAL` o `INVERTIR_VERTICAL` en el `.ino` |
| Le cuesta detectar, o detecta de más | Baja o sube `VEL_MINIMA` en `gestos.h` |

## 🛠️ Compilar

`compilar.bat` genera `firmware/firmware.bin`. Usa el core ESP32 1.0.6 y la librería **ESP32 BLE Keyboard** 0.3.2.

---
Hecho por **Programador Novato** 🧡
