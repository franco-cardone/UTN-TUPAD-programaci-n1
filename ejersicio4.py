import time
import random
import string

print("\n--- INICIO DE PROTOCOLO DE CONEXIÓN ---")
time.sleep(1)
print("Verificando señal con el satélite local...")
time.sleep(1.2)
print("Enlace establecido con el equipo en zona de incursión.")

authentication_approved = False
while authentication_approved == False:
    user_entry = input("\n[BASE]: Ingrese su clave de identidad de operador: ")
    if user_entry.isalpha() and len(user_entry) > 0:
        operator_id = user_entry
        authentication_approved = True
    else:
        print("ERROR: Clave no reconocida. Utilice letras únicamente.")

print(f"\n[ENLACE]: Bienvenido al centro de control, operador {operator_id}.")
time.sleep(1)
print("AGENTE: 'Copiado. Estoy en posición frente a la bóveda. Aguardo órdenes'.")
time.sleep(1)

agent_energy = 100
ops_clock = 12
locks_opened = 0
alarm_status = False
intercepted_data = ""
force_streak = 0
panel_unlocked = True

while agent_energy > 0 and ops_clock > 0 and locks_opened < 3:
    
    if alarm_status == True and ops_clock <= 3:
        break 

    print("\n" + "."*60)
    print(f"| COORDINADOR: {operator_id.upper()} | NIVEL DE ACCESO: {locks_opened}/3 |")
    print(f"| ESTADO DE ENERGÍA: {agent_energy}% | RELOJ TÁCTICO: {ops_clock} MIN |")
    print(f"| CADENA DEL PANEL: [{intercepted_data}]")
    
    if alarm_status == True:
        print("| SITUACIÓN ACTUAL: ¡ALARMA DETECTADA! REFUERZOS EN CAMINO |")
    else:
        print("| SITUACIÓN ACTUAL: AVANCE EN SILENCIO |")
    print("."*60)

    print("\nÓRDENES DISPONIBLES:")
    print("1. Intentar apertura mecánica (-20 energía, -2 tiempo)")
    print("2. Infiltrar virus en el teclado (-10 energía, -3 tiempo)")
    print("3. Solicitar pausa para estabilizar equipo (+15 energía, -1 tiempo)")
    
    selected_option = input("\n[ENVÍO]> Selección de comando: ")
    while selected_option.isdigit() == False or (int(selected_option) < 1 or int(selected_option) > 3):
        print("SISTEMA: Entrada no válida. Reintente.")
        selected_option = input("[ENVÍO]> Código: ")
    
    match selected_option:
        case "1":
            force_streak += 1
            agent_energy -= 20
            ops_clock -= 2
            print("\n>>> TRANSMISIÓN: 'Orden recibida, intentando apertura por torque'...")
            time.sleep(1.5)
            
            if force_streak == 3:
                print(">>> AGENTE: '¡Cuidado! Se bloqueó la traba mecánica. Sonó la alarma'.")
                alarm_status = True
            else:
                if agent_energy < 40:
                    print(">>> AGENTE: 'Peligro. No tengo buen pulso. Seleccione calibración (1-3)'.")
                    pressure_raw = input("[CONTROL]> Calibrar frecuencia: ")
                    while pressure_raw.isdigit() == False or (int(pressure_raw) < 1 or int(pressure_raw) > 3):
                        pressure_raw = input("[CONTROL]> Use números del 1 al 3: ")
                    
                    if int(pressure_raw) == 3:
                        print(">>> AGENTE: 'Fayo. Se disparó un sensor acústico. ¡Hay ruido!'")
                        alarm_status = True
                
                if alarm_status == False:
                    locks_opened += 1
                    print(f">>> AGENTE: 'Logrado. Se abrió la cerradura número {locks_opened}'.")

        case "2":
            if panel_unlocked == True:
                force_streak = 0
                agent_energy -= 10
                ops_clock -= 3
                print("\n>>> TRANSMISIÓN: 'Ejecutando hackéo al panel'...")
                time.sleep(0.5)
                for byte_index in range(1, 5):
                    random_character = random.choice(string.ascii_uppercase)
                    intercepted_data += random_character
                    print(f"Segmento {byte_index}/4 capturado: '{random_character}'")
                    time.sleep(0.7)
                
                if len(intercepted_data) >= 8:
                    locks_opened += 1
                    panel_unlocked = False 
                    print(">>> AGENTE: 'Acceso digital concedido. Cerradura liberada'.")
            else:
                print("\n>>> AGENTE: 'Inviable. El acceso al panel está deshabilitado permanentemente'.")

        case "3":
            force_streak = 0
            energy_gain = 15
            if alarm_status == True:
                energy_gain -= 10
            
            agent_energy += energy_gain
            if agent_energy > 100: 
                agent_energy = 100
            
            ops_clock -= 1
            print("\n>>> TRANSMISIÓN: 'Haga un respiro para optimizar rendimiento'...")
            time.sleep(2)
            print(f">>> AGENTE: 'Estado estabilizado. Operatividad del equipo recuperada al {agent_energy}%'.")

print("\n" + "="*60)
time.sleep(2)

if locks_opened == 3:
    print(f"OPERACIÓN COMPLETADA CON ÉXITO.")
    print(f"Buen trabajo en la dirección estratégica, operador {operator_id}.")
elif agent_energy <= 0 or ops_clock <= 0:
    print("REPORTE: SEÑAL DE RADIO PERDIDA.")
    print("Situación: El agente ha quedado fuera de combate por falta de insumos.")
elif alarm_status == True and ops_clock <= 3:
    print("REPORTE: ENLACE TERMINADO BRUSCAMENTE.")
    print("Situación: Seguridad detectó al equipo táctico. Agente capturado.")

print("="*60 + "\n")