from composantventes import ComposantVentes

class FeuilleVentes(ComposantVentes):
    def __init__(self, nom: str):
        self.nom = nom

    def ventes_totales(self) -> float:
        total = 0.0
        for v in _ventes:
            if v["employe"] == self.nom:
                total += v["montant"]
        return total
    
    def nombre_transactions(self) -> int:
        count = 0
        for v in _ventes:
            if v["employe"] == self._nom:
                count += 1
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


class Employe(FeuilleVentes):
    pass