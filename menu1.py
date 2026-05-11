from libreria import crear, leer, actualizar, eliminar
while True:
        print("\n--- Menú CRUD ---")
        print("1. Crear")
        print("2. Leer")
        print("3. Actualizar")
        print("4. Eliminar")
        print("5. Salir")
        
        opcion = input("Elige una opción (1-5): ")
        
        if opcion == "1":
            crear()
        elif opcion == "2":
            leer()
        elif opcion == "3":
            actualizar()
        elif opcion == "4":
            eliminar()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")
