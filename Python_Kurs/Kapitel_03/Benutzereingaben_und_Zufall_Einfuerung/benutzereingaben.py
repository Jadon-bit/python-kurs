def main() -> None:
    """
    Einfache Benutzereingabe und Ausgabe mit f-Strings
    """
    name: str = input("Bitte gib deinen Namen ein: ")
    print(f"Du heißt: {name}")
    
    alter_str: str = input("Bitte gib dein Alter ein: ")
    alter: int = int(alter_str)
    print(f"Du bist {alter} Jahre alt.")


if __name__ == "__main__":
    main()

#1. Sie gibt den User einen Die Möglichkeit Sachen einzugeben und davor einen text zu schreiben und dann den input zu speichern als Variable.

#2. alter ist  ein Integer und name ist String.

