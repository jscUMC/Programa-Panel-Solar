class Inversor:

    def __init__(

        self,

        nombre,
        potencia_maxima,
        voltaje_entrada,
        precio
    ):

        self.nombre = nombre

        self.potencia_maxima = (
            potencia_maxima
        )

        self.voltaje_entrada = (
            voltaje_entrada
        )

        self.precio = precio

    def __str__(self):

        return (

            f"{self.nombre} | "
            f"{self.potencia_maxima}W"
        )