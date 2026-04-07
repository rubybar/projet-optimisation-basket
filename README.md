# Projet d'optimisation de tournoi de basketball


Projet réalisé dans le cadre du cours **Intelligence Artificielle 1**.

## Objectif

Le but de ce projet est de construire un système complet d’optimisation en Python pour former deux équipes de basketball à partir de 8 joueurs candidats.

Le projet compare trois approches :

- **Programmation linéaire avec PuLP** : solution optimale exacte
- **Algorithmes gloutons** : solutions rapides mais pas toujours optimales
- **Programmation dynamique** : comparaison entre récursivité naïve et version mémorisée

## Contraintes du problème

- budget total maximal : **8500 $**
- exactement **2 équipes**
- exactement **3 joueurs par équipe**
- poids maximal par équipe : **250 kg**
- un joueur ne peut appartenir qu’à **une seule équipe**

## Fichiers du projet

- `partie1_pl.py` : résolution optimale avec PuLP
- `partie2_glouton.py` : stratégies gloutonnes
- `partie3_recursion.py` : récursivité et programmation dynamique
- `graphiques.py` : génération des graphiques d’analyse

## Bibliothèques utilisées

- `pulp`
- `matplotlib`
- `numpy`

Les dépendances se trouvent dans `requirements.txt`.

## Installation

Créer et activer un environnement virtuel, puis installer les dépendances :

```bash
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
