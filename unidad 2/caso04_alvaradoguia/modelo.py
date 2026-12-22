class Tanque:
    def __init__(self, codigo, combustible, precio, galones):
        self.codigo = codigo
        self.combustible = combustible
        self.precio = precio
        self.galones = galones

    def despachar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor a cero.")
        if cantidad > self.galones:
            raise ValueError(f"solo hay {self.galones} galones.")
        self.galones -= cantidad

    def __str__(self):
        return f"{self.codigo:<8} {self.combustible:<14} {self.precio:<10.2f} {self.galones:<10}"


class GestorTanque:
    def __init__(self):
        self.tanques = [Tanque(1, "Extra", 2.72, 500), Tanque(2, "Diesel", 1.80, 300)]

    def registrar(self, combustible, precio, galones):
        if combustible.strip() == "":
            raise ValueError("escriba el campo «Combustible».")
        nuevo = Tanque(len(self.tanques) + 1, combustible.strip(), precio, galones)
        self.tanques.append(nuevo)
        return nuevo

    def buscar(self, codigo):
        for tanque in self.tanques:
            if tanque.codigo == codigo:
                return tanque
        raise ValueError("no existe ese código.")

    def despachar(self, codigo, cantidad):
        tanque = self.buscar(codigo)
        tanque.despachar(cantidad)
        return tanque
