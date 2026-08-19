class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_nombre(self):
        print(f"Nombre: {self.nombre}")


class Estudiante:
    def __init__(self, carrera):
        self.carrera = carrera

    def mostrar_carrera(self):
        print(f"Carrera: {self.carrera}")


class EstudianteUniversitario(Persona, Estudiante):
    def __init__(self, nombre, carrera, semestre):
        Persona.__init__(self, nombre)
        Estudiante.__init__(self, carrera)
        self.semestre = semestre

    def mostrar_semestre(self):
        print(f"Semestre: {self.semestre}")


estudiante = EstudianteUniversitario(
    "Juan",
    "Desarrollo de Software",
    3
)

estudiante.mostrar_nombre()
estudiante.mostrar_carrera()
estudiante.mostrar_semestre()