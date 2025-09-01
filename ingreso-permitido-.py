# Paso 1:  Solicitar al usuario que ingrese la edad del cliente.
edad =  int(input("Por favor, ingrese la edad del cliente: "))

#Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca.
permitdo= True if edad>= 18 else False




# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca.
if permitdo:
    print ("Puede ingresar a la discoteca")
else:
    print("Lo siento no se puede entrar a la discoteca siendo menor de edad")
    
