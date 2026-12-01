import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        valore = self._view.importo_medio_minimo.value
        try:
            soglia = float(valore)
            if soglia < 0:
                self._view.show_alert("Inserire un importo maggiore o uguale a zero.")
                return
        except (ValueError, TypeError):
            self._view.show_alert("Inserire un valore numerico valido per la soglia.")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()

        # Stampa nodi e archi
        n_nodi = self._model.get_num_nodes()
        n_archi = self._model.get_num_edges()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {n_nodi}", weight=ft.FontWeight.BOLD)
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {n_archi}", weight=ft.FontWeight.BOLD)
        )

        # Stampa di tutti i collegamenti con peso
        for u, v, attr in self._model.get_all_edges():
            peso = attr["weight"]
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{u} <-> {v} | Importo medio: {peso:.2f} €")
            )


        self._view.update()