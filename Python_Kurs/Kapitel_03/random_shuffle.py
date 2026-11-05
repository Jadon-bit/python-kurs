import random


def main() -> None:
    """
    Liste mischen mit random.shuffle()
    """
    # Originale Liste
    buchstaben: list[str] = ["A", "B", "C"]
    print(f"Originale Liste: {buchstaben}")
    
    # Liste mehrfach mischen
    for i in range(3):
        random.shuffle(buchstaben)
        print(f"Mischdurchgang {i+1}: {buchstaben}")


if __name__ == "__main__":
    main()

# 1. random.shuffle shuffled die angegeben Liste durch und gibt sie im terminal wieder

# 2. 

print(type(random))