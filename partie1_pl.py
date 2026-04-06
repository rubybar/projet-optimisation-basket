from pulp import LpProblem, LpMaximize, LpVariable, lpSum, LpBinary, LpStatus, value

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
EQUIPES = ["A", "B"]

# Indices des joueurs
indices = range(len(joueurs))

# Creation du modele d'optimisation
modele = LpProblem("Optimisation_Basket", LpMaximize)

# Variables binaires :
# x[i][e] = 1 si le joueur i est selectionne dans l'equipe e, sinon 0
x = LpVariable.dicts("x", (indices, EQUIPES), cat=LpBinary)

# Fonction objectif : maximiser le score total des joueurs selectionnes
modele += lpSum(joueurs[i]["score"] * x[i][e] for i in indices for e in EQUIPES)

# Contrainte 1 : exactement 3 joueurs dans chaque equipe
for e in EQUIPES:
    modele += lpSum(x[i][e] for i in indices) == NB_JOUEURS_PAR_EQUIPE

# Contrainte 2 : chaque joueur peut appartenir a au plus une seule equipe
for i in indices:
    modele += x[i]["A"] + x[i]["B"] <= 1

# Contrainte 3 : budget total maximum
modele += lpSum(joueurs[i]["salaire"] * x[i][e] for i in indices for e in EQUIPES) <= BUDGET_MAX

# Contrainte 4 : poids maximum par equipe
for e in EQUIPES:
    modele += lpSum(joueurs[i]["poids"] * x[i][e] for i in indices) <= POIDS_MAX_EQUIPE

# Resolution
modele.solve()

# Affichage du statut
print("Statut de la solution :", LpStatus[modele.status])
print()

# Fonction utilitaire pour afficher une equipe
def afficher_equipe(nom_equipe):
    print(f"Equipe {nom_equipe} :")
    score_total = 0
    salaire_total = 0
    poids_total = 0

    for i in indices:
        if x[i][nom_equipe].varValue == 1:
            joueur = joueurs[i]
            print(
                f"- {joueur['nom']} | score={joueur['score']} | "
                f"salaire={joueur['salaire']} $ | poids={joueur['poids']} kg"
            )
            score_total += joueur["score"]
            salaire_total += joueur["salaire"]
            poids_total += joueur["poids"]

    print(f"Score total equipe {nom_equipe} : {score_total}")
    print(f"Salaire total equipe {nom_equipe} : {salaire_total} $")
    print(f"Poids total equipe {nom_equipe} : {poids_total} kg")
    print()

# Affichage des deux equipes
afficher_equipe("A")
afficher_equipe("B")

# Totaux globaux
score_global = sum(
    joueurs[i]["score"] * x[i][e].varValue for i in indices for e in EQUIPES
)
salaire_global = sum(
    joueurs[i]["salaire"] * x[i][e].varValue for i in indices for e in EQUIPES
)

print("Resume global :")
print("Score total optimal :", int(score_global))
print("Salaire total utilise :", int(salaire_global), "$")
print("Valeur de la fonction objectif :", int(value(modele.objective)))