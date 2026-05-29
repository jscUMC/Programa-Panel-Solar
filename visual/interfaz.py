# visual/interfaz.py

from PyQt5.QtWidgets import (

    QWidget,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QLineEdit,
    QComboBox,
    QFrame,
    QGridLayout,
    QProgressBar
)

from PyQt5.QtGui import QFont

from sistema.PanelSolar import PanelSolar
from sistema.Bateria import Bateria
from sistema.Inversor import Inversor
from sistema.Dispositivo import Dispositivo
from sistema.SistemaSolar import SistemaSolar

from sistema.GrafoEnergia import GrafoEnergia
from sistema.Alertas import SistemaAlertas
from sistema.Compatibilidad import (
    CompatibilidadEnergetica
)
from sistema.economia import EconomiaSolar
from sistema.evolucion import (
    EvolucionEnergetica
)
from sistema.Optimizador import (
    OptimizadorPresupuesto
)

from sistema.ZonaHogar import ZonaHogar

from sistema.Expansion import (
    ExpansionEnergetica
)


class VentanaPrincipal(QWidget):

    def __init__(self):

        super().__init__()

        # =====================================================
        # SISTEMA
        # =====================================================

        self.sistema = SistemaSolar()

        self.grafo = GrafoEnergia()

        self.compatibilidad = (
            CompatibilidadEnergetica()
        )

        self.economia = EconomiaSolar()

        self.evolucion = (
            EvolucionEnergetica()
        )

        self.alertas = SistemaAlertas()

        self.optimizador = (
            OptimizadorPresupuesto()
        )

        self.numero_expansion = 1

        # =====================================================
        # COMPONENTES
        # =====================================================

        self.paneles = [

            PanelSolar(
                "Panel Mini 100W",
                100,
                120,
                12,
                0.80
            ),

            PanelSolar(
                "Panel Hogar 300W",
                300,
                350,
                24,
                0.90
            ),

            PanelSolar(
                "Panel Pro 500W",
                500,
                600,
                24,
                0.95
            ),

            PanelSolar(
                "Panel Industrial 5000W",
                5000,
                1200,
                48,
                0.98
            )
        ]

        self.baterias = [

            Bateria(
                "Bateria 500Wh",
                500,
                12,
                200
            ),

            Bateria(
                "Bateria 1200Wh",
                1200,
                24,
                450
            ),

            Bateria(
                "Bateria 5000Wh",
                5000,
                48,
                900
            )
        ]

        self.inversores = [

            Inversor(
                "Inversor 1000W",
                1000,
                12,
                250
            ),

            Inversor(
                "Inversor 3000W",
                3000,
                24,
                600
            ),

            Inversor(
                "Inversor Industrial",
                5000,
                48,
                1500
            )
        ]

        self.dispositivos = [

            ("TV", 150),
            ("Router", 50),
            ("Nevera", 300),
            ("Luces", 100),
            ("PC", 250),
            ("Lavadora", 500),
            ("Ducha", 400),
            ("Cocina Electrica", 700),
            ("Aire Acondicionado", 1200),
            ("Microondas", 800)
        ]

        self.inicializar_ui()

    # =========================================================
    # UI
    # =========================================================

    def inicializar_ui(self):

        self.setWindowTitle(
            "Sistema Inteligente Solar"
        )

        self.setGeometry(
            100,
            50,
            1600,
            950
        )

        self.setStyleSheet("""

            QWidget {

                background-color: #1e1e1e;
                color: white;
                font-size: 14px;
            }

            QPushButton {

                background-color: #2ecc71;
                border-radius: 10px;
                padding: 10px;
                font-weight: bold;
            }

            QPushButton:hover {

                background-color: #27ae60;
            }

            QListWidget {

                background-color: #2d2d2d;
                border-radius: 10px;
            }

            QTextEdit {

                background-color: #2d2d2d;
                border-radius: 10px;
            }

            QLineEdit {

                background-color: #2d2d2d;
                border-radius: 10px;
                padding: 8px;
            }

            QComboBox {

                background-color: #2d2d2d;
                border-radius: 10px;
                padding: 8px;
            }

            QFrame {

                background-color: #2a2a2a;
                border-radius: 15px;
                padding: 10px;
            }

            QProgressBar {

                height: 25px;
                border-radius: 10px;
                text-align: center;
            }

            QProgressBar::chunk {

                background-color: #2ecc71;
                border-radius: 10px;
            }

        """)

        layout = QVBoxLayout()

        # =====================================================
        # TITULO
        # =====================================================

        titulo = QLabel(
            "Sistema Inteligente de Expansion Solar"
        )

        titulo.setFont(
            QFont(
                "Arial",
                24
            )
        )

        layout.addWidget(titulo)

        # =====================================================
        # DASHBOARD
        # =====================================================

        dashboard = QGridLayout()

        self.card_paneles = self.crear_card(
            "Paneles",
            "0"
        )

        self.card_consumo = self.crear_card(
            "Consumo",
            "0Wh"
        )

        self.card_produccion = self.crear_card(
            "Produccion",
            "0Wh"
        )

        self.card_etapa = self.crear_card(
            "Etapa",
            "Inicial"
        )

        dashboard.addWidget(
            self.card_paneles,
            0,
            0
        )

        dashboard.addWidget(
            self.card_consumo,
            0,
            1
        )

        dashboard.addWidget(
            self.card_produccion,
            0,
            2
        )

        dashboard.addWidget(
            self.card_etapa,
            0,
            3
        )

        layout.addLayout(dashboard)

        # =====================================================
        # ENTRADAS
        # =====================================================

        entradas = QHBoxLayout()

        self.input_presupuesto = QLineEdit()

        self.input_presupuesto.setPlaceholderText(
            "Presupuesto"
        )

        entradas.addWidget(
            self.input_presupuesto
        )

        self.combo_zona = QComboBox()

        self.combo_zona.addItems([

            "Sala",
            "Cocina",
            "Habitacion",
            "Baño",
            "Patio"
        ])

        entradas.addWidget(
            self.combo_zona
        )

        boton_buscar = QPushButton(
            "Buscar"
        )

        boton_buscar.clicked.connect(
            self.buscar_componentes
        )

        entradas.addWidget(
            boton_buscar
        )

        layout.addLayout(entradas)

        # =====================================================
        # COMPONENTES
        # =====================================================

        componentes = QHBoxLayout()

        self.lista_paneles = QListWidget()

        self.lista_baterias = QListWidget()

        self.lista_inversores = QListWidget()

        componentes.addWidget(

            self.crear_seccion(
                "Paneles",
                self.lista_paneles
            )
        )

        componentes.addWidget(

            self.crear_seccion(
                "Baterias",
                self.lista_baterias
            )
        )

        componentes.addWidget(

            self.crear_seccion(
                "Inversores",
                self.lista_inversores
            )
        )

        layout.addLayout(componentes)

        # =====================================================
        # DISPOSITIVOS
        # =====================================================

        self.lista_dispositivos = QListWidget()

        self.lista_dispositivos.setSelectionMode(
            QListWidget.MultiSelection
        )

        for nombre, consumo in self.dispositivos:

            self.lista_dispositivos.addItem(

                f"{nombre} - {consumo}W"
            )

        layout.addWidget(

            self.crear_seccion(
                "Dispositivos",
                self.lista_dispositivos
            )
        )

        # =====================================================
        # BARRAS
        # =====================================================

        layout.addWidget(
            QLabel("Produccion")
        )

        self.barra_produccion = (
            QProgressBar()
        )

        layout.addWidget(
            self.barra_produccion
        )

        layout.addWidget(
            QLabel("Consumo")
        )

        self.barra_consumo = (
            QProgressBar()
        )

        layout.addWidget(
            self.barra_consumo
        )

        # =====================================================
        # BOTONES
        # =====================================================

        botones = QHBoxLayout()

        boton_agregar = QPushButton(
            "Agregar Expansion"
        )

        boton_agregar.clicked.connect(
            self.crear_expansion
        )

        botones.addWidget(
            boton_agregar
        )

        boton_grafo = QPushButton(
            "Mostrar Grafo"
        )

        boton_grafo.clicked.connect(
            self.mostrar_grafo
        )

        botones.addWidget(
            boton_grafo
        )

        layout.addLayout(botones)

        # =====================================================
        # REPORTE
        # =====================================================

        self.area_reporte = QTextEdit()

        layout.addWidget(
            self.area_reporte
        )

        self.setLayout(layout)

    # =========================================================
    # CARDS
    # =========================================================

    def crear_card(
        self,
        titulo,
        valor
    ):

        frame = QFrame()

        layout = QVBoxLayout()

        titulo_label = QLabel(titulo)

        titulo_label.setFont(
            QFont(
                "Arial",
                12
            )
        )

        valor_label = QLabel(valor)

        valor_label.setFont(
            QFont(
                "Arial",
                18
            )
        )

        frame.valor_label = valor_label

        layout.addWidget(
            titulo_label
        )

        layout.addWidget(
            valor_label
        )

        frame.setLayout(layout)

        return frame

    # =========================================================
    # SECCIONES
    # =========================================================

    def crear_seccion(
        self,
        titulo,
        widget
    ):

        frame = QFrame()

        layout = QVBoxLayout()

        texto = QLabel(titulo)

        texto.setFont(
            QFont(
                "Arial",
                14
            )
        )

        layout.addWidget(texto)

        layout.addWidget(widget)

        frame.setLayout(layout)

        return frame

    # =========================================================
    # BUSCAR
    # =========================================================

    def buscar_componentes(self):

        self.lista_paneles.clear()

        self.lista_baterias.clear()

        self.lista_inversores.clear()

        try:

            presupuesto = float(

                self.input_presupuesto.text()
            )

        except:

            QMessageBox.warning(

                self,
                "Error",
                "Ingrese un presupuesto valido"
            )

            return

        for panel in self.paneles:

            if panel.precio <= presupuesto:

                self.lista_paneles.addItem(

                    f"{panel.nombre} | "
                    f"{panel.produccion_diaria():.0f}Wh | "
                    f"${panel.precio}"
                )

        for bateria in self.baterias:

            if bateria.precio <= presupuesto:

                self.lista_baterias.addItem(

                    f"{bateria.nombre} | "
                    f"{bateria.capacidad}Wh"
                )

        for inversor in self.inversores:

            if inversor.precio <= presupuesto:

                self.lista_inversores.addItem(

                    f"{inversor.nombre} | "
                    f"{inversor.potencia_maxima}W"
                )

    # =========================================================
    # CREAR EXPANSION
    # =========================================================

    def crear_expansion(self):

        expansion = ExpansionEnergetica(

            f"Expansion "
            f"{self.numero_expansion}"
        )

        # =====================================================
        # PANEL
        # =====================================================

        panel_index = (
            self.lista_paneles.currentRow()
        )

        if panel_index >= 0:

            expansion.agregar_panel(

                self.paneles[
                    panel_index
                ]
            )

        # =====================================================
        # BATERIA
        # =====================================================

        bateria_index = (
            self.lista_baterias.currentRow()
        )

        if bateria_index >= 0:

            expansion.agregar_bateria(

                self.baterias[
                    bateria_index
                ]
            )

        # =====================================================
        # INVERSOR
        # =====================================================

        inversor_index = (
            self.lista_inversores.currentRow()
        )

        if inversor_index >= 0:

            expansion.agregar_inversor(

                self.inversores[
                    inversor_index
                ]
            )

        # =====================================================
        # ZONA
        # =====================================================

        zona = ZonaHogar(

            self.combo_zona.currentText()
        )

        # =====================================================
        # DISPOSITIVOS
        # =====================================================

        seleccionados = (

            self.lista_dispositivos
            .selectedItems()
        )

        for item in seleccionados:

            texto = item.text()

            nombre = (
                texto.split(" - ")[0]
            )

            consumo = int(

                texto
                .split(" - ")[1]
                .replace("W", "")
            )

            dispositivo = Dispositivo(

                nombre,
                consumo,
                5,
                1,
                zona.nombre
            )

            zona.agregar_dispositivo(
                dispositivo
            )

        expansion.agregar_zona(
            zona
        )

        # =====================================================
        # VALIDAR
        # =====================================================

        errores = (
            self.compatibilidad
            .validar(
                expansion
            )
        )

        if errores:

            QMessageBox.warning(

                self,
                "Compatibilidad",

                "\n".join(errores)
            )

        self.sistema.agregar_expansion(
            expansion
        )

        self.numero_expansion += 1

        self.actualizar_dashboard()

    # =========================================================
    # DASHBOARD
    # =========================================================

    def actualizar_dashboard(self):

        produccion = (
            self.sistema
            .produccion_total()
        )

        consumo = (
            self.sistema
            .consumo_total()
        )

        etapa = (
            self.evolucion
            .calcular_etapa(
                self.sistema
            )
        )

        # =====================================================
        # CARDS
        # =====================================================

        total_paneles = sum(

            len(expansion.paneles)

            for expansion
            in self.sistema.expansiones
        )

        self.card_paneles.valor_label.setText(
            str(total_paneles)
        )

        self.card_consumo.valor_label.setText(
            f"{consumo:.0f}Wh"
        )

        self.card_produccion.valor_label.setText(
            f"{produccion:.0f}Wh"
        )

        self.card_etapa.valor_label.setText(
            etapa
        )

        # =====================================================
        # BARRAS
        # =====================================================

        eficiencia = 0

        if consumo > 0:

            eficiencia = int(

                (produccion / consumo)
                * 100
            )

        eficiencia = min(
            eficiencia,
            100
        )

        self.barra_produccion.setValue(
            eficiencia
        )

        self.barra_consumo.setValue(

            min(
                int(consumo / 100),
                100
            )
        )

        # =====================================================
        # AHORRO
        # =====================================================

        ahorro = (
            self.economia
            .calcular_ahorro_mensual(
                produccion
            )
        )

        # =====================================================
        # ALERTAS
        # =====================================================

        alertas = (
            self.alertas
            .generar_alertas(
                self.sistema
            )
        )

        # =====================================================
        # REPORTE
        # =====================================================

        texto = ""

        texto += (
            "===== SISTEMA SOLAR =====\n\n"
        )

        texto += (
            f"Produccion Total: "
            f"{produccion:.0f}Wh\n"
        )

        texto += (
            f"Consumo Total: "
            f"{consumo:.0f}Wh\n"
        )

        texto += (
            f"Ahorro Mensual: "
            f"${ahorro:.2f}\n"
        )

        texto += (
            f"Etapa Actual: "
            f"{etapa}\n"
        )

        texto += (
            "\n===== ALERTAS =====\n"
        )

        if alertas:

            for alerta in alertas:

                texto += (
                    f"{alerta}\n"
                )

        else:

            texto += (
                "Sin alertas\n"
            )

        texto += (
            "\n===== EXPANSIONES =====\n"
        )

        texto += (
            self.sistema
            .generar_resumen()
        )

        self.area_reporte.setText(
            texto
        )

    # =========================================================
    # GRAFO
    # =========================================================

    def mostrar_grafo(self):

        self.grafo.construir_grafo(
            self.sistema
        )

        self.grafo.mostrar_grafo()