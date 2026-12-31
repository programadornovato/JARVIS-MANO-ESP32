/*
  JARVIS CON LA MANO - ESP32 normal + MPU-6050 (GY-521)
  Windows 11 lo ve como un teclado Bluetooth.

  MPU-6050: VCC -> 3.3V   GND -> GND   SDA -> GPIO 21   SCL -> GPIO 22
  Boton:    GPIO 4 -> boton -> GND

  Coloca el sensor plano sobre la mano, con los chips hacia arriba
  y la flecha Y apuntando hacia los dedos.

  Uso: manten pulsado el boton, gira la mano y suelta el boton.
  Prueba sin sensor: escribe i, d, a o b en el Monitor Serie (115200).
*/
#include <Wire.h>
#include <BleKeyboard.h>
#include "gestos.h"

const int PIN_SDA = 21, PIN_SCL = 22, PIN_BOTON = 4;
const int PIN_LED = 2;   // LED azul de la placa (algunas de 38 pines no lo traen)

const bool USAR_BOTON = true;          // false = sin boton (mas falsas activaciones)
const bool CAMBIAR_DE_MONITOR = true;  // false = acoplar a la mitad de la pantalla
const bool INVERTIR_HORIZONTAL = false;
const bool INVERTIR_VERTICAL = false;

const uint8_t MPU = 0x68;
const float LSB_POR_GRADO = 32.8;      // rango de +-1000 grados/s
const unsigned long PERIODO_US = 10000; // 100 lecturas por segundo

BleKeyboard teclado("JARVIS Mano", "ProgramadorNov", 100);
DetectorGestos detector;
float ceroX = 0, ceroZ = 0;
bool sensorListo = false, estabaConectado = false;
unsigned long ultimaLectura = 0, ultimoIntento = 0;
bool verEnVivo = false;            // lo activa VER_MOVIMIENTO.html
unsigned long ultimoEnvio = 0, parpadeoHasta = 0;
float picoV = 0, picoH = 0;

bool escribirMPU(uint8_t registro, uint8_t valor) {
  Wire.beginTransmission(MPU);
  Wire.write(registro);
  Wire.write(valor);
  return Wire.endTransmission() == 0;
}

// Lee el giroscopio en grados/s
bool leerGiro(float &x, float &z) {
  Wire.beginTransmission(MPU);
  Wire.write(0x43);
  if (Wire.endTransmission(false) != 0) return false;
  if (Wire.requestFrom((int)MPU, 6) != 6) return false;
  int16_t v[3];
  for (int i = 0; i < 3; i++) {
    uint8_t alto = Wire.read();
    uint8_t bajo = Wire.read();
    v[i] = (int16_t)((alto << 8) | bajo);
  }
  x = v[0] / LSB_POR_GRADO;
  z = v[2] / LSB_POR_GRADO;
  return true;
}

bool iniciarSensor() {
  // despertar, filtro de 44 Hz, giroscopio a +-1000 grados/s
  if (!escribirMPU(0x6B, 0x01) || !escribirMPU(0x1A, 0x03) || !escribirMPU(0x1B, 0x10)) {
    Serial.println("No encuentro el MPU-6050. Revisa VCC, GND, SDA y SCL.");
    return false;
  }
  delay(100);
  Serial.println("Calibrando: deja la mano quieta 1 segundo...");
  const int N = 100;
  float sx = 0, sz = 0, minX = 1e6, maxX = -1e6, minZ = 1e6, maxZ = -1e6;
  for (int i = 0; i < N; i++) {
    float x, z;
    if (!leerGiro(x, z)) return false;
    sx += x; sz += z;
    minX = min(minX, x); maxX = max(maxX, x);
    minZ = min(minZ, z); maxZ = max(maxZ, z);
    delay(10);
  }
  if (maxX - minX > 15 || maxZ - minZ > 15) {
    Serial.println("Se movio durante la calibracion. Lo intento otra vez.");
    return false;
  }
  ceroX = sx / N;
  ceroZ = sz / N;
  Serial.println("Sensor listo.");
  return true;
}

// Datos para VER_MOVIMIENTO.html: vertical, horizontal, boton, bluetooth, sensor, espera
void enviarEstado() {
  if (!verEnVivo || millis() - ultimoEnvio < 50) return;
  ultimoEnvio = millis();
  Serial.printf("D,%d,%d,%d,%d,%d,%d\n", (int)picoV, (int)picoH,
                digitalRead(PIN_BOTON) == LOW, teclado.isConnected(), sensorListo,
                detector.esperando());
  picoV = picoH = 0;
}

// Fijo = boton presionado. Parpadeo rapido = gesto detectado.
void actualizarLed() {
  bool encendido = digitalRead(PIN_BOTON) == LOW;
  if (millis() < parpadeoHasta) encendido = (millis() / 60) % 2;
  digitalWrite(PIN_LED, encendido);
}

void ejecutar(Gesto g) {
  parpadeoHasta = millis() + 700;
  const char *nombres[] = {"", "IZQUIERDA", "DERECHA", "ARRIBA", "ABAJO"};
  Serial.print("Gesto: ");
  Serial.println(nombres[g]);
  if (!teclado.isConnected()) {
    Serial.println("  (Bluetooth sin conectar: no se envio)");
    return;
  }
  uint8_t flecha = g == IZQUIERDA ? KEY_LEFT_ARROW
                 : g == DERECHA   ? KEY_RIGHT_ARROW
                 : g == ARRIBA    ? KEY_UP_ARROW
                                  : KEY_DOWN_ARROW;
  teclado.press(KEY_LEFT_GUI);
  if (CAMBIAR_DE_MONITOR && (g == IZQUIERDA || g == DERECHA)) teclado.press(KEY_LEFT_SHIFT);
  delay(20);
  teclado.press(flecha);
  delay(50);
  teclado.releaseAll();
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_BOTON, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  Wire.begin(PIN_SDA, PIN_SCL);
  Wire.setClock(400000);
  teclado.begin();
  Serial.println("Empareja \"JARVIS Mano\" en Windows 11.");
}

void loop() {
  bool conectado = teclado.isConnected();
  if (conectado != estabaConectado) {
    estabaConectado = conectado;
    Serial.println(conectado ? "Bluetooth conectado." : "Bluetooth desconectado.");
  }

  switch (Serial.read()) {
    case 'i': ejecutar(IZQUIERDA); break;
    case 'd': ejecutar(DERECHA); break;
    case 'a': ejecutar(ARRIBA); break;
    case 'b': ejecutar(ABAJO); break;
    case 'v': verEnVivo = true; break;
    case 'x': verEnVivo = false; break;
  }
  actualizarLed();
  enviarEstado();

  if (!sensorListo) {
    if (ultimoIntento == 0 || millis() - ultimoIntento > 2000) {
      sensorListo = iniciarSensor();
      ultimoIntento = millis();
      ultimaLectura = micros();
    }
    return;
  }

  unsigned long ahora = micros();
  if (ahora - ultimaLectura < PERIODO_US) return;
  float dt = (ahora - ultimaLectura) / 1000000.0f;
  ultimaLectura = ahora;
  if (dt > 0.05f) dt = 0.05f;

  float x, z;
  if (!leerGiro(x, z)) {
    Serial.println("Se perdio el sensor. Revisa los cables.");
    sensorListo = false;
    return;
  }
  float vertical = (x - ceroX) * (INVERTIR_VERTICAL ? -1 : 1);
  float horizontal = (z - ceroZ) * (INVERTIR_HORIZONTAL ? -1 : 1);

  if (fabsf(vertical) > fabsf(picoV)) picoV = vertical;
  if (fabsf(horizontal) > fabsf(picoH)) picoH = horizontal;

  Gesto g = detector.actualizar(vertical, horizontal, dt, millis(),
                                USAR_BOTON, digitalRead(PIN_BOTON) == LOW);
  if (g != NINGUNO) ejecutar(g);
}
