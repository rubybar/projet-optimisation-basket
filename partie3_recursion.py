import time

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

SCORE_1 = joueurs_tries[0]["score"]  # David = 93
SCORE_2 = joueurs_tries[1]["score"]  # Bob = 91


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


def fib_naif(n):
    if n == 0:
        return SCORE_1
    if n == 1:
        return SCORE_2
    return fib_naif(n - 1) + fib_naif(n - 2)


def fib_memo(n, memo=None):
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n == 0:
        return SCORE_1
    if n == 1:
        return SCORE_2

    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


# Test score_cumule
resultat_score = score_cumule(joueurs_tries, 2)
print()
print("Score cumule des 2 meilleurs joueurs :", resultat_score)
print()

# Test fib_naif
debut = time.perf_counter()
resultat_fib_naif = fib_naif(35)
fin = time.perf_counter()

print(f"fib_naif(35) = {resultat_fib_naif}")
print(f"Temps : {fin - debut:.6f} s")
print()

# Test fib_memo
debut = time.perf_counter()
resultat_fib_memo = fib_memo(35)
fin = time.perf_counter()

print(f"fib_memo(35) = {resultat_fib_memo}")
print(f"Temps : {fin - debut:.6f} s")