import time

def run():
    print("=== ANALYSE DE COMPLEXITÉ ===")
    print()
    print("1. Complexité constante O(1)")
    print("2. Complexité linéaire O(n)")
    print("3. Complexité quadratique O(n²)")
    print("4. Retour au menu principal")

    choix = input("Votre choix : ")

    if choix == 1:
        int(input("Saisis un entier n : "))
    elif choix == 2:
        int(input("Saisis un entier n : "))
    elif choix == 3:
        int(input("Saisis un entier n : "))
    elif choix == 4:
        print("Retour au menu principal")
        time.sleep(2)
