class EconomiaSolar:

    def calcular_ahorro_mensual(
        self,
        produccion
    ):

        tarifa_kwh = 850

        kwh = produccion / 1000

        return (
            kwh *
            tarifa_kwh *
            30
        )

    # =====================================================
    # RETORNO
    # =====================================================

    def calcular_retorno(

        self,
        costo,
        ahorro_mensual
    ):

        if ahorro_mensual <= 0:

            return 0

        ahorro_anual = (
            ahorro_mensual * 12
        )

        return (
            costo /
            ahorro_anual
        )