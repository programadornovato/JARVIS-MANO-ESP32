// Detecta gestos con el giroscopio. No depende del ESP32.
#pragma once
#include <math.h>

enum Gesto { NINGUNO, IZQUIERDA, DERECHA, ARRIBA, ABAJO };

// ---- Ajustes de sensibilidad ----
const float VEL_INICIO = 60;    // grados/s: aqui empieza a contar el movimiento
const float VEL_MINIMA = 150;   // grados/s: sube este numero si se activa solo
const float ANGULO_MINIMO = 25; // grados que debe girar la mano
const float DOMINIO = 1.5;      // un eje debe ganarle al otro por este factor
const unsigned long PAUSA_MS = 900;   // sin boton: espera entre gestos
const unsigned long QUIETO_MS = 150;  // sin boton: tiempo quieto para rearmar

class DetectorGestos {
public:
  // vertical y horizontal en grados/s, dt en segundos
  Gesto actualizar(float vertical, float horizontal, float dt,
                   unsigned long ahora, bool usarBoton, bool boton) {
    if (usarBoton && !boton) {   // al soltar el boton queda listo otra vez
      usado = false;
      limpiar();
      return NINGUNO;
    }

    float vel = fmaxf(fabsf(vertical), fabsf(horizontal));

    if (usado) {
      if (usarBoton) return NINGUNO;   // un solo gesto por pulsacion
      if (vel > VEL_INICIO) ultimoMovimiento = ahora;
      if (ahora - ultimoGesto < PAUSA_MS || ahora - ultimoMovimiento < QUIETO_MS)
        return NINGUNO;
      usado = false;
    }

    if (vel < VEL_INICIO) {
      limpiar();
      return NINGUNO;
    }

    anguloV += vertical * dt;
    anguloH += horizontal * dt;
    pico = fmaxf(pico, vel);
    if (pico < VEL_MINIMA) return NINGUNO;

    float v = fabsf(anguloV), h = fabsf(anguloH);
    Gesto g = NINGUNO;
    if (h >= ANGULO_MINIMO && h > v * DOMINIO) g = anguloH > 0 ? IZQUIERDA : DERECHA;
    else if (v >= ANGULO_MINIMO && v > h * DOMINIO) g = anguloV > 0 ? ARRIBA : ABAJO;

    if (g != NINGUNO) {
      usado = true;
      ultimoGesto = ultimoMovimiento = ahora;
      limpiar();
    }
    return g;
  }

  // true = ya hizo un gesto y espera a que sueltes el boton
  bool esperando() { return usado; }

private:
  void limpiar() { anguloV = anguloH = pico = 0; }
  float anguloV = 0, anguloH = 0, pico = 0;
  bool usado = false;
  unsigned long ultimoGesto = 0, ultimoMovimiento = 0;
};
