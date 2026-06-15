cont=0
while cont==0:
    name=input("Ingrese su nombre de usuario: ").strip().lower()
    if name=="fin":
        print("Acceso concedido:")
        cont=1
    else:
        print("Usuario incorrecto")


