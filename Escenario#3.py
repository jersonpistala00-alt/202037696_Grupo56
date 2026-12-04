modbus_tuf = {
    "0x01": {"nombre": "Caudal Instantaneo", "unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"nombre": "Velocidad del Fluido", "unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"nombre": "Totalizador Positivo", "unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"}
}

MAX_INTENTOS = 5

def consultar_registro(direccion):
    return modbus_tuf.get(direccion.strip())

def main():
    intentos = 0
    while intentos < MAX_INTENTOS:
        entrada = input("Ingrese la direccion hexadecimal del registro (ej. 0x01) o 'salir': ")
        if entrada.lower() == "salir":
            print("Fin de la consulta.")
            break

        resultado = consultar_registro(entrada)
        if resultado:
            print(f"\nRegistro {entrada} encontrado:")
            for clave, valor in resultado.items():
                print(f"  {clave}: {valor}")
        else:
            print(f"\nERROR: El registro '{entrada}' no existe en el mapa de memoria.")

        intentos += 1
        print(f"Intento {intentos}/{MAX_INTENTOS}\n")
    else:
        print("Se alcanzo el numero maximo de intentos. Cerrando por seguridad.")

if __name__ == "__main__":
    main()