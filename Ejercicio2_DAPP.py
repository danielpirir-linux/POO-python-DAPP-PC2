import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

#Definimos de la clase Persona
class Persona:
    def __init__(self, n, e):
        self.nombre = n #Asigna el nombre recibido
        self.edad = e #Asigna la edad recibida

    def cumpleanios(self):
        self.edad += 1 #Incrementa la edad en 1

#Se pide el nombre y la edad de la persona
p = Persona (input("Ingrese nombre: "), int(input("Ingrese edad: ")))

# Llama dos veces al método cumpleanios para sumar 2 anios
p.cumpleanios()
p.cumpleanios()

# Muestra el resultado con un mensaje bien formado
print(f"{p.nombre} cumple {p.edad} anios")