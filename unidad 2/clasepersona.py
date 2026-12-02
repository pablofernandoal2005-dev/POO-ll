class persona:
    def __init__(self, nombre, apellido, edad, cedula, telefono, correo, dirrecion):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.cedula = cedula
        self.telefono = telefono
        self.correo = correo
        self.direccion = dirrecion

    def validar_Edad(self):
        if self.edad >= 18:
            return "mayor de edad"
        return "es menor de edad"

    def __str__(self):
        return (
            f"nombre: {self.nombre} apellido: {self.apellido} edad: {self.edad} "
            f"cedula: {self.cedula} telefono: {self.telefono} correo: {self.correo} "
            f"direccion: {self.direccion}"
        )
