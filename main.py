import sys

from PyQt5.QtWidgets import QApplication

from visual.interfaz import (
    VentanaPrincipal
)

app = QApplication(sys.argv)

ventana = VentanaPrincipal()

ventana.show()

sys.exit(app.exec_())