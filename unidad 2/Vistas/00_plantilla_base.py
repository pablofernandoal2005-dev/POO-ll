# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QCheckBox,
    QRadioButton,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(850, 750)
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)
lbl_titulo = QLabel("SISTEMA DE REGISTRO DE PERSONAS")
columna.addWidget(lbl_titulo)
lgenero = QHBoxLayout()
formulario = QFormLayout()
lHorizontal = QHBoxLayout()

txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_celular = QLineEdit()
txt_cedula = QLineEdit()
txt_direccion = QTextEdit()
tabla = QTableWidget(0, 8)
tabla.setHorizontalHeaderLabels(
    [
        "Nombre",
        "Apellido",
        "Celular",
        "Cedula",
        "Direccion",
        "Estado Civil",
        "Genero",
        "Terminos",
    ]
)
txt_direccion.setPlaceholderText("ingrese su direccion")
txt_direccion.setFixedHeight(50)

rb_masculino = QRadioButton("Masculino")
rb_Femenino = QRadioButton("Femenino")
chebx_terminos = QCheckBox("acepta los terminos y condicones")

cbx_estadocivil = QComboBox()
cbx_estadocivil.addItems(
    ["Seleccione el estado", "Soltero", "Casado", "Divorciado", "Viudo"]
)


def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_celular.clear()
    txt_cedula.clear()
    txt_direccion.clear()
    cbx_estadocivil.setCurrentIndex(0)

    rb_masculino.setAutoExclusive(False)
    rb_Femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_Femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_Femenino.setAutoExclusive(True)

    chebx_terminos.setChecked(False)
    QMessageBox.warning(ventana, "Limpiar", "Datos limpiados correctamente")


def guardar():
    nombre = txt_nombre.text().strip()
    apellido = txt_apellido.text().strip()
    celular = txt_celular.text().strip()
    cedula = txt_cedula.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    estadocivil = cbx_estadocivil.currentText()

    if nombre == "" or cedula == "":
        QMessageBox.warning(ventana, "Advertencia", "Complete al menos Nombre y Cédula")
        return

    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_Femenino.isChecked():
        genero = "Femenino"

    terminos = "Sí" if chebx_terminos.isChecked() else "No"

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(celular))
    tabla.setItem(fila, 3, QTableWidgetItem(cedula))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(estadocivil))
    tabla.setItem(fila, 6, QTableWidgetItem(genero))
    tabla.setItem(fila, 7, QTableWidgetItem(terminos))

    print(genero)
    print(chebx_terminos.isChecked())
    QMessageBox.information(ventana, "Guardado", "Datos guardados correctamente")


btn_guardar = QPushButton("guardar")
btn_guardar.clicked.connect(guardar)

btn_limpiar = QPushButton("Limpiar")
btn_limpiar.clicked.connect(limpiar)

formulario.addRow(QLabel("Nombre :"), txt_nombre)
formulario.addRow(QLabel("Apellido :"), txt_apellido)
formulario.addRow(QLabel("Celular :"), txt_celular)
formulario.addRow(QLabel("Cedula :"), txt_cedula)
formulario.addRow(QLabel("Direccion :"), txt_direccion)
formulario.addRow(QLabel("Estado Civil :"), cbx_estadocivil)
columna.addLayout(formulario)
columna.addLayout(lHorizontal)
columna.addLayout(lgenero)
lgenero.addWidget(rb_masculino)
lgenero.addWidget(rb_Femenino)
columna.addWidget(chebx_terminos)
lHorizontal.addWidget(btn_guardar)
lHorizontal.addWidget(btn_limpiar)
tabla.setFixedHeight(200)
columna.addWidget(tabla)
# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
