# sistema/grafo_energia.py

import networkx as nx
import matplotlib.pyplot as plt


class GrafoEnergia:

    def __init__(self):

        self.grafo = nx.DiGraph()

    # =====================================================
    # CONSTRUIR GRAFO
    # =====================================================

    def construir_grafo(
        self,
        sistema
    ):

        self.grafo.clear()

        # =================================================
        # CONTADORES
        # =================================================

        contador_paneles = 1

        contador_baterias = 1

        contador_inversores = 1

        contador_zonas = 1

        contador_dispositivos = 1

        # =================================================
        # RECORRER EXPANSIONES
        # =================================================

        for expansion in sistema.expansiones:

            expansion_nodo = (
                expansion.nombre
            )

            self.grafo.add_node(

                expansion_nodo,
                tipo="expansion"
            )

            # =============================================
            # PANELES
            # =============================================

            paneles_nombres = []

            for panel in expansion.paneles:

                nombre_panel = (

                    f"{panel.nombre} "
                    f"#{contador_paneles}"
                )

                contador_paneles += 1

                paneles_nombres.append(
                    nombre_panel
                )

                self.grafo.add_node(

                    nombre_panel,
                    tipo="panel"
                )

                self.grafo.add_edge(

                    expansion_nodo,
                    nombre_panel
                )

            # =============================================
            # BATERIAS
            # =============================================

            baterias_nombres = []

            for bateria in expansion.baterias:

                nombre_bateria = (

                    f"{bateria.nombre} "
                    f"#{contador_baterias}"
                )

                contador_baterias += 1

                baterias_nombres.append(
                    nombre_bateria
                )

                self.grafo.add_node(

                    nombre_bateria,
                    tipo="bateria"
                )

                # =========================================
                # CONECTAR PANEL -> BATERIA
                # =========================================

                for panel_nombre in paneles_nombres:

                    self.grafo.add_edge(

                        panel_nombre,
                        nombre_bateria
                    )

            # =============================================
            # INVERSORES
            # =============================================

            inversores_nombres = []

            for inversor in expansion.inversores:

                nombre_inversor = (

                    f"{inversor.nombre} "
                    f"#{contador_inversores}"
                )

                contador_inversores += 1

                inversores_nombres.append(
                    nombre_inversor
                )

                self.grafo.add_node(

                    nombre_inversor,
                    tipo="inversor"
                )

                # =========================================
                # CONECTAR BATERIA -> INVERSOR
                # =========================================

                for bateria_nombre in (

                    baterias_nombres
                ):

                    self.grafo.add_edge(

                        bateria_nombre,
                        nombre_inversor
                    )

            # =============================================
            # ZONAS
            # =============================================

            for zona in expansion.zonas:

                nombre_zona = (

                    f"{zona.nombre} "
                    f"#{contador_zonas}"
                )

                contador_zonas += 1

                self.grafo.add_node(

                    nombre_zona,
                    tipo="zona"
                )

                # =========================================
                # CONECTAR INVERSOR -> ZONA
                # =========================================

                for inversor_nombre in (

                    inversores_nombres
                ):

                    self.grafo.add_edge(

                        inversor_nombre,
                        nombre_zona
                    )

                # =========================================
                # DISPOSITIVOS
                # =========================================

                for dispositivo in (

                    zona.dispositivos
                ):

                    nombre_dispositivo = (

                        f"{dispositivo.nombre} "
                        f"#{contador_dispositivos}"
                    )

                    contador_dispositivos += 1

                    self.grafo.add_node(

                        nombre_dispositivo,
                        tipo="dispositivo"
                    )

                    # =====================================
                    # CONECTAR ZONA -> DISPOSITIVO
                    # =====================================

                    self.grafo.add_edge(

                        nombre_zona,
                        nombre_dispositivo
                    )

    # =====================================================
    # MOSTRAR GRAFO
    # =====================================================

    def mostrar_grafo(self):

        plt.figure(figsize=(24, 14))

        pos = nx.spring_layout(

            self.grafo,
            k=2,
            iterations=100
        )

        colores = []

        for nodo in self.grafo.nodes(data=True):

            tipo = nodo[1]["tipo"]

            if tipo == "expansion":

                colores.append("white")

            elif tipo == "panel":

                colores.append("orange")

            elif tipo == "bateria":

                colores.append("green")

            elif tipo == "inversor":

                colores.append("skyblue")

            elif tipo == "zona":

                colores.append("violet")

            else:

                colores.append("red")

        nx.draw(

            self.grafo,
            pos,

            with_labels=True,

            node_size=3500,

            node_color=colores,

            font_size=8,

            font_weight="bold",

            arrows=True
        )

        plt.title(
            "Sistema Inteligente de Energia Solar"
        )

        plt.show()