class Dispositivo:

    def __init__(

        self,

        nombre,
        consumo,
        horas_uso,
        prioridad,
        zona
    ):

        self.nombre = nombre

        self.consumo = consumo

        self.horas_uso = horas_uso

        self.prioridad = prioridad

        self.zona = zona

    # =====================================================
    # CONSUMO DIARIO
    # =====================================================

    def consumo_diario(self):

        return (
            self.consumo *
            self.horas_uso
        )

    def __str__(self):

        return (

            f"{self.nombre} | "
            f"{self.consumo}W"
        )