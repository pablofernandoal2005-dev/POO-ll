import sys
from PyQt6.QtWidgets import QApplication
from modelo import GestorTanque
from vista import Vista
from controlador import Controlador

if __name__ == "__main__":
    app = QApplication(sys.argv)
    modelo = GestorTanque()
    vista = Vista()
    controlador = Controlador(modelo, vista)
    vista.show()
    sys.exit(app.exec())
