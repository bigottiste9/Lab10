from database.dao import DAO
import networkx as nx
from model.collegamento import Collegamento

class Model:
    def __init__(self):
        self._dao = DAO()
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        #recupero tutte le filiali
        self._nodes = self._dao.get_all_filiali()

        #inserisco tutte le filiali come nodi
        self.G.add_nodes_from(self._nodes)

        #creo un dizionario per trovre rapidamente le filiali tramite ID
        filiali_dict= {}
        for filiale in self._nodes:
            filiali_dict[filiale.id] = filiale

        #recupero tutti i collegamenti dal database
        risultati = self._dao.get_all_collegamenti()
        self._edges = []
        for row in risultati:
            valore = float(row["valore"])
            if valore >= threshold:
                filiale1 = filiali_dict[row["id1"]]
                filiale2 = filiali_dict[row["id2"]]

                collegamento = Collegamento(
                    filiale1,
                    filiale2,
                    valore
                )
                self._edges.append(collegamento)
                self.G.add_edge(
                    filiale1,
                    filiale2,
                    weight=valore
                )


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
