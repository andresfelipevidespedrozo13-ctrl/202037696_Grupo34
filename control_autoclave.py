"""Simulación de control de temperatura para un autoclave."""

TEMPERATURA_CRITICA_C = 130.0
LIMITE_INFERIOR_ESTERILIZACION_C = 115.0
LIMITE_SUPERIOR_ESTERILIZACION_C = 121.0
INCREMENTO_CALENTAMIENTO_C = 2.0
INCREMENTO_ESTERILIZACION_C = 1.0
DECREMENTO_ENFRIAMIENTO_C = 3.0
MAX_CICLOS_SIMULACION = 20


def simular_autoclave(
    temperatura_inicial_c=110.0,
    ciclos_maximos=MAX_CICLOS_SIMULACION,
):
    """Simula el control térmico según el diagrama de Tarea 2."""
    temperatura_c = temperatura_inicial_c
    sistema_activo = True
    ciclo = 0

    while sistema_activo and ciclo < ciclos_maximos:
        ciclo += 1
        print(f"\nCiclo {ciclo}: {temperatura_c:.1f} °C")

        if temperatura_c > TEMPERATURA_CRITICA_C:
            print("ALERTA CRÍTICA: Parada de emergencia.")
            sistema_activo = False
        elif temperatura_c < LIMITE_INFERIOR_ESTERILIZACION_C:
            print("Estado: Calentando autoclave.")
            temperatura_c += INCREMENTO_CALENTAMIENTO_C
        elif temperatura_c <= LIMITE_SUPERIOR_ESTERILIZACION_C:
            print("Estado: Fase estable de esterilización.")
            temperatura_c += INCREMENTO_ESTERILIZACION_C
        else:
            print("Estado: Enfriamiento activo.")
            temperatura_c -= DECREMENTO_ENFRIAMIENTO_C

    if sistema_activo:
        print("Fin de la simulación por límite de ciclos.")

    return temperatura_c


if __name__ == "__main__":
    simular_autoclave()
    