def Taschenrechner() -> None:
    """
    Taschenrechner mit Benutzereingaben
    """
    
    Zahl_1_str: str = input("Bitte gebe die erste Nummer ein mit der du eine Addition durchführen willst:")
    Zahl_1: int = int(Zahl_1_str)

    Zahl_2_str: str = input("Bitte gebe die zweite Nummer ein mit der du eine Addition durchführen willst:")
    Zahl_2: int = int(Zahl_2_str)

    Rechnung: int = Zahl_1 + Zahl_2
    print(f"Die Addition deiner zwei angegebenen Zahlen ergebiet:{Rechnung}")
          
if __name__ == "__main__":
    Taschenrechner()