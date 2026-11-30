nombre = []
apellido = []
telefono = []
edad = []
correo = []
contrasena = []
opcion = 0
#i = 0 #Esta es la variable de control para el ciclo for (case 2)

while True:
    print("Bienvenido al sistema de registro de clientes")
    print("---------MENU PRINCIPAL---------")
    print("1. Registrar cliente")
    print("2. Ver información del cliente")
    print("3. Borrar información del cliente")
    print("4. Modificar información del cliente")
    print("5. Salir")
    print("---------------------------------")
    opcion = int(input("Selecciona una opción: "))

    match opcion:#Aquí inicia el match, que es una validación de caso

        case 1:
            nombre.append(input("Ingresa tu nombre: "))
            apellido.append(input("Ingresa tu apellido: "))
            telefono.append(int(input("Ingresa tu número de teléfono: ")))
            edad.append(int(input("Ingresa tu edad: ")))
            correo.append(input("Ingresa tu correo electrónico: "))
            contrasena.append(input("Ingresa tu contraseña: "))
            print("Cliente registrado exitosamente, con el ID: " + str(len(nombre) - 1))
#comentario
        case 2:
            print("Lista de clientes registrados:")
            for i in range(len(nombre)):
                print("Id:-", i, " Con el nombre: ", nombre[i], " con el apellido: ", apellido[i], " con el teléfono: ", telefono[i], " con el correo: ", correo[i], " con la contraseña: ", contrasena[i],  " con la edad: ", edad[i])
                #i += 1

        case 3:
            x = int(input("Ingresa el índice del cliente a borrar (empezando desde 0): "))
     
        case 4:
            print("Lista de clientes registrados:")
        case 5:
            print("Saliendo del sistema...")
            break
        case _:
            print("Opción no válida. Por favor, selecciona una opción correcta.")
