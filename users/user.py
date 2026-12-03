from abc import ABC, abstractmethod


class User(ABC):
    # Classe abstracta: el motlle de tots els usuaris (caixers i clients).
    # Tots tenen dni, nom i edat.
    def __init__(self, dni: str, name: str, age: int):
        self.dni = dni
        self.name = name
        self.age = age

    @abstractmethod
    def describe(self):
        pass


class Cashier(User):
    def __init__(self, dni: str, name: str, age: int, timeTable: str, salary: float):
        # Cashier és un usuari que té un horari i un salari. Com que hereta de User,
        # ha de tenir el mètode describe().
        # Tenen en comú que tots dos són usuaris, així que tenen dni, nom i edat.
        super().__init__(dni, name, age)
        self.timeTable = timeTable
        self.salary = salary

    def describe(self):
        return f"Caixer - Nom: {self.name}, DNI: {self.dni}, Horari: {self.timeTable}, Salari: {self.salary}."


class Customer(User):
    def __init__(self, dni: str, name: str, age: int, email: str, postalCode: str):
        # El customer és el client que compra productes.
        # Com que hereta de User, ha de tenir el mètode describe().
        # Tenen en comú que tots dos són usuaris, així que tenen dni, nom i edat.
        super().__init__(dni, name, age)
        self.email = email
        self.postalCode = postalCode

    def describe(self):
        return f"Client - Nom: {self.name}, DNI: {self.dni}, Edat: {self.age}, Correu: {self.email}, Codi Postal: {self.postalCode}"