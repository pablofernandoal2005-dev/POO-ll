from clasepersona import persona 
class docente(persona):
    def __init__(self, nombre, apellido, edad, cedula, telefono, correo, dirrecion,asignatura, horas):
        super().__init__(nombre, apellido, edad, cedula, telefono, correo, dirrecion)
        self.asignatura = asignatura
        self.horas = horas 
        self.salario=0
        self.valor=20
    def calcular_salario (self):
        self.salario=self.horas * self.valor
    def __str__(self):
        return f"{super().__str__()} asignatura: {self.asignatura} salario: {self.salario}"

    
        