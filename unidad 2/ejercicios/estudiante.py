from clasepersona import persona


class estudiante(persona):
    def __init__(
        self, nombre, apellido, edad, cedula, telefono, correo, dirrecion, carrera, nota
    ):
        super().__init__(nombre, apellido, edad, cedula, telefono, correo, dirrecion)
        self.carrera = carrera
        self.nota = nota

    def promedio(self):
        return sum(self.notas) / len(self.notas)

    def validar_Edad(self):
        return f"{super().validar_Edad()} carrera: {self.carrera}"

    def __str__(self):
        return f"{super().__str__()} carrera: {self.carrera} y el promedio es de: {self.nota}"
