class ExpansionEnergetica:

    def __init__(

        self,
        nombre
    ):

        self.nombre = nombre

        self.paneles = []

        self.baterias = []

        self.inversores = []

        self.zonas = []

    # =====================================================
    # AGREGAR
    # =====================================================

    def agregar_panel(
        self,
        panel
    ):

        self.paneles.append(panel)

    def agregar_bateria(
        self,
        bateria
    ):

        self.baterias.append(bateria)

    def agregar_inversor(
        self,
        inversor
    ):

        self.inversores.append(inversor)

    def agregar_zona(
        self,
        zona
    ):

        self.zonas.append(zona)

    # =====================================================
    # PRODUCCION
    # =====================================================

    def produccion_total(self):

        return sum(

            panel.produccion_diaria()

            for panel
            in self.paneles
        )

    # =====================================================
    # CONSUMO
    # =====================================================

    def consumo_total(self):

        return sum(

            zona.consumo_total()

            for zona
            in self.zonas
        )

    # =====================================================
    # CAPACIDAD
    # =====================================================

    def capacidad_total(self):

        return sum(

            bateria.capacidad

            for bateria
            in self.baterias
        )