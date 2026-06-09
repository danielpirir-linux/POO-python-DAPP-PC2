import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

class Fabrica():
    #Se declara la clase Fabrica y sus atributos
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio

#Se crea la clase moto (producida desde la fabrica)
class Moto(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\n El precio es: {}". format(
            self._llantas, self._color, self._precio))
#Se crea la clae carro (producida desde la fabrica)
class Carro(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\n El precio es: {}".format(
            self._llantas, self._color, self._precio))

#Crear objeto tipo Moto
print("OBJETO = moto")
moto = Moto(2, "Gris",  "Q.200")
moto.cantidad()

#Crear objeto tipo Carro
print("Objeto = carro")
carro = Carro(4, "Negro", "Q.600")
carro.cantidad()