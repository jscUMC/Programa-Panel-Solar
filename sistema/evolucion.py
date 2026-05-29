class EvolucionEnergetica:

    def calcular_etapa(
        self,
        sistema
    ):

        total_paneles = sum(

            len(expansion.paneles)

            for expansion
            in sistema.expansiones
        )

        if total_paneles == 0:

            return "Inicial"

        elif total_paneles <= 2:

            return "Basico"

        elif total_paneles <= 5:

            return "Intermedio"

        else:

            return "Avanzado"