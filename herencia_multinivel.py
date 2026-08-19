class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        print(f"{self.nombre} esta comiendo.")


class Perro(Animal):
    def ladrar(self):
        print(f"{self.nombre} esta ladrando.")


class PerroDomestico(Perro):
    def __init__(self, nombre, dueño):
        super().__init__(nombre)
        self.dueño = dueño

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Dueño: {self.dueño}")


perro = PerroDomestico("Max", "Pedro")

perro.mostrar_datos()
perro.comer()
perro.ladrar()