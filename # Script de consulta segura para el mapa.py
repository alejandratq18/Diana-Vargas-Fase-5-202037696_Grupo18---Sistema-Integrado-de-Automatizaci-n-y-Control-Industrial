# Script de consulta segura para el mapa de registros del BME680

# Diccionario corregido
mapa_bme680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90}

}

def consultar_registro():
    """
    Solicita al usuario una dirección hexadecimal y devuelve sus especificaciones.
    Usa .get() para acceso seguro y controla errores.
    """
    direccion = input("Ingrese la dirección hexadecimal del registro (ejemplo: 0x60): ")
    registro = mapa_bme680.get(direccion)

    if registro:
        print(f"\n📍 Registro {direccion} encontrado:")
        for clave, valor in registro.items():
            print(f" - {clave}: {valor}")
    else:
        print(f"\n❌ Error: La dirección {direccion} no existe en el mapa.")

def ciclo_consultas(max_intentos=3):
    """
    Controla el número de consultas para evitar desbordamientos de memoria.
    """
    intentos = 0
    while intentos < max_intentos:
        consultar_registro()
        intentos += 1
        continuar = input("\n¿Desea realizar otra consulta? (s/n): ")
        if continuar.lower() != "s":
            break
    print("\n🔒 Fin del ciclo de consultas controladas.")

# Ejecución principal
if __name__ == "__main__":
    print("=== Sistema de Consulta Segura del Sensor BME680 ===")
    ciclo_consultas()
