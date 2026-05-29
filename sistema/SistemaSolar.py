from sistema.Expansion import (
    ExpansionEnergetica
)


class SistemaSolar:

    def __init__(self):

        self.expansiones = []

    # =====================================================
    # EXPANSION
    # =====================================================

    def agregar_expansion(
        self,
        expansion
    ):

        self.expansiones.append(
            expansion
        )

    # =====================================================
    # PRODUCCION
    # =====================================================

    def produccion_total(self):

        return sum(

            expansion.produccion_total()

            for expansion
            in self.expansiones
        )

    # =====================================================
    # CONSUMO
    # =====================================================

    def consumo_total(self):

        return sum(

            expansion.consumo_total()

            for expansion
            in self.expansiones
        )

    # =====================================================
    # CAPACIDAD
    # =====================================================

    def capacidad_total(self):

        return sum(

            expansion.capacidad_total()

            for expansion
            in self.expansiones
        )

    # =====================================================
    # COSTO
    # =====================================================

    def costo_total(self):

        total = 0

        for expansion in self.expansiones:

            total += sum(

                panel.precio

                for panel
                in expansion.paneles
            )

            total += sum(

                bateria.precio

                for bateria
                in expansion.baterias
            )

            total += sum(

                inversor.precio

                for inversor
                in expansion.inversores
            )

        return total

    # =====================================================
    # REPORTE
    # =====================================================

    def generar_resumen(self):

        texto = ""

        texto += (
            "===== EXPANSIONES =====\n"
        )

        for i, expansion in enumerate(

            self.expansiones,
            start=1
        ):

            texto += (
                f"\n=== Expansion {i} ===\n"
            )

            texto += (
                f"Produccion: "
                f"{expansion.produccion_total()}Wh\n"
            )

            texto += (
                f"Consumo: "
                f"{expansion.consumo_total()}Wh\n"
            )

            for zona in expansion.zonas:

                texto += zona.resumen()

        return texto