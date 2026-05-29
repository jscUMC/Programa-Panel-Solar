class OptimizadorPresupuesto:

    # =====================================================
    # OPTIMIZAR
    # =====================================================

    def optimizar(
        self,
        presupuesto,
        paneles
    ):

        mejor = None

        mejor_ratio = 0

        for panel in paneles:

            ratio = (
                panel.potencia /
                panel.precio
            )

            if (

                panel.precio <= presupuesto
                and
                ratio > mejor_ratio
            ):

                mejor = panel

                mejor_ratio = ratio

        return mejor