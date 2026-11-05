import random


def main() -> None:
    """
    Zufallszahlen erzeugen mit random.randint()
    """
    for _ in range(0):
        wuerfel: int = random.randint(1, 6)
        print(f"Du hast eine {wuerfel} gewürfelt.")


if __name__ == "__main__":
    main()

# 1.random.randit ist die Funktion die eine Zahl zufällig wählt von der angegebenen range von Zahle.

# 2.Würfel ist ein Integer nach Ausführung des Programms

# 3.Die Anzahl von Würfel versuchen ändert sich und welche Zahlen gewürfelt werden können

import random


def main() -> None:
    """
    Zufallszahlen erzeugen mit random.random()
    """
    for _ in range(0):
        zufall: float = random.random()
        print(f"Zufallszahl: {zufall}")


if __name__ == "__main__":
    main()

# 1. random.random returned eine random float zwischen 1 und 0

# 2.Es ist eine float

import random


def main() -> None:
    """
    Zufallsauswahl mit random.choice()
    """
    for _ in range(4):
        zufall: str = random.choice(["1", "B", "C"])
        print(f"Zufällig gewählter Buchstabe: {zufall}")
    
    # Datentyp der Variable 'zufall' (wird hier lokal in der Schleife genutzt)
    # aber wir können ihn auch hier noch einmal prüfen
    print(f"Datentyp eines gewählten Elements: {type(random.choice(['A', 'B']))}")


if __name__ == "__main__":
    main()

# 1. random.shuffle shuffled die angegeben