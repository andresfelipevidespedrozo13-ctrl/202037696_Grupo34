"""Menú principal del sistema integrado del Grupo 34."""

import registros_mppt_phocos
import registros_sdm630
from control_autoclave import simular_autoclave
from control_presion_gas_juan import simular_control_presion
from control_voltaje_baterias import ejecutar_control_voltaje
from diccionario_bme680 import mostrar_mapa_bme680
from diccionario_eastron_sdm630_juan import consultar_registros_sdm
from historial_presion_hidraulica import ejecutar_registro_presion

OPCIONES_MENU = {
    "1": ("Control de voltaje del banco de baterías",
          ejecutar_control_voltaje),
    "2": ("Control de temperatura del autoclave",
          simular_autoclave),
    "3": ("Control de presión de gas natural",
          simular_control_presion),
    "4": ("Registros del controlador solar Phocos MPPT",
          registros_mppt_phocos.ejecutar_consulta_registros),
    "5": ("Registros del analizador Eastron SDM630",
          registros_sdm630.ejecutar_consulta_registros),
    "6": ("Consulta rápida del Eastron SDM630",
          consultar_registros_sdm),
    "7": ("Mapa de registros del sensor BME680",
          mostrar_mapa_bme680),
    "8": ("Registro de presión hidráulica",
          ejecutar_registro_presion),
}


def mostrar_menu():
    """Imprime las opciones disponibles para el operario."""
    print("\nSISTEMA DE MONITOREO - GRUPO 34")
    for clave, (descripcion, _) in OPCIONES_MENU.items():
        print(f"{clave}. {descripcion}")
    print("0. Salir")


def main():
    """Repite el menú hasta que el operario elija salir."""
    opcion = ""
    while opcion != "0":
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        seleccion = OPCIONES_MENU.get(opcion)

        if seleccion is not None:
            seleccion[1]()
        elif opcion != "0":
            print("Opción no válida.")


if __name__ == "__main__":
    main()
