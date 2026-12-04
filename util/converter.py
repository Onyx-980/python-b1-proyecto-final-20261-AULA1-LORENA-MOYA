# Mòdul converter: converteix les taules dels CSV en llistes d'objectes
# (caixers, clients i productes).

from abc import ABC, abstractmethod

from products.product import Drink, Hamburger, HappyMeal, Soda
from users.user import Cashier, Customer


class Converter(ABC):
    # Classe abstracta: és el "motlle" de tots els convertidors.

    @abstractmethod
    def convert(self, dataFrame, *args) -> list:
        pass

    def print(self, objects):
        # Mostra per pantalla la descripció de cada objecte de la llista
        for item in objects:
            print(item.describe())


class CashierConverter(Converter):
    # Converteix cada fila del DataFrame en un objecte (caixer) Cashier
    # i els retorna tots en una llista.
    def convert(self, dataFrame):
        cashiers = []
        # Recorrem la taula fila per fila; cada fila és un caixer
        for index, row in dataFrame.iterrows():
            # Passem el DNI a text perquè després es pugui comparar
            # amb el que l'usuari escriu amb input()
            cashier = Cashier(str(row['dni']), row['name'],
                              row['age'], row['timetable'], row['salary'])
            cashiers.append(cashier)
        return cashiers


class CustomerConverter(Converter):
    # Converteix cada fila del DataFrame en un objecte (client) Customer
    # i els retorna tots en una llista.
    def convert(self, dataFrame):
        customers = []
        # Recorrem la taula fila per fila; cada fila és un client
        for index, row in dataFrame.iterrows():
            # També passem el DNI a text, com als caixers
            customer = Customer(str(row['dni']), row['name'],
                                row['age'], row['email'], row['postalcode'])
            customers.append(customer)
        return customers


class ProductConverter(Converter):
    # Converteix cada fila del DataFrame en un objecte (producte) Product
    # i els retorna tots en una llista.
    def convert(self, dataFrame, productType):
        # productType ens diu quin tipus de producte hi ha al CSV
        # (Hamburger, Soda, Drink o HappyMeal), així sabem quina classe crear.
        products = []
        # Recorrem la taula fila per fila; cada fila és un producte
        for index, row in dataFrame.iterrows():
            if productType == "Hamburger":
                product = Hamburger(str(row['id']), row['name'], row['price'])
            elif productType == "Soda":
                product = Soda(str(row['id']), row['name'], row['price'])
            elif productType == "Drink":
                product = Drink(str(row['id']), row['name'], row['price'])
            elif productType == "HappyMeal":
                product = HappyMeal(str(row['id']), row['name'], row['price'])
            products.append(product)
        return products