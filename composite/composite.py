from composantventes import ComposantVentes

class CompositeVentes(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._composants = []

    def ajouter(self, composant: ComposantVentes) -> None:
        self._composants.append(composant)

    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        for composant in self._composants:
            total += composant.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        total_transactions = 0
        for composant in self._composants:
            total_transactions += composant.nombre_transactions()
        return total_transactions

    def afficher(self, indent: int = 0) -> None:
        print(' ' * indent + f"Composite: {self.nom()}")
        for composant in self._composants:
            composant.afficher(indent + 2)

class Region(CompositeVentes):
    pass

class Succursale(CompositeVentes):
    pass

class Compagnie(CompositeVentes):
    pass
    