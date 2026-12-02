"""Sélection pondérée Softmax."""

import math
import random


# ----------------------------------------------------------------------
# Calcul des probabilités Softmax
# Personnalisation possible : température et formule numérique.
# ----------------------------------------------------------------------
def calculer_probabilites(qualites, temperature):
    """Calcule les probabilités Softmax de manière numériquement stable."""
    # Bloc 1 : validation de la température et de la liste.
    if temperature < 0: 
        raise ValueError("La température ne peut pas être négative.")
    if not qualites:
        return []

    # Bloc 2 : comportement glouton à température nulle.
    if temperature == 0:
        # Bloc 3 : stabilisation exponentielle par soustraction du maximum.
        maximum = max(qualites)
        meilleurs = [indice for indice, score in enumerate(qualites) if score == maximum]
        return meilleurs

    maximum = max(qualites)
    poids = [math.exp((score - maximum) / temperature) for score in qualites]
    total = sum(poids)
    # Bloc 4 : normalisation des poids en probabilités.
    return [poids_ / total for poids_ in poids]


# ----------------------------------------------------------------------
# Sélection d'un objet candidat
# Personnalisation possible : tirage, candidats ou comportement T=0.
# ----------------------------------------------------------------------
def selectionner_objet(qualites, temperature, generateur=None, candidats=None):
    """Sélectionne un objet par glouton ou proportionnellement au Softmax."""
    # validation de la température.
    if temperature < 0:
        raise ValueError("La température ne peut pas être négative.")

    # définition des candidats lorsque la liste est omise.
    if candidats is None:
        candidats = list(range(len(qualites)))
    if not candidats:
        return None

    # initialisation du générateur pseudo-aléatoire.
    generateur = generateur if generateur is not None else random.Random()
    scores_candidats = [qualites[indice] for indice in candidats]

    # sélection uniforme entre les meilleurs candidats à T=0.
    if temperature == 0:
        maximum = max(scores_candidats)
        meilleurs = [
            indice for indice in candidats
            if qualites[indice] == maximum
        ]
        return generateur.choice(meilleurs)

    # stabilisation des exponentielles pour T>0.
    maximum = max(scores_candidats)
    poids = [
        math.exp((qualites[indice] - maximum) / temperature)
        for indice in candidats
    ]
    total = sum(poids)
    probabilites = [poids_ / total for poids_ in poids]

    # un seul tirage uniforme dans [0,1[.
    u = generateur.random()
    cumul = 0.0

    # parcours strictement cumulatif des probabilités.
    for position, probabilite in enumerate(probabilites):
        cumul += probabilite
        if cumul > u:
            return candidats[position]
    return candidats[-1]