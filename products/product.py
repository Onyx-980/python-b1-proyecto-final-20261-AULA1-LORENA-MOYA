# Mòdul product: defineix els diferents tipus de productes
# (hamburguesa, refresc, beguda i happy meal) que es poden vendre.

from abc import ABC, abstractmethod
from products.food_package import FoodPackage, Wrapping, Bottle, Glass, Box


class Product(ABC):
    # Classe abstracta: és el "motlle" de tots els productes.
    # Tots els productes tenen un identificador, un nom i un preu.
    def __init__(self, id: str, name: str, price: float):
        self.id = id
        self.name = name
        self.price = price

    def describe(self):
        # Retorna un text amb tota la informació del producte i el seu embolcall
        return (f"Producte - Tipus: {self.type()}, Nom: {self.name}, "
                f"Id: {self.id}, Preu: {self.price}, "
                f"{self.foodPackage().describe()}.")

    @abstractmethod
    def type(self) -> str:
        # Mètode abstracte: retorna el tipus de producte
        pass

    @abstractmethod
    def foodPackage(self) -> FoodPackage:
        # Mètode abstracte: retorna l'embolcall del producte
        pass


class Hamburger(Product):
    # L'hamburguesa és un producte que s'embolica amb paper d'alumini.
    # Com que hereta de Product, ha de tenir type() i foodPackage().
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)

    def type(self) -> str:
        return "Hamburguesa"

    def foodPackage(self) -> FoodPackage:
        return Wrapping()


class Soda(Product):
    # El refresc se serveix en una ampolla.
    # També hereta de Product, així que té type() i foodPackage().
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)

    def type(self) -> str:
        return "Refresc"

    def foodPackage(self) -> FoodPackage:
        return Bottle()


class Drink(Product):
    # Les begudes (aigua, sucs...) es posen en un got.
    # Hereta de Product igual que les altres.
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)

    def type(self) -> str:
        return "Beguda"

    def foodPackage(self) -> FoodPackage:
        return Glass()


class HappyMeal(Product):
    # El menú infantil va dins d'una caixa de cartró.
    # També hereta de Product.
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)

    def type(self) -> str:
        return "Happy Meal"

    def foodPackage(self) -> FoodPackage:
        return Box()