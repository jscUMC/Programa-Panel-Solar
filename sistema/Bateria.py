class Bateria:

    def __init__(

        self,

        nombre,
        capacidad,
        voltaje,
        precio
    ):

        self.nombre = nombre

        self.capacidad = capacidad

        self.voltaje = voltaje

        self.precio = precio

    def __str__(self):

        return (

            f"{self.nombre} | "
            f"{self.capacidad}Wh"
        )