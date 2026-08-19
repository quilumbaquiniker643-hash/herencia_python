class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")


class Empleado(Persona):
    def __init__(self, nombre, edad, sueldo):
        super().__init__(nombre, edad)
        self.sueldo = sueldo

    def mostrar_sueldo(self):
        print(f"Sueldo: ${self.sueldo}")


empleado = Empleado("Carlos", 25, 650)

empleado.mostrar_datos()
empleado.mostrar_sueldo()