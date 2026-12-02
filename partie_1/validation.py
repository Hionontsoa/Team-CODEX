"""Validation des solutions du problème du sac à dos 0-1."""


# ----------------------------------------------------------------------
# Calcul des totaux d'une sélection
# Personnalisation possible : ajouter une mesure dans le résultat.
# ----------------------------------------------------------------------
def calculer_poids_valeur(objets, indices):
    """Calcule le poids et la valeur d'une sélection d'indices."""
    #  initialisation des totaux.
    poids = 0
    valeur = 0

    # contrôle puis addition de chaque objet sélectionné.
    for indice in indices:
        if not isinstance(indice, int):
            return None
        if indice < 0 or indice >= len(objets):
            return None

        objet = objets[indice]
        poids += objet["poids"]
        valeur += objet["valeur"]

    # retour des totaux calculés.
    return {"poids": poids, "valeur": valeur}


# ----------------------------------------------------------------------
# Validation complète d'une solution
# Personnalisation possible : ajouter une nouvelle contrainte ici.
# ----------------------------------------------------------------------
def valider(objets, capacite, cible, indices):
    """Valide une sélection et retourne toutes les informations utiles."""
    # conversion en liste pour permettre les vérifications.
    indices = list(indices)

    # refus des indices inexistants ou invalides.
    for indice in indices:
        if not isinstance(indice, int) or indice < 0 or indice >= len(objets):
            return {
                "valide": False,
                "raison": "indice invalide",
                "poids": None,
                "valeur": None,
            }

    # détection des indices sélectionnés plusieurs fois.
    if len(indices) != len(set(indices)):
        return {
            "valide": False,
            "raison": "doublon",
            "poids": None,
            "valeur": None,
        }

    #  calcul des poids et valeurs totaux.
    totaux = calculer_poids_valeur(objets, indices)
    poids = totaux["poids"]
    valeur = totaux["valeur"]

    # vérification des contraintes dans l'ordre du sujet.
    if poids > capacite:
        raison = "poids dépasse la capacité"
    elif valeur < cible:
        raison = "valeur inférieure à la cible"
    else:
        raison = "sélection valide"

    # résultat exploitable par les autres fonctions.
    return {
        "valide": raison == "sélection valide",
        "raison": raison,
        "poids": poids,
        "valeur": valeur,
    }