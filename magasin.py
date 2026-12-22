# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================
from abc import ABC, abstractmethod

# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================

import cls

class RegistreVentes:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(RegistreVentes, cls).__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    def enregistrer(self, employe: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe, "montant": montant, "categorie": categorie})
    
    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(self) -> list:
        return list(self._ventes)

    def ventes_par_employe(self, employe_nom: str) -> float:
        total = 0.0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                total += v["montant"]
        return total
    
    def transactions_par_employe(self, employe_nom: str) -> int:
        count = 0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                count += 1
        return count

# ============================================================
# Composants de ventes (interface)
# ============================================================

class ComposantVentes(ABC):
    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self):
        pass

# ============================================================
# Composites de ventes (succursales, régions, compagnie)
# ============================================================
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

# ============================================================
# Employe
# ============================================================

class Employe(ComposantVentes):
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


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")
