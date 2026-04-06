import matplotlib.pyplot as plt
import numpy as np


# =========================================================
# Graphique 1 : comparaison des approches
# =========================================================

# Strategie 1 non incluse ici car elle echoue
noms_approches = ["Strategie 2", "Strategie 3", "PuLP"]
scores = [516, 516, 524]
score_optimal = 524

plt.figure(figsize=(8, 5))
plt.bar(noms_approches, scores)
plt.axhline(score_optimal, linestyle="--", label="Score optimal PuLP")
plt.title("Comparaison des scores des approches")
plt.ylabel("Score total")
plt.xlabel("Approche")

for i, score in enumerate(scores):
    plt.text(i, score + 1, str(score), ha="center")

plt.legend()
plt.tight_layout()
plt.savefig("graphique1_scores_approches.png")
plt.show()


# =========================================================
# Graphique 2 : croissance du nombre d'appels recursifs
# =========================================================

# Cas de base tires des 2 meilleurs joueurs
SCORE_1 = 93
SCORE_2 = 91

compteur_naif = 0
compteur_memo = 0


def fib_naif(n):
    global compteur_naif
    compteur_naif += 1

    if n == 0:
        return SCORE_1
    if n == 1:
        return SCORE_2
    return fib_naif(n - 1) + fib_naif(n - 2)


def fib_memo(n, memo=None):
    global compteur_memo

    if memo is None:
        memo = {}

    compteur_memo += 1

    if n in memo:
        return memo[n]

    if n == 0:
        return SCORE_1
    if n == 1:
        return SCORE_2

    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


valeurs_n = list(range(1, 26))
appels_naif = []
appels_memo = []

for n in valeurs_n:
    compteur_naif = 0
    compteur_memo = 0

    fib_naif(n)
    fib_memo(n)

    appels_naif.append(compteur_naif)
    appels_memo.append(compteur_memo)

plt.figure(figsize=(8, 5))
plt.plot(valeurs_n, appels_naif, marker="o", label="fib_naif")
plt.plot(valeurs_n, appels_memo, marker="o", label="fib_memo")
plt.yscale("log")
plt.title("Croissance du nombre d'appels recursifs")
plt.xlabel("n")
plt.ylabel("Nombre d'appels (echelle logarithmique)")
plt.legend()
plt.tight_layout()
plt.savefig("graphique2_appels_recursifs.png")
plt.show()


# =========================================================
# Graphique 3 : budget et poids par equipe (PuLP)
# On affiche ici le pourcentage d'utilisation des limites
# pour pouvoir comparer budget et poids sur un meme graphique.
# =========================================================

equipes = ["Equipe A", "Equipe B"]

# Resultats PuLP
budget_equipes = [3350, 5100]
poids_equipes = [213, 247]

budget_max = 8500
poids_max = 250

budget_pourcent = [(val / budget_max) * 100 for val in budget_equipes]
poids_pourcent = [(val / poids_max) * 100 for val in poids_equipes]

x = np.arange(len(equipes))
largeur = 0.35

plt.figure(figsize=(8, 5))
barres_budget = plt.bar(x - largeur / 2, budget_pourcent, largeur, label="Budget utilise (%)")
barres_poids = plt.bar(x + largeur / 2, poids_pourcent, largeur, label="Poids utilise (%)")

plt.axhline(100, linestyle="--", label="Limite maximale")
plt.xticks(x, equipes)
plt.ylabel("Pourcentage d'utilisation")
plt.xlabel("Equipes")
plt.title("Utilisation du budget et du poids par equipe (PuLP)")
plt.legend()

# Valeurs au-dessus des barres
for i in range(len(equipes)):
    plt.text(x[i] - largeur / 2, budget_pourcent[i] + 1,
             f"{budget_equipes[i]} $", ha="center")
    plt.text(x[i] + largeur / 2, poids_pourcent[i] + 1,
             f"{poids_equipes[i]} kg", ha="center")

plt.tight_layout()
plt.savefig("graphique3_budget_poids_equipes.png")
plt.show()