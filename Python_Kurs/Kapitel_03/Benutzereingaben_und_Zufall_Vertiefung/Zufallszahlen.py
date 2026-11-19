import random

def Randint_Zahl() -> None:
        """
        Random Int Zahl würfeln mit random.randint
        """
        for _ in range(7):
            Integer_Zahl: int = random.randint(1, 10)
            print(f"Du hast eine {Integer_Zahl} gewürfelt.")

if __name__ == "__main__":
    Randint_Zahl()