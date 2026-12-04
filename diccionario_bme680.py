"""Mapa de registros del sensor BME680 para el escenario 1."""

# Se conserva la primera entrada estructurada para la dirección 0x60.
mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}


def mostrar_mapa_bme680():
    """Muestra los registros y sus datos."""
    for direccion, datos in mapa_bme680.items():
        print(f"\nRegistro {direccion}")
        for campo, valor in datos.items():
            print(f"  {campo}: {valor}")


if __name__ == "__main__":
    mostrar_mapa_bme680()
