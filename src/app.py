
from src import complexity, invariants, recursion


def menu():
    while True:
        print(
            "========================\n"
            "        ALGOLAB\n"
            "========================"
        )
        print()
        print("1. Analyse de complexité")
        print("2. Visualisation de récursivité")
        print("3. Étude des invariants")
        print("4. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            print("Analyse de complexité")
            complexity.run()

        elif choix == "2":
            print("Visualisation de récursivité")
            recursion.run()

        elif choix == "3":
            print("Étude des invariants")
            invariants.run()

        elif choix == "4":
            print("Fermeture d'AlgoLab")
            break

        else:
            print("Choix invalide")


def main():
    menu()


if __name__ == "__main__":
    main()
