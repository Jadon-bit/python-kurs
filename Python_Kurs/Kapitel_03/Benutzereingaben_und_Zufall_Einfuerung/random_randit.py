import random


def main() -> None:
    """
    Zufallszahlen erzeugen mit random.randint()
    """
    for _ in range(1):
        wuerfel: int = random.randint(1, 6)
        print(f"Du hast eine {wuerfel} gewürfelt.")


if __name__ == "__main__":
    main()

# 1.random.randit ist die Funktion die eine Zahl zufällig wählt von der angegebenen range von Zahle.

# 2.Würfel ist ein Integer nach Ausführung des Programms

# 3.Die Anzahl von Würfel versuchen ändert sich und welche Zahlen gewürfelt werden können



