# 202037696_Grupo34

Tarea 5 del curso Lenguajes Interpretados (202037696), Grupo 34.

El repositorio reúne en un solo sistema los módulos que cada integrante desarrolló en las tareas 2, 3 y 4.

## Módulos

- control_voltaje_baterias.py: protección del banco de baterías (sensor INA219).
- control_autoclave.py: control de temperatura de un autoclave.
- control_presion_gas_juan.py: dosificación de presión en una red de gas natural.
- registros_mppt_phocos.py: mapa de registros del controlador Phocos MPPT y consulta con get().
- registros_sdm630.py: mapa de registros del analizador Eastron SDM630 con búsqueda por dirección o variable.
- diccionario_eastron_sdm630_juan.py: consulta de direcciones del Eastron SDM630 con límite de intentos.
- diccionario_bme680.py: mapa de registros del sensor BME680.
- historial_presion_hidraulica.py: registro de lecturas de presión con alerta sobre 5,0 bar.
- main.py: menú que llama a todos los módulos.

## Ejecución

    python main.py

Todo el código sigue PEP 8: 4 espacios, nombres en snake_case y líneas de máximo 79 caracteres.
