import csv
import json
import math
import random
from pathlib import Path

import matplotlib.pyplot as plt


RACINE = Path(__file__).resolve().parents[1]


# Lit le fichier JSON et recupere les objets, la capacité K, la cible V et le nom
def charger_instance(chemin_fichier):
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["objets"], data["capacite"], data["cible"], data["nom"]


# Verification si les objets choisis respectent toutes les règles du sac à dos
def valider(objets, K, V, indices):
    n = len(objets)
    deja_vus = []

    # Vérifier que chaque indice existe et qu'il n'y a pas de doublon
    for idx in indices:
        if idx < 0 or idx >= n:
            return False
        if idx in deja_vus:
            return False
        deja_vus.append(idx)

    # Calculer le poids total et la valeur totale du sac
    poids_total = 0
    valeur_totale = 0
    for idx in indices:
        poids = objets[idx][0]
        valeur = objets[idx][1]
        poids_total += poids
        valeur_totale += valeur

    # Vérifier que le poids ne dépasse pas K et que la valeur atteint au moins V
    if poids_total <= K and valeur_totale >= V:
        return True
    else:
        return False


# Calcule la note (score) de chaque objet selon sa valeur ou sa densité
def qualites(objets, critere="densite", normaliser=True):
    scores = []
    for objet in objets:
        poids = objet[0]
        valeur = objet[1]
        if critere == "valeur":
            scores.append(float(valeur))
        elif critere == "densite":
            scores.append(valeur / poids)

    
    if normaliser == False:
        return scores

    # Ramener tous les scores entre 0 et 1 
    q_min = min(scores)
    q_max = max(scores)
    if q_max == q_min:
        return [1.0] * len(scores)

    scores_normalises = []
    for q in scores:
        q_norm = (q - q_min) / (q_max - q_min)
        scores_normalises.append(q_norm)

    return scores_normalises


# Choisit un objet parmi les candidats possibles 
def choisir(candidats, rng, scores=None, T=None):
    # Cas 1 : Tirage uniforme (au hasard)
    if scores is None or T is None:
        return rng.choice(candidats)

    # Glouton pur (T = 0) -> on prend toujours la meilleure note
    if T == 0:
        meilleur_score = -1.0
        for j in candidats:
            if scores[j] > meilleur_score:
                meilleur_score = scores[j]

        # Garder tous les candidats qui ont cette meilleure note 
        meilleurs_candidats = []
        for j in candidats:
            if scores[j] == meilleur_score:
                meilleurs_candidats.append(j)

        return rng.choice(meilleurs_candidats)

    #  Softmax (T > 0) -> tirage pondéré selon la température T
    if T > 0:
        # Trouver la note max m pour éviter que l'exponentielle soit trop grande
        m = max(scores[j] for j in candidats)

        # Calculer les poids exponentiels de chaque candidat
        poids_a = []
        somme_a = 0.0
        for j in candidats:
            a = math.exp((scores[j] - m) / T)
            poids_a.append(a)
            somme_a += a

        # Tirer un nombre u entre 0 et 1 et additionner les probabilités jusqu'à le dépasser
        u = rng.random()
        cumul = 0.0
        for i in range(len(candidats)):
            proba = poids_a[i] / somme_a
            cumul += proba
            if cumul > u:
                return candidats[i]

        return candidats[-1]


# Fait une tentative complète de remplissage en partant d'un sac vide
def tentative(objets, K, V, rng, scores=None, T=None):
    n = len(objets)
    sac = []
    poids_actuel = 0
    valeur_actuelle = 0

    # Ajouter des objets tant qu'on n'a pas atteint la valeur cible V
    while valeur_actuelle < V:
        # Chercher les objets non pris qui rentrent encore dans le sac
        candidats = []
        for j in range(n):
            poids_objet = objets[j][0]
            if j not in sac and (poids_actuel + poids_objet <= K):
                candidats.append(j)

        # Si plus aucun objet ne rentre avant d'atteindre V, la tentative échoue
        if len(candidats) == 0:
            return None

        # Tirer un objet parmi les candidats et le mettre dans le sac
        choix = choisir(candidats, rng, scores=scores, T=T)
        sac.append(choix)
        poids_actuel += objets[choix][0]
        valeur_actuelle += objets[choix][1]

    # Vérifier que le sac final est bien valide avant de le retourner
    if valider(objets, K, V, sac):
        return sac
    else:
        return None


# Lance toutes les expériences de la Partie 3 sur compromis_10
def executer_partie_3():
    # Charger l'instance et calculer les densités normalisées
    instance_path = RACINE / "instances" / "compromis_10.json"
    objets, K, V, nom = charger_instance(instance_path)
    scores_norm = qualites(objets, critere="densite", normaliser=True)

    graines = [101, 202, 303]
    nb_tentatives = 300

    # Liste des 7 réglages à tester
    reglages = [
        ("uniforme", None, None),
        ("glouton", scores_norm, 0),
        ("softmax", scores_norm, 0.05),
        ("softmax", scores_norm, 0.15),
        ("softmax", scores_norm, 0.30),
        ("softmax", scores_norm, 0.70),
        ("softmax", scores_norm, 2.0),
    ]

    lignes_csv = []
    resultats = {}
    taux_uniforme = 0.0
    temperatures_courbe = []
    taux_courbe = []

    # Tester chaque réglage sur les 3 graines (300 essais par graine)
    for nom_reglage, sc, temp in reglages:
        total_succes = 0

        for g in graines:
            rng = random.Random(g)
            succes = 0
            for _ in range(nb_tentatives):
                resultat = tentative(objets, K, V, rng, scores=sc, T=temp)
                if resultat is not None:
                    succes += 1

            total_succes += succes
            taux_graine = round(succes / nb_tentatives, 4)

            # Ajouter la ligne de résultat pour le fichier CSV
            lignes_csv.append([
                nom,
                nom_reglage,
                "" if temp is None else temp,
                g,
                nb_tentatives,
                succes,
                taux_graine
            ])

        # Calculer le taux global sur l'ensemble des graines
        total_tentatives = len(graines) * nb_tentatives
        resultats[(nom_reglage, temp)] = (total_succes, total_tentatives)
        taux_moyen = total_succes / total_tentatives * 100

        # Garder les valeurs pour tracer la courbe
        if temp is None:
            taux_uniforme = taux_moyen
        else:
            temperatures_courbe.append(temp)
            taux_courbe.append(taux_moyen)

    # Afficher les taux globaux de toutes les stratégies
    print("\nTaux de succès globaux")
    meilleur_taux = -1.0
    meilleure_temperature = None
    for (strategie, temperature), (succes, tentatives) in resultats.items():
        taux = succes / tentatives * 100
        if strategie == "uniforme":
            nom_strategie = "Uniforme"
        elif strategie == "glouton":
            nom_strategie = "Glouton densité"
        else:
            nom_strategie = f"Softmax T={temperature:g}"
        print(f"- {nom_strategie} : {taux:.2f} %")

        if strategie == "softmax" and taux > meilleur_taux:
            meilleur_taux = taux
            meilleure_temperature = temperature

    if meilleure_temperature is not None:
        print(
            f"Meilleur réglage : Softmax T={meilleure_temperature:g} "
            f"({meilleur_taux:.2f} %)"
        )

    dossier_resultats = RACINE / "resultats"
    dossier_resultats.mkdir(parents=True, exist_ok=True)

    # Enregistrer toutes les mesures dans le fichier CSV
    fichier_csv = dossier_resultats / "resultats_compromis_10.csv"
    with open(fichier_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["instance", "reglage", "temperature", "graine", "tentatives", "succes", "taux_succes"])
        writer.writerows(lignes_csv)

    # Tracer et sauvegarder le graphique des taux de succès selon T
    plt.figure(figsize=(8, 5))
    plt.plot(temperatures_courbe, taux_courbe, marker="o", label="Densité (T=0 glouton, T>0 softmax)")
    plt.axhline(y=taux_uniforme, color="red", linestyle="--", label=f"Référence uniforme ({taux_uniforme:.2f}%)")
    plt.title("Taux de succès sur compromis_10 selon la température T")
    plt.xlabel("Température T")
    plt.ylabel("Taux de succès (%)")
    plt.xticks(temperatures_courbe, [str(t) for t in temperatures_courbe])
    plt.grid(True)
    plt.legend()
    fichier_graphique = dossier_resultats / "courbe_temperature.png"
    plt.savefig(fichier_graphique)
    plt.close()
    print(f"Résultats enregistrés dans : {fichier_csv}")
    print(f"Courbe de température enregistrée dans : {fichier_graphique}")



if __name__ == "__main__":
    executer_partie_3()
