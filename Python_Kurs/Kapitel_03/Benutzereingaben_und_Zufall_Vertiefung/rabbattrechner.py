def Rabattrechner() -> None:
    """
    Rechnet Rabatte aus je nach  Kaufpreis.
    """
    Kaufpreis_str: str = input("Was ist der Kaufpreis den sie angeben möchten nur positive Zahlen:")
    Kaufpreis: float = float(Kaufpreis_str)
    Rabattbetrag_str: str = input("Wie viel Rabbat möchten sie 1-100:")
    Rabattbetrag_Prozent: int = int(Rabattbetrag_str)
    Rabbatbetrag: float = Rabattbetrag_Prozent / 100
    print(f"Du hast einen Rabatt von {Rabattbetrag_Prozent}%.")
    Rabatt_Abzug: float = Rabbatbetrag * Kaufpreis
    Kaufpreis_mit_Rabatt: float = Kaufpreis - Rabatt_Abzug
    print(f"Der Rabatt beträgt {Rabatt_Abzug} Euro.")
    print(f"Der neue Preis beträgt {Kaufpreis_mit_Rabatt} Euro.")
if __name__ == "__main__":
    Rabattrechner()   