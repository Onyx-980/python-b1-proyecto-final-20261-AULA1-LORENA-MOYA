# Importem les classes que necessitem per poder utilitzar-les en aquest mòdul.
from users.user import Cashier, Customer
from products.product import Product


class Order:
    # Representa una comanda: un caixer atén un client
    # i hi va afegint productes.

    def __init__(self, cashier: Cashier, customer: Customer):
        # La comanda comença amb el caixer, el client
        # i una llista de productes buida.
        self.cashier = cashier
        self.customer = customer
        self.products = []

    def add(self, product: Product):
        # Afegim un producte a la llista de productes de la comanda.
        self.products.append(product)

    def calculateTotal(self) -> float:
        # Retorna el preu total de la comanda sumant el preu de tots els productes.
        total = 0.0
        for product in self.products:
            total += product.price
        return round(total, 2)  # Retorna el total amb 2 decimals

    def show(self):
        # Mostra tota la informació de la comanda: client, caixer,
        # productes (numerats) i preu total.
        print("Hola: " + self.customer.describe())
        print("Atès per: " + self.cashier.describe())
        numero = 1
        for product in self.products:
            print(f"Producte {numero}: {product.describe()}")
            numero += 1
        print(f"Preu total: {self.calculateTotal()}")