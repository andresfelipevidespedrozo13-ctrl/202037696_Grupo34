"""Simulación de lógica de control para dosificación de presión en gas natural."""

PRESION_INICIAL_BAR = 1.0
UMBRAL_RUPTURA_BAR = 6.0
UMBRAL_BAJA_PRESION_BAR = 2.0
UMBRAL_NOMINAL_MAX_BAR = 4.5
INCREMENTO_BAJA_PRESION = 0.5
INCREMENTO_NOMINAL = 0.1
PURGA_EMERGENCIA = 0.8
MAX_LECTURAS = 10


def simular_control_presion(presion_inicial: float = PRESION_INICIAL_BAR) -> None:
    """Ejecuta el lazo de control de presión con límite de seguridad."""
    presion = presion_inicial
    for _ in range(MAX_LECTURAS):
        if presion >= UMBRAL_RUPTURA_BAR:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break

        if presion < UMBRAL_BAJA_PRESION_BAR:
            print("Acción: Inyectando presión a la red")
            presion += INCREMENTO_BAJA_PRESION
        elif presion <= UMBRAL_NOMINAL_MAX_BAR:
            print("Acción: Flujo nominal estabilizado")
            presion += INCREMENTO_NOMINAL
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= PURGA_EMERGENCIA


if __name__ == "__main__":
    simular_control_presion()