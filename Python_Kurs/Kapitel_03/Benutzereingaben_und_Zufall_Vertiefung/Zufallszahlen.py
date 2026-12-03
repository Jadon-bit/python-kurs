import random

def Randint_Zahl() -> None:
        """
        Random Int Zahl würfeln mit random.randint()
        """
        for _ in range(1):
            Integer_Zahl: int = random.randint(1, 10)
            print(f"Du hast eine {Integer_Zahl} gewürfelt.")

def Random_Zahl() -> None:
        """
        Random Float Zahl würfeln mit random.random()
        """
        for _ in range(1):
            Float_Zahl: float = random.random()
            print(f"Du hast eine {Float_Zahl} gewürfelt.")

def Choice_Liste() -> None:
        """
        Elemente aus Listen Zufällig wählen mit random.choice()
        """
        for _ in range (1):
            Früchte_Liste: list[str] = ["Apfel", "Birnen", "Mandel"]
            Choice_Element: str = random.choice(Früchte_Liste)
            print(f"Du hast einen {Choice_Element}" + "baum gepflanzt")

def Shuffle_Liste() -> None:
        """
        Elemente aus Listen Zufällig shuffeln mit random.shuffle()
        """
        for _ in range(1):
            Zahlen_Liste: list[str] = ["3", "6", "8", "9", "7"]
            Shuffle_Element: str = random.shuffle(Zahlen_Liste)
            print(f"Du hast eine {Shuffle_Element} gewürfelt.")

if __name__ == "__main__":
    Randint_Zahl()
    Random_Zahl()
    Choice_Liste()
    Shuffle_Liste()
