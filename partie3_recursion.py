# Donnees du probleme
joueurs = [
    {"nom": "Alice", "score": 88, "salaire": 1200, "poids": 72},
    {"nom": "Bob", "score": 91, "salaire": 1800, "poids": 85},
    {"nom": "Clara", "score": 84, "salaire": 950, "poids": 68},
    {"nom": "David", "score": 93, "salaire": 2100, "poids": 90},
    {"nom": "Emma", "score": 79, "salaire": 800, "poids": 65},
    {"nom": "Frank", "score": 87, "salaire": 2400, "poids": 95},
    {"nom": "Grace", "score": 85, "salaire": 1050, "poids": 70},
    {"nom": "Hugo", "score": 89, "salaire": 1600, "poids": 80},
]

# Tri des joueurs par score decroissant
joueurs_tries = sorted(joueurs, key=lambda j: j["score"], reverse=True)


def score_cumule(joueurs, k):
    if k == 0:
        print("score_cumule(joueurs, 0) = 0")
        return 0

    score_precedent = score_cumule(joueurs, k - 1)
    joueur = joueurs[k - 1]
    resultat = score_precedent + joueur["score"]

    print(
        f"score_cumule(joueurs, {k}) = "
        f"{score_precedent} + {joueur['score']} ({joueur['nom']}) = {resultat}"
    )

    return resultat


# Test avec les 2 meilleurs joueurs
resultat = score_cumule(joueurs_tries, 2)
print()
print("Score cumule des 2 meilleurs joueurs :", resultat)