"""Construction de tentatives uniformes pour le sac à dos 0-1."""

import json
import random
from pathlib import Path

from partie_1.validation import calculer_poids_valeur, valider


RACINE = Path(__file__).resolve().parents[1]


# ----------------------------------------------------------------------
# Chargement des instances
# Personnalisation possible : chemin, validation ou noms des objets.
# ----------------------------------------------------------------------
def charger_instance(nom_fichier):
    """Charge une instance JSON et la transforme en objets structurés."""
    # résolution absolue ou relative du chemin.
    chemin = Path(nom_fichier)
    if not chemin.is_absolute():
        chemin = RACINE / chemin

    if not chemin.exists():
        raise FileNotFoundError(f"Instance introuvable : {chemin}")

    # lecture du fichier JSON.
    with chemin.open("r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    # extraction et conversion des paramètres principaux.
    try:
        capacite = int(donnees["capacite"])
        cible = int(donnees["cible"])
        objets_bruts = donnees["objets"]
        noms = donnees.get("noms")
    except (KeyError, TypeError, ValueError) as erreur:
        raise ValueError(f"Instance mal formatée : {chemin}") from erreur

    if capacite < 0 or cible < 0 or not isinstance(objets_bruts, list):
        raise ValueError(f"Instance mal formatée : {chemin}")

    # création de la liste structurée des objets.
    objets = []
    for indice, objet_brut in enumerate(objets_bruts):
        if not isinstance(objet_brut, (list, tuple)) or len(objet_brut) != 2:
            raise ValueError(f"Instance mal formatée : {chemin}")
        poids, valeur = objet_brut
        poids = int(poids)
        valeur = int(valeur)
        if poids <= 0 or valeur < 0:
            raise ValueError(f"Instance mal formatée : {chemin}")

        objets.append({
            "indice": indice,
            "nom": noms[indice] if noms and indice < len(noms) else str(indice),
            "poids": poids,
            "valeur": valeur,
        })

    #  retour de l'instance complète au format du programme.
    return {
        "nom": donnees.get("nom", chemin.stem),
        "capacite": capacite,
        "cible": cible,
        "objets": objets,
    }


def choisir_uniformement(candidats, generateur):
    """Choisit uniformément un objet parmi une liste d'indices."""
    # Bloc : gestion du cas où aucun objet n'est admissible.
    if not candidats:
        return None
    # Bloc : tirage uniforme effectué par random.choice.
    return generateur.choice(candidats)


# ----------------------------------------------------------------------
# Construction d'une tentative uniforme
# Personnalisation possible : règles d'admissibilité ou arrêt.
# ----------------------------------------------------------------------
def construire_tentative(objets, capacite, cible, generateur):
    """Construit une tentative avec tirage uniforme parmi les candidats admissibles."""
    #  sac vide et liste des objets encore inutilisés.
    selection = []
    inutilises = list(range(len(objets)))

    #  répétition jusqu'au succès ou à l'épuisement.
    while True:
        totaux = calculer_poids_valeur(objets, selection)
        #  arrêt dès que la cible est atteinte.
        if totaux["valeur"] >= cible:
            return selection

        #  recherche des objets respectant la capacité restante.
        admissibles = []
        poids_selection = totaux["poids"]
        for indice in inutilises:
            if poids_selection + objets[indice]["poids"] <= capacite:
                admissibles.append(indice)

        if not admissibles:
            return None

        #  tirage uniforme puis mise à jour du sac.
        indice = choisir_uniformement(admissibles, generateur)
        selection.append(indice)
        inutilises.remove(indice)


def tentative_uniforme(objets, capacite, cible, generateur):
    """Alias pédagogique pour construire une tentative uniforme."""
    return construire_tentative(objets, capacite, cible, generateur)


def solveur_budget(objets, capacite, cible, budget, graine):
    """Effectue au plus budget tentatives et ne conclut jamais NON."""
    #  validation du budget demandé.
    if budget < 0:
        raise ValueError("Le nombre maximal de tentatives doit être positif ou nul.")

    #  générateur reproductible créé une seule fois.
    generateur = random.Random(graine)
    #  répétition jusqu'à épuisement du budget.
    for _ in range(budget):
        selection = construire_tentative(objets, capacite, cible, generateur)
        if selection is not None:
            resultat = valider(objets, capacite, cible, selection)
            if resultat["valide"]:
                return "OUI"
    #  budget épuisé sans solution, donc résultat inconnu.
    return "INCONNU"