from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    def get_all_filiali(self):
        conn = DBConnect.get_connection()

        if conn is None:
            return []
        cursor = conn.cursor(dictionary=True)
        try:
            query= """
                SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                FROM filiale
            """
            cursor.execute(query)
            results= cursor.fetchall()
            filiali = []

            for row in results:
                filiale = Filiale(
                    id = row["id"],
                    codice = row["codice"],
                    nome = row["nome"],
                    citta = row["citta"],
                    provincia = row["provincia"],
                    latitudine = row["latitudine"],
                    longitudine = row["longitudine"]
                )
                filiali.append(filiale)
            return filiali
        finally:
            cursor.close()
            conn.close()
    def get_all_collegamenti(self):
        conn = DBConnect.get_connection()

        if conn is None:
            return []
        cursor = conn.cursor(dictionary=True)
        try:
            query= """
                SELECT
                    LEAST (id_filiale_origine, id_filiale_destinazione) AS id1,
                    GREATEST (id_filiale_origine, id_filiale_destinazione) AS id2,
                    AVG (importo) AS valore
                FROM bonifico
                WHERE id_filiale_origine != id_filiale_destinazione
                GROUP BY id1, id2
            """
# Questa query SQL permette di individuare tutti i collegamenti esistenti
# tra le filiali, calcolando per ciascuna coppia l'importo medio dei bonifici.
# Vengono utilizzate le funzioni LEAST() e GREATEST() per fare in modo che
# i bonifici effettuati dalla filiale A alla filiale B e quelli effettuati
# dalla filiale B alla filiale A vengano considerati appartenenti allo stesso
# collegamento. LEAST() restituisce l'ID più piccolo tra le due filiali,
# mentre GREATEST() restituisce quello più grande, assegnandoli rispettivamente
# agli alias id1 e id2. La funzione AVG(importo) calcola la media degli importi
# di tutti i bonifici appartenenti alla stessa coppia di filiali.
# GROUP BY raggruppa tutti i bonifici che coinvolgono
# la stessa coppia di filiali, indipendentemente dalla direzione, permettendo
# di ottenere un unico risultato per ogni collegamento. Il valore medio
# ottenuto verrà successivamente utilizzato come peso dell'arco nel grafo NetworkX.

            cursor.execute(query)
            results= cursor.fetchall()

            return results

        finally:
            cursor.close()
            conn.close()