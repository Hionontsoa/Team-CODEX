"""Point d'entrée du projet Sac à dos 0-1 — ISPM."""

import json
import random
from pathlib import Path

from partie_1.tentative import (
    charger_instance,
    construire_tentative,
    solveur_budget,
)
from partie_1.validation import valider
from partie_2.qualites import calculer_qualites, glouton
from partie_2.softmax import calculer_probabilites, selectionner_objet
from partie_3.partie3 import executer_partie_3



RACINE = Path(__file__).resolve().parent


# ----------------------------------------------------------------------
# Partie 1 : affichage des validations et des expériences uniformes.
# Personnalisation possible : graines, budget et fichiers d'instances.
# ----------------------------------------------------------------------
def executer_partie_1():
    # chargement de l'instance cours_3.
    print("\n=== Partie 1 : validation et tirage uniforme ===")
    instance = charger_instance(RACINE / "instances" / "cours_3.json")
    objets = instance["objets"]

    #  affichage des trois sélections demandées.
    for indices in ([0, 1], [0], [1, 2]):
        resultat = valider(objets, instance["capacite"], instance["cible"], indices)
        print(f"Sélection {indices} : poids={resultat['poids']}, "
              f"valeur={resultat['valeur']}, valide={resultat['valide']} "
              f"({resultat['raison']})")

    #  explications théoriques des deux modèles probabilistes.
    print("Probabilité théorique uniforme parmi les 8 sous-ensembles : "
          "3/8 = 37.50 %")
    print("Probabilité théorique de la tentative progressive : "
          "100 % pour cours_3")

    #  expériences reproductibles avec les graines du sujet.
    for graine in (101, 202, 303):
        generateur = random.Random(graine)
        succes = 0
        for _ in range(300):
            selection = construire_tentative(
                objets, instance["capacite"], instance["cible"], generateur
            )
            if selection is not None:
                resultat = valider(
                    objets, instance["capacite"], instance["cible"], selection
                )
                succes += resultat["valide"]
        taux = succes / 300 * 100
        print(f"Graine {graine} : {succes}/300 succès, taux={taux:.2f} %")

    #  cas impossible avec budget limité.
    impossible = charger_instance(RACINE / "instances" / "impossible_3.json")
    resultat = solveur_budget(
        impossible["objets"],
        impossible["capacite"],
        impossible["cible"],
        300,
        101,
    )
    print(f"impossible_3 avec cible 11 : {resultat}")
    print("Explication : INCONNU signifie seulement qu'aucune solution n'a été "
          "trouvée dans le budget imposé.")


# ----------------------------------------------------------------------
# Partie 2 : calcul des qualités, vérifications et tirages pondérés.
# Personnalisation possible : température, nombre de tirages et instances.
# ----------------------------------------------------------------------
def executer_partie_2():
    #  densités brutes de cours_3.
    print("\n=== Partie 2 : qualités et tirage pondéré ===")
    cours = charger_instance(RACINE / "instances" / "cours_3.json")
    densites_cours = calculer_qualites(cours["objets"], "densite")
    print("Densités brutes cours_3 :", [
        round(densite, 6) for densite in densites_cours
    ])

    #  calcul stable des poids exponentiels à T=0.10.
    maximum = max(densites_cours)
    poids = [
        __import__("math").exp((densite - maximum) / 0.10)
        for densite in densites_cours
    ]
    total = sum(poids)
    probabilites = [poids_ / total for poids_ in poids]
    print("Poids exponentiels T=0.10 :", [
        round(poids_, 6) for poids_ in poids
    ])
    print("Probabilités :", [round(p, 6) for p in probabilites])
    print(f"Somme des probabilités : {sum(probabilites):.12f}")

    #  vérification du choix pour u=0.60.
    u = 0.60
    cumul = 0.0
    premier_u = None
    for indice, probabilite in enumerate(probabilites):
        cumul += probabilite
        if premier_u is None and cumul > u:
            premier_u = cours["objets"][indice]["nom"]
    print(f"u={u:.2f} dans l'ordre A, B, C : premier choix={premier_u}")

    #  comparaison des stratégies gloutonnes sur qualite_6.
    qualite = charger_instance(RACINE / "instances" / "qualite_6.json")
    valeurs = calculer_qualites(qualite["objets"], "valeur")
    densites = calculer_qualites(qualite["objets"], "densite")
    print("qualite_6 - valeurs :", valeurs)
    print("qualite_6 - densités :", densites)

    selection_valeur = glouton(
        qualite["objets"], qualite["capacite"], qualite["cible"], "valeur"
    )
    selection_densite = glouton(
        qualite["objets"], qualite["capacite"], qualite["cible"], "densite"
    )
    print("Glouton par valeur :", selection_valeur)
    print("Glouton par densité :", selection_densite)

    #  comparaison expérimentale avec les probabilités théoriques.
    generateur = random.Random(101)
    observations = [0] * len(probabilites)
    nombre_tirages = 100000
    for _ in range(nombre_tirages):
        indice = selectionner_objet(densites_cours, 0.10, generateur)
        observations[indice] += 1

    print("\nComparaison Softmax sur 100000 tirages :")
    print("Objet | Théorie | Observée")
    for indice, probabilite in enumerate(probabilites):
        observee = observations[indice] / nombre_tirages
        print(f"{indice} | {probabilite:.6f} | {observee:.6f}")



# ----------------------------------------------------------------------
# Menu utilisateur
# Personnalisation possible : ajouter une nouvelle option dans ce bloc.
# ----------------------------------------------------------------------
def menu():
    while True:
        # affichage des choix disponibles.
        print("\n========================================")
        print("1. Exécuter la partie 1")
        print("2. Exécuter la partie 2")
        print("3. Exécuter la partie 3")
        print("4. Exécuter toutes les parties")
        print("5. Quitter")
        print("========================================")

        # saisie du choix de l'utilisateur.
        choix = input("Votre choix : ").strip()
        try:
            # appel de la partie choisie.
            if choix == "1":
                executer_partie_1()
            elif choix == "2":
                executer_partie_2()
            elif choix == "3":
                executer_partie_3()
            elif choix == "4":
                executer_partie_1()
                executer_partie_2()
                executer_partie_3()
                
            elif choix == "5":
                print("Fin de programme.")
                break
            else:
                print("Choix invalide. Veuillez entrer un nombre entre 1 et 5.")
        #  messages français pour les erreurs prévues.
        except FileNotFoundError as erreur:
            print(f"Erreur : {erreur}")
        except json.JSONDecodeError:
            print("Erreur : un fichier JSON contient une syntaxe invalide.")
        except ValueError as erreur:
            print(f"Paramètre invalide : {erreur}")
        except Exception as erreur:
            print(f"Une erreur inattendue est survenue : {erreur}")


if __name__ == "__main__":
    menu()