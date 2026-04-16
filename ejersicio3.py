monday_agenda = "Turno 1: (libre) | Turno 2: (libre) | Turno 3: (libre) | Turno 4: (libre)"
tuesday_agenda = "Turno 1: (libre) | Turno 2: (libre) | Turno 3: (libre)"

operator_name = input("Nombre del operador: ")
while operator_name.isalpha() == False or len(operator_name) == 0:
    operator_name = input("Error. Ingrese un nombre válido: ")

system_is_on = True
while system_is_on == True:
    print(f"\n--- GESTIÓN DE TURNOS - Operador: {operator_name} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver turnos por día")
    print("4. Reporte de ocupación")
    print("5. Salir")
    
    user_action = input("Seleccione una opción: ")
    
    match user_action:
        case "1":
            chosen_day = input("Día del turno (1=Lunes / 2=Martes): ")
            while chosen_day != "1" and chosen_day != "2":
                chosen_day = input("Día inválido. Elija 1 o 2: ")

            name_entry = input("Nombre del paciente: ")
            while name_entry.isalpha() == False:
                name_entry = input("Solo letras por favor: ")

            already_taken = False
            is_there_space = False
            
            match chosen_day:
                case "1":
                    if name_entry.lower() in monday_agenda.lower():
                        already_taken = True
                    if "(libre)" in monday_agenda:
                        is_there_space = True
                case "2":
                    if name_entry.lower() in tuesday_agenda.lower():
                        already_taken = True
                    if "(libre)" in tuesday_agenda:
                        is_there_space = True

            if already_taken == True:
                print(f"El paciente {name_entry} ya tiene un turno reservado.")
            elif is_there_space == False:
                print("No quedan turnos disponibles para ese día.")
            else:
                if chosen_day == "1":
                    monday_agenda = monday_agenda.replace("(libre)", name_entry, 1)
                else:
                    tuesday_agenda = tuesday_agenda.replace("(libre)", name_entry, 1)
                print(f"Turno confirmado para {name_entry}.")

        case "2":
            chosen_day = input("Día para cancelar (1/2): ")
            while chosen_day != "1" and chosen_day != "2":
                chosen_day = input("Error. Ingrese 1 o 2: ")
                
            name_to_remove = input("Nombre del paciente a dar de baja: ")
            
            if chosen_day == "1":
                if name_to_remove in monday_agenda and name_to_remove != "(libre)":
                    monday_agenda = monday_agenda.replace(name_to_remove, "(libre)", 1)
                    print(f"El turno de {name_to_remove} ha sido cancelado.")
                else:
                    print("No se encontró el paciente en el día seleccionado.")
            elif chosen_day == "2":
                if name_to_remove in tuesday_agenda and name_to_remove != "(libre)":
                    tuesday_agenda = tuesday_agenda.replace(name_to_remove, "(libre)", 1)
                    print(f"El turno de {name_to_remove} ha sido cancelado.")
                else:
                    print("No se encontró el paciente en el día seleccionado.")

        case "3":
            chosen_day = input("Ver día (1/2): ")
            print("\nLISTADO DE TURNOS:")
            match chosen_day:
                case "1": print(f"LUNES: {monday_agenda}")
                case "2": print(f"MARTES: {tuesday_agenda}")
                case _: print("Día no válido.")

        case "4":
            empty_slots_m = monday_agenda.count("(libre)")
            taken_slots_m = 4 - empty_slots_m
            empty_slots_t = tuesday_agenda.count("(libre)")
            taken_slots_t = 3 - empty_slots_t
            
            print("\n--- RESUMEN SEMANAL ---")
            print(f"Lunes: {taken_slots_m} ocupados y {empty_slots_m} libres.")
            print(f"Martes: {taken_slots_t} ocupados y {empty_slots_t} libres.")
            
            if taken_slots_m == 0 and taken_slots_t == 0:
                print("No hay ningún turno cargado actualmente.")
            elif taken_slots_m > taken_slots_t:
                print("El lunes es el día con mayor cantidad de turnos.")
            elif taken_slots_t > taken_slots_m:
                print("El martes es el día con mayor cantidad de turnos.")
            else:
                print("Ambos días tienen la misma cantidad de turnos ocupados.")

        case "5":
            print("Cerrando agenda.")
            system_is_on = False

        case _:
            print("Opción inválida.")