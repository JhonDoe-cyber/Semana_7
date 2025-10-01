g = input("Generar una contraseña: ")

print("-------------------------------------------------------------")
print("     BIENVENIDO AL SISTEMA DE VALIDACIÓN DE CONTRASEÑA       ")
print("")
print("     1. Ud. Tiene 3 intentos                                 ")
print("-------------------------------------------------------------")
    
intentos = 3

while(intentos > 0):
    c = input ("\nIngrese su contraseña: ")

    if g == c:
        print("\nAcceso concedido. Bienvenido al sistema!")
        break
    else:
        intentos-=1
        print(f"Contraseña incorecta! te quedan {intentos} intntos")