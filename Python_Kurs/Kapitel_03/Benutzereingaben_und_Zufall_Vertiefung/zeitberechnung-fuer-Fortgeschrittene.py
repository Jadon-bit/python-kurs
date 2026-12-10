import random

def ZeitUmwandler() -> None:
        """
        Gelaufene Zeit von Sekunden in Minuten und Sekunde.
        """
        for _ in range(1):
            Gesamt_Sekunden_Zeit: int = random.randint(1200, 2100)
            Minuten_Zeit: int = Gesamt_Sekunden_Zeit // 60
            Sekunden_Zeit: int = Minuten_Zeit % 60
            print(f"{Gesamt_Sekunden_Zeit} Sekunden sind {Minuten_Zeit} Minuten und {Sekunden_Zeit} Sekunden.")
if __name__ == "__main__":
        ZeitUmwandler()
    