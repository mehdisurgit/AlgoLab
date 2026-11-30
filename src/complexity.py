
import matplotlib.pyplot as plt
import time

def run():
    print("=== ANALYSE DE COMPLEXITÉ ===")
    print()
    print("Saisis ton algorithme Python.")
    print("Utilise n comme taille d'entrée.")
    print("Écris FIN sur une nouvelle ligne pour terminer.")
    print()

    lignes = []

    while True:
        ligne = input()

        if ligne == "FIN":
            break

        lignes.append(ligne)

    code = "\n".join(lignes)

    valeurs_n = [10, 50, 100, 200, 500, 1000]
    temps = []

    for n in valeurs_n:
        environnement = {"n": n}
        debut = time.perf_counter()

        exec(code, {"__builtins__": __builtins__}, environnement)

        fin = time.perf_counter()
        temps.append(fin - debut)

    plt.plot(valeurs_n, temps, marker="o", label="Temps d'exécution")

    plt.title("AlgoLab - Analyse de complexité")
    plt.xlabel("Taille de l'entrée (n)")
    plt.ylabel("Temps d'exécution (secondes)")
    plt.legend()
    plt.grid()
    plt.show()
