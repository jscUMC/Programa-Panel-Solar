class ZonaHogar:

    def __init__(
        self,
        nombre
    ):

        self.nombre = nombre

        self.dispositivos = []

    # =====================================================
    # DISPOSITIVOS
    # =====================================================

    def agregar_dispositivo(
        self,
        dispositivo
    ):

        self.dispositivos.append(
            dispositivo
        )

    # =====================================================
    # CONSUMO
    # =====================================================

    def consumo_total(self):

        return sum(

            dispositivo.consumo_diario()

            for dispositivo
            in self.dispositivos
        )

    # =====================================================
    # REPORTE
    # =====================================================

    def resumen(self):

        texto = ""

        texto += (
            f"\n===== {self.nombre} =====\n"
        )

        for dispositivo in self.dispositivos:

            texto += (

                f"- {dispositivo.nombre} | "
                f"{dispositivo.consumo}W | "
                f"{dispositivo.horas_uso}h\n"
            )

        texto += (
            f"Consumo total: "
            f"{self.consumo_total()}Wh\n"
        )

        return texto