import time

name_valid = False
while name_valid == False:
    user_name = input("Nombre del Gladiador: ")
    if user_name.isalpha() and len(user_name) > 0:
        player_name = user_name
        name_valid = True
    else:
        print("Error: Solo se permiten letras")

player_hp = 100
enemy_hp = 100
potion_count = 3
is_gladiator_turn = True

print("=== INICIO DEL COMBATE ===")

while player_hp > 0 and enemy_hp > 0:
    print(f"\n{player_name} (HP: {player_hp}) vs Enemigo (HP: {enemy_hp}) | Pociones: {potion_count}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    valid_option = False
    while valid_option == False:
        user_choice = input("Opción: ")
        
        if user_choice.isdigit() == False:
            print("Error: ingrese un número válido.")
        elif user_choice == "1" or user_choice == "2" or user_choice == "3":
            action = user_choice
            valid_option = True
        else:
            print("Error: opción fuera de rango.")

    match action:
        case "1":
            attack_value = 15.0
            if enemy_hp < 20:
                attack_value = 15 * 1.5
            
            enemy_hp -= int(attack_value)
            print(f"¡Atacaste al enemigo por {int(attack_value)} puntos de daño!")

        case "2":
            print(">> ¡Inicias una ráfaga de golpes!")
            for hit in range(3):
                enemy_hp -= 5
                print(" > Golpe conectado por 5 de daño")
                time.sleep(0.3)

        case "3":
            if potion_count > 0:
                player_hp += 30
                if player_hp > 100:
                    player_hp = 100
                potion_count -= 1
            else:
                print("¡No quedan pociones!")
    
    if enemy_hp > 0:
        player_hp -= 12
        print("¡El enemigo te atacó por 12 puntos de daño!")
        
    time.sleep(0.5)

print("\n--- FIN DEL COMBATE ---")
if player_hp > 0:
    print(f"¡VICTORIA! {player_name} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")