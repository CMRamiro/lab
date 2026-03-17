nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
ciudad = input("Ingrese su ciudad: ")


anio_actual = 2026
anio_nacimiento = anio_actual - edad

print("\nHola", nombre)
print("Vives en", ciudad)
print("Naciste en el año", anio_nacimiento)


if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")


if edad % 5 == 0:
    print("Tu edad es múltiplo de 5")
else:
    print("Tu edad NO es múltiplo de 5")