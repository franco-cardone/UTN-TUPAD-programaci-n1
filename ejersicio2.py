target_username = "alumno"
target_password = "python123"
auth_successful = False

for attempt_counter in range(1, 4):
    print(f"--- Intento {attempt_counter} de 3 ---")
    
    input_username = input("Nombre de Usuario: ")
    input_password = input("Contraseña: ")

    if input_username == target_username and input_password == target_password:
        print("Acceso concedido.")
        auth_successful = True
        break
    else:
        print("Error: credenciales inválidas.")

if auth_successful == False:
    print("Cuenta bloqueada")

if auth_successful == True:
    user_selection = ""
    while user_selection != "4":
        print("\n1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mostrar mensaje motivacional")
        print("4) Salir")
        
        user_selection = input("Opción: ")
        
        if user_selection.isdigit() == False:
            print("Error: ingrese un número válido.")
        else:

            if user_selection == "1":
                print("Estado de inscripción: Inscripto")
            
            elif user_selection == "2":
                new_key_candidate = input("Ingrese nueva clave: ")
                
                if len(new_key_candidate) < 6:
                    print("Error: la clave debe tener mínimo 6 caracteres.")
                else:
                    confirmation_key = input("Confirme nueva clave: ")
                    
                    if new_key_candidate == confirmation_key:
                        target_password = new_key_candidate
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
            
            elif user_selection == "3":
                print("Mensaje: 'Lo que hoy te cuesta programar, mañana será tu herramienta de libertad'.")
            
            elif user_selection == "4":
                print("Saliendo del sistema...")
            
            elif int(user_selection) < 1 or int(user_selection) > 4:
                print("Error: opción fuera de rango.")