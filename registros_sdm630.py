"""Mapa de registros del analizador Eastron SDM630."""

MAX_BUSQUEDAS = 3

REGISTROS_SDM630 = {
    "0x00": {
        "variable": "voltaje_l1",
        "phase": "L1",
        "data_format": "IEEE 754 Float32",
        "unit": "V",
        "register_number": 30001,
        "register_count": 2,
        "function_code": 4,
        "alarm_threshold": 250.0,
    },
    "0x06": {
        "variable": "corriente_l1",
        "phase": "L1",
        "data_format": "IEEE 754 Float32",
        "unit": "A",
        "register_number": 30007,
        "register_count": 2,
        "function_code": 4,
        "alarm_threshold": 100.0,
    },
    "0x46": {
        "variable": "frecuencia_red",
        "phase": "Sistema",
        "data_format": "IEEE 754 Float32",
        "unit": "Hz",
        "register_number": 30071,
        "register_count": 2,
        "function_code": 4,
        "alarm_threshold": 60.5,
        "alarm_lower_threshold": 59.5,
    },
}


def buscar_registro(consulta):
    """Busca un registro por dirección o nombre de variable."""
    clave = consulta.strip().lower()
    registro = REGISTROS_SDM630.get(clave)

    if registro is not None:
        return clave, registro

    for direccion, datos in REGISTROS_SDM630.items():
        variable = datos.get("variable", "").lower()
        if variable == clave:
            return direccion, datos

    return None, None


def mostrar_registro(direccion, registro):
    """Muestra los datos del registro encontrado."""
    print("\nRegistro encontrado")
    print("Dirección:", direccion)
    print("Variable:", registro.get("variable", "No definida"))
    print("Fase:", registro.get("phase", "No definida"))
    print("Formato:", registro.get("data_format", "No definido"))
    print("Unidad:", registro.get("unit", "No definida"))
    print("Registro Modbus:", registro.get("register_number", "No definido"))
    print(
        "Cantidad de registros:",
        registro.get("register_count", "No definida"),
    )
    print(
        "Código de función:",
        registro.get("function_code", "No definido"),
    )
    print("Umbral superior:", registro.get("alarm_threshold", "No definido"))

    umbral_inferior = registro.get("alarm_lower_threshold")
    if umbral_inferior is not None:
        print("Umbral inferior:", umbral_inferior)


def ejecutar_consulta_registros():
    """Permite hasta tres consultas de registros."""
    print("Consulta de registros del Eastron SDM630")
    print("Direcciones: 0x00, 0x06, 0x46")
    print("También puedes escribir el nombre de una variable.")

    for intento in range(1, MAX_BUSQUEDAS + 1):
        consulta = input(f"\nConsulta {intento}/{MAX_BUSQUEDAS}: ")
        direccion, registro = buscar_registro(consulta)

        if registro is None:
            print("No se encontró ese registro.")
        else:
            mostrar_registro(direccion, registro)


if __name__ == "__main__":
    ejecutar_consulta_registros()
