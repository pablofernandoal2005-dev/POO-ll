import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.uic import loadUi

# Carpeta donde está este archivo .py (y el .ui, y el logo)
CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # Ruta completa al .ui: funciona desde cualquier carpeta
        loadUi(str(CARPETA / "Ventana_Principal.ui"), self)
        # Señal → función: al hacer clic en GUARDAR se ejecuta mostrarMensaje
        self.pushButton.clicked.connect(self.guardar)
        self.pushButton_2.clicked.connect(self.limpiar)

    def mostrarMensaje(self):
        qmsg = QMessageBox()
        qmsg.setWindowTitle("Mensaje")
        qmsg.setText("¡Hola! Este es un mensaje de prueba.")
        qmsg.exec()

    def guardar(self):
        nombre = self.lineEdit_4.text().strip()
        apellido = self.lineEdit_3.text().strip()
        celular = self.lineEdit_2.text().strip()
        cedula = self.lineEdit.text().strip()
        direccion = self.textEdit.toPlainText().strip()
        estadocivil = self.comboBox.currentText().strip()

        genero = ""
        if self.radioButton_2.isChecked():
            genero = "Masculino"
        if self.radioButton.isChecked():
            genero = "Femenino"

        if cedula == "":
            QMessageBox.warning(self, "Advertencia", "Ingrese la cédula")
            return
        if nombre == "":
            QMessageBox.warning(self, "Advertencia", "Ingrese el nombre")
            return
        if genero == "":
            QMessageBox.warning(self, "Advertencia", "Seleccione el género")
            return
        if not self.checkBox.isChecked():
            QMessageBox.warning(self, "Advertencia", "Debe aceptar los términos")
            return

        fila = self.tableWidget.rowCount()
        self.tableWidget.insertRow(fila)
        self.tableWidget.setItem(fila, 0, QTableWidgetItem(nombre))
        self.tableWidget.setItem(fila, 1, QTableWidgetItem(apellido))
        self.tableWidget.setItem(fila, 2, QTableWidgetItem(celular))
        self.tableWidget.setItem(fila, 3, QTableWidgetItem(cedula))
        self.tableWidget.setItem(fila, 4, QTableWidgetItem(direccion))
        self.tableWidget.setItem(fila, 5, QTableWidgetItem(estadocivil))
        self.tableWidget.setItem(fila, 6, QTableWidgetItem(genero))
        self.tableWidget.setItem(fila, 7, QTableWidgetItem("Sí"))

        QMessageBox.information(self, "Correcto", "Persona registrada")
        self.limpiar()

    def limpiar(self):
        self.lineEdit_4.clear()
        self.lineEdit_3.clear()
        self.lineEdit_2.clear()
        self.lineEdit.clear()
        self.textEdit.clear()
        self.comboBox.setCurrentIndex(0)
        self.checkBox.setChecked(False)
        self.radioButton_2.setAutoExclusive(False)
        self.radioButton.setAutoExclusive(False)
        self.radioButton_2.setChecked(False)
        self.radioButton.setChecked(False)
        self.radioButton_2.setAutoExclusive(True)
        self.radioButton.setAutoExclusive(True)


app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())
