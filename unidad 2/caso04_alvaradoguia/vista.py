import os
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox

CARPETA = os.path.dirname(os.path.abspath(__file__))


class Vista(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(CARPETA, "ventana.ui"), self)

    def pedir_registro(self):
        return self.txt_combustible.text(), self.spn_precio.value(), self.spn_galones.value()

    def pedir_operacion(self):
        return self.spn_codigo.value(), self.spn_cantidad.value()

    def mostrar(self, lista):
        self.tabla.setRowCount(len(lista))
        for fila, t in enumerate(lista):
            valores = [t.codigo, t.combustible, f"{t.precio:.2f}", t.galones]
            for col, valor in enumerate(valores):
                self.tabla.setItem(fila, col, QTableWidgetItem(str(valor)))

    def limpiar_registro(self):
        self.txt_combustible.clear()
        self.spn_precio.setValue(0)
        self.spn_galones.setValue(0)

    def mensaje(self, texto):
        QMessageBox.information(self, "Gasolinera El Arenal", texto)

    def error(self, texto):
        QMessageBox.warning(self, "Error", f"Error: {texto}")

    def confirmar(self, texto):
        r = QMessageBox.question(self, "Confirmar", texto)
        return r == QMessageBox.StandardButton.Yes
