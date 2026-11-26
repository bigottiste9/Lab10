from dataclasses import dataclass
from model.filiale import Filiale

@dataclass
class Collegamento:
    filiale1: Filiale
    filiale2: Filiale
    valore: float

    def __str__(self):
        return f"{self.filiale1} - {self.filiale2}: {self.valore:.2f} euro"

    def __repr__(self):
        return self.__str__()