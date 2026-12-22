from abc import ABC, abstractmethod

class ComposantVentes(ABC):

    @abstractmethod
    def nom(self) -> str:
        return self._nom

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass