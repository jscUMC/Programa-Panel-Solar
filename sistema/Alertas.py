class SistemaAlertas:

    def generar_alertas(
        self,
        sistema
    ):

        alertas = []

        produccion = (
            sistema.produccion_total()
        )

        consumo = (
            sistema.consumo_total()
        )

        capacidad = (
            sistema.capacidad_total()
        )

        # =================================================
        # ENERGIA
        # =================================================

        if produccion < consumo:

            alertas.append(
                "⚠ Energia insuficiente"
            )

        # =================================================
        # BATERIA
        # =================================================

        if capacidad < consumo:

            alertas.append(
                "⚠ Bateria insuficiente"
            )

        # =================================================
        # EXPANSIONES SIN INVERSOR
        # =================================================

        for expansion in sistema.expansiones:

            if len(expansion.inversores) == 0:

                alertas.append(

                    f"⚠ {expansion.nombre} "
                    f"sin inversor"
                )

        return alertas