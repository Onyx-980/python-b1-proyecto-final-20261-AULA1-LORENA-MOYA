import pandas as pd


class CSVFileManager:  # classe que gestiona fitxers CSV
    # Fa que s' inicialitzi la ruta del fitxer CSV que es vol llegir o escriure.
    def __init__(self, path: str):
        self.path = path

    # Llegeix el fitxer CSV i farà retornar un DataFrame amb les dades.
    def read(self) -> str:
        return pd.read_csv(self.path)

    # Escriu un DataFrame en un fitxer CSV. El DataFrame s'ha de passar com a paràmetre.
    def write(self, dataFrame):
        dataFrame.to_csv(self.path, index=False)
