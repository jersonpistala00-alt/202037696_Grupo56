# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol
caudal = 10.0
contador_turbulencia = 0

for ciclo in range(50):
    if caudal > 25:
        contador_turbulencia += 1
        if contador_turbulencia >= 3:
            print(f"Ciclo {ciclo}: Lote descartado por turbulencia sostenida")
            break
    else:
        contador_turbulencia = 0

    if caudal < 12:
        print(f"Ciclo {ciclo}: Abriendo electroválvula de entrada | {caudal:.2f} L/min")
        caudal += 1.5
    elif 12 <= caudal <= 18:
        print(f"Ciclo {ciclo}: Caudal en zona óptima | {caudal:.2f} L/min")
        caudal += 0.1
    else:
        print(f"Ciclo {ciclo}: Cerrando compuerta por exceso de flujo | {caudal:.2f} L/min")
        caudal -= 2.0