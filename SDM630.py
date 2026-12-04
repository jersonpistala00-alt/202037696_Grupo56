# ESCENARIO 4: Analizador de Redes Eléctricas Trifásicas (Sensor de Potencia Eastron SDM630)

power_sdm = {
    "0x00": {
        "parameter": "Voltaje (V)",
        "valor" : 110.0,
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0
    },
    "0x06": {
        "parameter": "Corriente (A)",
        "valor" : 32.0,
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0
    },
    "0x46": {
        "parameter": "Frecuencia (Hz)",
        "valor" : 60.0,
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 55.0
    }
}

MAX_CONSULTAS = 3
consultas = 0

print("=== Consulta de parámetros del SDM630 ===")
print(f"Puede realizar {MAX_CONSULTAS} consultas válidas:\n")

while consultas < MAX_CONSULTAS:

    registro = input(
        "0x00 = Voltaje L1+N  \n" 
        "0x06 = Corriente L1  \n"
        "0x46 = Frecuencia  \n"
        "Ingrese el registro hexadecimal que quiere consultar: "
        
    ).strip().lower()

    # Validar que el registro exista
    if registro not in power_sdm:
        print("Error: registro incorrecto. Intente nuevamente.\n")
        continue

    # Obtener los datos del registro seleccionado utilizando de forma segura .get()
    parametro = power_sdm.get(registro)

    consultas += 1

    print("\n--- Datos del registro ---")
    print(f"Registro: {registro}")
    print(f"Parámetro: {parametro['parameter']}")
    print(f"Valor: {parametro['valor']}")
    print(f"Fase: {parametro['phase']}")
    print(f"Formato de datos: {parametro['data_format']}")
    print(f"Umbral de alarma: {parametro['alarm_threshold']}")
    print(f"Consultas realizadas: {consultas}/{MAX_CONSULTAS}")
    print("-------------------------\n")

print("Se alcanzó el límite de 3 consultas.")
print("El programa ha finalizado.")

