class Controlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self.vista.btn_registrar.clicked.connect(self.registrar)
        self.vista.btn_despachar.clicked.connect(self.despachar)
        self.vista.mostrar(self.modelo.tanques)

    def registrar(self):
        try:
            combustible, precio, galones = self.vista.pedir_registro()
            nuevo = self.modelo.registrar(combustible, precio, galones)
            self.vista.mostrar(self.modelo.tanques)
            self.vista.limpiar_registro()
            self.vista.mensaje(f"Registrado con el código {nuevo.codigo}.")
        except ValueError as e:
            self.vista.error(str(e))

    def despachar(self):
        try:
            codigo, cantidad = self.vista.pedir_operacion()
            tanque = self.modelo.buscar(codigo)
            if not self.vista.confirmar(f"«{tanque.combustible}» · cantidad: {cantidad}\n¿Confirma la operación «Despachar»?"):
                return
            tanque = self.modelo.despachar(codigo, cantidad)
            self.vista.mostrar(self.modelo.tanques)
            self.vista.mensaje(f"Listo. Quedan {tanque.galones} galones.")
        except ValueError as e:
            self.vista.error(str(e))
