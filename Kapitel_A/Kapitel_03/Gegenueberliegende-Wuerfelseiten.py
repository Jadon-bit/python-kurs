import random

def Gegenüberliegende_Wuerfelseiten() -> None:
    """
    Funktion, die die gegenüberliegende Seite eines Würfels berechnet.
    """
    Wuerfel_Seite_str: str = input("Bitte Gebe die Nummer an wo du die Gegenüber gelegene Zahl auf einem Würfel herausfinden willst:")
    Wuerfel_Seite: int = int(Wuerfel_Seite_str)
    gegenueberliegende_seite: int = 7 - Wuerfel_Seite
    print(f"Du hast die Nummer {Wuerfel_Seite} gewählt und die gegenüberliegende Zahl ist {gegenueberliegende_seite} ,da die Augenzahl der beiden Zahlen 7 ergibt.")

if __name__ == "__main__":
    Gegenüberliegende_Wuerfelseiten()