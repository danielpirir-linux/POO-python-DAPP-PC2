import pyfiglet
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX)
result = pyfiglet.figlet_format("Daniel Alfonso Pirir Perez", font="shadow")
print(result)

# Clase base Marino
class Marino():
    def hablar(self):
        print("Hola soy un animal marino!")

#Se crea la clase pulpo (Un animal marino
class Pulpo(Marino):
    def hablar(self):
        print("Hola soy un pulpo!")
#Se crea la clase foca (un animal marino)
class Foca(Marino):
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(mensaje)

#Se mandan a llamara a los animales
marino =  Marino()
marino.hablar()

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar("Hola soy una foca!")