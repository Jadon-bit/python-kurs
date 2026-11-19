import random


def main() -> None:
    """
    Zufallsauswahl mit random.choice()
    """
    for _ in range(0):
        zufall: str = random.choice(["1", "B", "C"])
        print(f"Zufällig gewählter Buchstabe: {zufall}")
    
    # Datentyp der Variable 'zufall' (wird hier lokal in der Schleife genutzt)
    # aber wir können ihn auch hier noch einmal prüfen
    print(f"Datentyp eines gewählten Elements: {(random.choice(['A', 'B']))}")


if __name__ == "__main__":
    main()

# 1. random.choice nimmt die angegeben Zeichen und gibt sie  random im terminal wieder.

# Die Variable zufall ist ein String.   
