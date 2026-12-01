import time
# Variables iniciales
sistema_activo = True
temperatura = 110

while sistema_activo:
    # 1. Parada crítica
    if temperatura >= 130:
        print(" ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False

    # 2. Calentamiento
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    # 3. Esterilización estable
    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 2

    # 4. Enfriamiento controlado
    elif temperatura > 121:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    # Pausa de 2 segundo para que la salida sea legible
    time.sleep(2)
