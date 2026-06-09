import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

#Se crea la clase Estudiante
class Estudiante():
    #Atributos del estudiante
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
#Declarar método imprimir
    def imprimir(self):
        print(f"Nombre: {self.nombre} \n Nota {self.nota}")
#Declarar método resultados
    def resultados(self):
            if self.nota >= 60:
                print("Has APROBADO!")
            else:
                print("Has REBROBADO!")

#Crear primer objeto Estudiante
estudiante1 = Estudiante("Daniel", 60)
estudiante1. imprimir()
estudiante1.resultados()