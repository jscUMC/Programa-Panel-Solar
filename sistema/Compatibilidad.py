class CompatibilidadEnergetica:

    def validar(
        self,
        expansion
    ):

        errores = []

        # =================================================
        # PANELES VS BATERIAS
        # =================================================

        for panel in expansion.paneles:

            for bateria in expansion.baterias:

                if (
                    panel.voltaje !=
                    bateria.voltaje
                ):

                    errores.append(

                        f"{panel.nombre} "
                        f"NO compatible con "
                        f"{bateria.nombre}"
                    )

        # =================================================
        # BATERIAS VS INVERSORES
        # =================================================

        for bateria in expansion.baterias:

            for inversor in expansion.inversores:

                if (
                    bateria.voltaje !=
                    inversor.voltaje_entrada
                ):

                    errores.append(

                        f"{bateria.nombre} "
                        f"NO compatible con "
                        f"{inversor.nombre}"
                    )

        # =================================================
        # PRODUCCION
        # =================================================

        if (
            expansion.produccion_total()
            <
            expansion.consumo_total()
        ):

            errores.append(
                "Energia insuficiente"
            )

        return errores