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
        #recupero il valore inserito dall'utente
        valore =self._view.importo_medio_minimo.value

        #controllo che il campo non sia vuoto
        if valore == "":
            self._view.show_alert("Inserire un importo medio minimo!")
            return
        #controllo che il valore inserito sia numerico
        try:
            threshold = float(valore.replace(",", "."))
        except ValueError:
            self._view.show_alert("Inserire un valore numerico valido!")
            return
        #controllo che l'importo non sia negativo
        if threshold < 0:
            self._view.show_alert("Inserire un importo positivo!")
            return

        #costruisco il grafo utilizzando la soglia che è stata inserita
        self._model.costruisci_grafo(threshold)
        #recupero il numero di nodi e di archi
        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()

        #pulisco la lista di visualizzazione
        self._view.lista_visualizzazione.controls.clear()
        #visualizzo il numero totale di filiali
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero totale di collegamenti: {num_nodi}", weight=ft.FontWeight.BOLD)
        )
        #visuaizzo il numero totale di collegamenti
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero totale di collegamenti: {num_archi}", weight= ft.FontWeight.BOLD)
        )
        #recupero tutti i collegamenti con i rispettivi pesi
        collegamenti= self._model.get_all_edges()
        #visualizzo ogni collegamento
        for filiale1, filiale2, dati in collegamenti:
            valore_medio =dati["weight"]
            self._view.lista_visualizzazione.controls.append(
                ft.Text(
                    f"{filiale1} - {filiale2}: {valore_medio:.2f} €"
                )
            )
        #aggiorno l'interfaccia grafica
        self._view.update()
