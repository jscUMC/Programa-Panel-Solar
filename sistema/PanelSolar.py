class PanelSolar:

    def __init__(

        self,

        nombre,
        potencia,
        precio,
        voltaje,
        eficiencia
    ):

        self.nombre = nombre

        self.potencia = potencia

        self.precio = precio

        self.voltaje = voltaje

        self.eficiencia = eficiencia

    # =====================================================
    # PRODUCCION DIARIA
    # =====================================================

    def produccion_diaria(self):

        HORAS_SOL = 5

        return (

            self.potencia *
            HORAS_SOL *
            self.eficiencia
        )

    def __str__(self):

        return (

            f"{self.nombre} | "
            f"{self.potencia}W"
        )