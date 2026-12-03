# Mòdul food_package: defineix els diferents tipus d'embolcall
# (paper, ampolla, got i caixa) que faran servir els productes.

from abc import ABC, abstractmethod


class FoodPackage(ABC):
    # Classe abstracta: és el "motlle" de tots els embolcalls.

    @abstractmethod
    def pack(self) -> str:
        # Mètode abstracte: retorna el tipus d'embolcall
        pass

    @abstractmethod
    def material(self) -> str:
        # Mètode abstracte: retorna el material de l'embolcall
        pass

    def describe(self):
        # Retorna un text amb la informació de l'embolcall i el material
        return f"Embolcall: {self.pack()}, Material: {self.material()}"


class Wrapping(FoodPackage):
    # Embolcall de paper per a les hamburgueses.
    # Hereta de FoodPackage i per això està obligada
    # a tenir els mètodes pack() i material().
    def pack(self) -> str:
        return "Paper d'alumini per a menjar"

    def material(self) -> str:
        return "Alumini"


class Bottle(FoodPackage):
    # Ampolla de vidre per a begudes.
    # Hereta de FoodPackage i per això està obligada
    # a tenir els mètodes pack() i material().
    def pack(self) -> str:
        return "Ampolla"

    def material(self) -> str:
        return "Vidre"


class Glass(FoodPackage):
    # Got de vidre per a begudes.
    # Hereta de FoodPackage i per això està obligada
    # a tenir els mètodes pack() i material().
    def pack(self) -> str:
        return "Got"

    def material(self) -> str:
        return "Vidre"


class Box(FoodPackage):
    # Caixa de cartró per a aliments.
    # Hereta de FoodPackage i per això està obligada
    # a tenir els mètodes pack() i material().
    def pack(self) -> str:
        return "Caixa"

    def material(self) -> str:
        return "Cartró"
  