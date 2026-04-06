# Strategie 1 :
# Cette premiere approche gloutonne trie les joueurs par score decroissant.
# Elle a ete conservee meme si elle echoue, car elle montre qu'un bon choix local
# ne garantit pas toujours une solution globale valide.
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

BUDGET_MAX = 8500
POIDS_MAX_EQUIPE = 250
NB_JOUEURS_PAR_EQUIPE = 3
SCORE_OPTIMAL_PULP = 524


def score_equipe(equipe):
    total = 0
    for joueur in equipe:
        total += joueur["score"]
    return total


def salaire_equipe(equipe):
    total = 0
    for joueur in equipe:
        total += joueur["salaire"]
    return total


def poids_equipe(equipe):
    total = 0
    for joueur in equipe:
        total += joueur["poids"]
    return total


def afficher_equipe(nom, equipe):
    print(f"Equipe {nom} :")
    for joueur in equipe:
        print(
            f"- {joueur['nom']} | score={joueur['score']} | "
            f"salaire={joueur['salaire']} $ | poids={joueur['poids']} kg"
        )
    print(f"Score total equipe {nom} : {score_equipe(equipe)}")
    print(f"Salaire total equipe {nom} : {salaire_equipe(equipe)} $")
    print(f"Poids total equipe {nom} : {poids_equipe(equipe)} kg")
    print()


def glouton_score_absolu(joueurs):
    joueurs_tries = sorted(joueurs, key=lambda j: j["score"], reverse=True)

    equipe_a = []
    equipe_b = []
    budget_total = 0

    for joueur in joueurs_tries:
        place = False

        if len(equipe_a) < NB_JOUEURS_PAR_EQUIPE:
            if poids_equipe(equipe_a) + joueur["poids"] <= POIDS_MAX_EQUIPE:
                if budget_total + joueur["salaire"] <= BUDGET_MAX:
                    equipe_a.append(joueur)
                    budget_total += joueur["salaire"]
                    place = True

        if not place and len(equipe_b) < NB_JOUEURS_PAR_EQUIPE:
            if poids_equipe(equipe_b) + joueur["poids"] <= POIDS_MAX_EQUIPE:
                if budget_total + joueur["salaire"] <= BUDGET_MAX:
                    equipe_b.append(joueur)
                    budget_total += joueur["salaire"]
                    place = True

    if len(equipe_a) != 3 or len(equipe_b) != 3:
        
        return None

    return equipe_a, equipe_b


resultat = glouton_score_absolu(joueurs)

if resultat is not None:
    equipe_a, equipe_b = resultat

    afficher_equipe("A", equipe_a)
    afficher_equipe("B", equipe_b)

    score_total = score_equipe(equipe_a) + score_equipe(equipe_b)
    budget_total = salaire_equipe(equipe_a) + salaire_equipe(equipe_b)
    ecart = score_total - SCORE_OPTIMAL_PULP
    ecart_pourcentage = (ecart / SCORE_OPTIMAL_PULP) * 100

    print("Resume global :")
    print("Score total strategie 1 :", score_total)
    print("Budget total utilise :", budget_total, "$")
    print("Ecart avec PuLP :", ecart, "pts")
    print(f"Ecart en pourcentage : {ecart_pourcentage:.2f}%")


# Strategie 2 :




def score_equipe(equipe):
    total = 0
    for joueur in equipe:
        total += joueur["score"]
    return total


def salaire_equipe(equipe):
    total = 0
    for joueur in equipe:
        total += joueur["salaire"]
    return total


def poids_equipe(equipe):
    total = 0
    for joueur in equipe:
        total += joueur["poids"]
    return total


def afficher_equipe(nom, equipe):
    print(f"Equipe {nom} :")
    for joueur in equipe:
        print(
            f"- {joueur['nom']} | score={joueur['score']} | "
            f"salaire={joueur['salaire']} $ | poids={joueur['poids']} kg"
        )
    print(f"Score total equipe {nom} : {score_equipe(equipe)}")
    print(f"Salaire total equipe {nom} : {salaire_equipe(equipe)} $")
    print(f"Poids total equipe {nom} : {poids_equipe(equipe)} kg")
    print()


def afficher_resume(nom_strategie, equipe_a, equipe_b):
    score_total = score_equipe(equipe_a) + score_equipe(equipe_b)
    budget_total = salaire_equipe(equipe_a) + salaire_equipe(equipe_b)
    ecart = score_total - SCORE_OPTIMAL_PULP
    ecart_pourcentage = (ecart / SCORE_OPTIMAL_PULP) * 100

    print(f"Resume global {nom_strategie} :")
    print("Score total :", score_total)
    print("Budget total utilise :", budget_total, "$")
    print("Ecart avec PuLP :", ecart, "pts")
    print(f"Ecart en pourcentage : {ecart_pourcentage:.2f}%")
    print()


def glouton_score_absolu(joueurs):
    joueurs_tries = sorted(joueurs, key=lambda j: j["score"], reverse=True)

    equipe_a = []
    equipe_b = []
    budget_total = 0

    for joueur in joueurs_tries:
        place = False

        if len(equipe_a) < NB_JOUEURS_PAR_EQUIPE:
            if poids_equipe(equipe_a) + joueur["poids"] <= POIDS_MAX_EQUIPE:
                if budget_total + joueur["salaire"] <= BUDGET_MAX:
                    equipe_a.append(joueur)
                    budget_total += joueur["salaire"]
                    place = True

        if not place and len(equipe_b) < NB_JOUEURS_PAR_EQUIPE:
            if poids_equipe(equipe_b) + joueur["poids"] <= POIDS_MAX_EQUIPE:
                if budget_total + joueur["salaire"] <= BUDGET_MAX:
                    equipe_b.append(joueur)
                    budget_total += joueur["salaire"]
                    place = True

    if len(equipe_a) != 3 or len(equipe_b) != 3:
        return None

    return equipe_a, equipe_b


def glouton_ratio_score_salaire(joueurs):
    joueurs_tries = sorted(joueurs, key=lambda j: j["score"] / j["salaire"], reverse=True)

    equipe_a = []
    equipe_b = []
    budget_total = 0

    for joueur in joueurs_tries:
        place = False

        if len(equipe_a) < NB_JOUEURS_PAR_EQUIPE:
            if poids_equipe(equipe_a) + joueur["poids"] <= POIDS_MAX_EQUIPE:
                if budget_total + joueur["salaire"] <= BUDGET_MAX:
                    equipe_a.append(joueur)
                    budget_total += joueur["salaire"]
                    place = True

        if not place and len(equipe_b) < NB_JOUEURS_PAR_EQUIPE:
            if poids_equipe(equipe_b) + joueur["poids"] <= POIDS_MAX_EQUIPE:
                if budget_total + joueur["salaire"] <= BUDGET_MAX:
                    equipe_b.append(joueur)
                    budget_total += joueur["salaire"]
                    place = True

    if len(equipe_a) != 3 or len(equipe_b) != 3:
        return None

    return equipe_a, equipe_b


# =========================
# Strategie 1 : score absolu
# =========================
print("Strategie 1 : meilleur score absolu")
resultat1 = glouton_score_absolu(joueurs)

if resultat1 is None:
    print("Impossible de former deux equipes valides avec cette strategie.")
    print()
else:
    equipe_a, equipe_b = resultat1
    afficher_equipe("A", equipe_a)
    afficher_equipe("B", equipe_b)
    afficher_resume("strategie 1", equipe_a, equipe_b)


# =========================
# Strategie 2 : ratio score / salaire
# =========================
print("Strategie 2 : meilleur ratio score / salaire")
resultat2 = glouton_ratio_score_salaire(joueurs)

if resultat2 is None:
    print("Impossible de former deux equipes valides avec cette strategie.")
    print()
else:
    equipe_a, equipe_b = resultat2
    afficher_equipe("A", equipe_a)
    afficher_equipe("B", equipe_b)
    afficher_resume("strategie 2", equipe_a, equipe_b)    
   