"""Calcul des qualités des objets du sac à dos."""


# ----------------------------------------------------------------------
# Calcul des qualités
# Personnalisation possible : ajouter ici une nouvelle méthode de score.
# ----------------------------------------------------------------------
def calculer_qualites(objets, methode):
    """Calcule les qualités en valeur brute ou en densité."""
    # vérification du nom de la méthode demandée.
    methode = methode.lower()
    if methode not in ("valeur", "densite", "densité"):
        raise ValueError("Méthode invalide : utilisez 'valeur' ou 'densite'.")

    # parcours des objets pour calculer chaque score.
    scores = []
    for objet in objets:
        poids = objet["poids"]
        valeur = objet["valeur"]

        # choix de la formule de qualité.
        if methode == "valeur":
            scores.append(float(valeur))
        else:
            scores.append(valeur / poids)

    # liste renvoyée dans l'ordre des indices des objets.
    return scores


# ----------------------------------------------------------------------
# Normalisation des qualités
# Personnalisation possible : modifier le cas des scores tous identiques.
# ----------------------------------------------------------------------
def normaliser_min_max(scores):
    """Normalise une liste de scores une fois par instance."""
    # identification des valeurs minimale et maximale.
    minimum = min(scores)
    maximum = max(scores)

    # gestion du cas particulier des scores identiques.
    if maximum == minimum:
        return [1.0] * len(scores)

    # application de la formule de normalisation min-max.
    return [(score - minimum) / (maximum - minimum) for score in scores]


# ----------------------------------------------------------------------
# Construction gloutonne
# Personnalisation possible : changer la méthode ou la règle de départ.
# ----------------------------------------------------------------------
def glouton(objets, capacite, cible, methode="densite"):
    """Construit une sélection gloutonne en parcourant les meilleurs objets."""
    # calcul des scores selon la méthode choisie.
    scores = calculer_qualites(objets, methode)

    # initialisation du sac vide et des objets encore disponibles.
    selection = []
    poids = 0
    valeur = 0
    inutilises = set(range(len(objets)))

    # répétition jusqu'à atteindre la cible ou épuiser les choix.
    while len(inutilises) > 0:
        # conservation uniquement des objets respectant la capacité.
        candidats = [
            indice for indice in inutilises
            if poids + objets[indice]["poids"] <= capacite
        ]
        if not candidats:
            break

        # recherche du ou des meilleurs objets admissibles.
        meilleur = max(scores[indice] for indice in candidats)
        meilleurs = [indice for indice in candidats if scores[indice] == meilleur]
        indice = meilleurs[0]

        # ajout de l'objet et mise à jour du poids et de la valeur.
        selection.append(indice)
        inutilises.remove(indice)
        poids += objets[indice]["poids"]
        valeur += objets[indice]["valeur"]

        # arrêt immédiat dès que la cible est atteinte.
        if valeur >= cible:
            break

    # résultat renvoyé à l'appelant.
    return selection