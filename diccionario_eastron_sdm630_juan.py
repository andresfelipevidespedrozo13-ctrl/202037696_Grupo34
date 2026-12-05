"""Consulta segura de registros hexadecimales del analizador Eastron SDM630."""

INTENTOS_MAXIMOS = 3

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}


def consultar_registros_sdm():
    """Permite consultar direcciones hexadecimales con límite de intentos."""
    intentos = 0
    print("--- Interfaz de Consulta Eastron SDM630 ---")

    while intentos < INTENTOS_MAXIMOS:
        direccion = input(
            "\nIngrese la dirección hexadecimal (ej. 0x00) o 'salir': "
        ).strip()

        if direccion.lower() == "salir":
            print("Finalizando el programa.")
            break

        registro = POWER_SDM.get(direccion)
        if registro:
            print(f"Registro encontrado [{direccion}]:")
            print(f"  - Fase (phase): {registro.get('phase')}")
            print(f"  - Formato (data_format): {registro.get('data_format')}")
            umbral = registro.get("alarm_threshold")
            print(f"  - Alarma (alarm_threshold): {umbral}")
        else:
            print(f"Error: la dirección '{direccion}' no existe.")

        intentos += 1

    if intentos == INTENTOS_MAXIMOS:
        print("\nLímite de consultas alcanzado para prevenir desbordamiento.")


if __name__ == "__main__":
    consultar_registros_sdm()
