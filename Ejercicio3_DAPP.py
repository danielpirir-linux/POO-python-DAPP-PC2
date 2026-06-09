import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

class Calculadora():
    def __init__(self, num1, num2):
        self._num1 = num1 #Alamcena el primer numero
        self._num2 = num2 #Almacena el segundo numero

#Se declara el método suma
    def suma(self):
        resultado = self._num1 + self._num2 #Suma los dos números
        print(f"El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")
#Se declara el método resta
    def resta(self):
        resultado = self._num1 - self._num2  # resta los dos números
        print(f"El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")
#Se declara el método división
    def division(self):
        resultado = self._num1 // self._num2  # División entera
        print(f"El resultado de la división es: {self._num1} //0 {self._num2} = {resultado}")
#Se declara el método multiplicacion
    def multiplicacion(self):
        resultado = self._num1 * self._num2  # Multiplicacion de los dos números
        print(f"El resultado de la multiplicacion es: {self._num1} * {self._num2} = {resultado}")



# Crear objetos y realizar operacions
#Llamar suma
operacion = Calculadora(10, 5)
operacion.suma()
#llamar resta
operacion = Calculadora(20, 5)
operacion.resta()
#Llamar division
operacion = Calculadora(15, 3)
operacion. division()
#Llamar multiplicacion
operacion = Calculadora(8, 4)
operacion.multiplicacion()