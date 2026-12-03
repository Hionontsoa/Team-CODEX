<<<<<<< HEAD:README.md
# Sac-A-Dos-ISPM

## Présentation

Projet Python universitaire sur le problème du sac à dos 0-1 avec recherche aléatoire,
tirage uniforme, qualités, Softmax et comparaison expérimentale.

## Objectifs

- Valider une sélection de poids et de valeur.
- Construire des tentatives avec tirage uniforme.
- Mesurer les performances avec un budget reproductible.
- Comparer valeur brute, densité et Softmax.
- Produire des résultats CSV et un graphique réel.

## Problème

Chaque objet possède un poids entier strictement positif et une valeur entière positive
ou nulle. Une solution respecte `poids <= K` et `valeur >= V`, sans sélectionner deux
fois le même objet.

## Architecture

```text
Sac-A-Dos/
├── instances/
├── partie_1/
├── partie_2/
├── partie_3/
├── resultats/
├── main.py
├── requirements.txt
└── README.md
```

## Technologies

- Python 3.11 ou supérieur.
- JSON pour les instances.
- CSV pour les résultats.
- `random` pour les tirages reproductibles.
- Matplotlib pour le graphique.

## Partie 1

`validation.py` vérifie les indices, les doublons, le poids et la valeur.
`tentative.py` construit progressivement un sac à partir des objets encore admissibles.
Chaque tentative repart du sac vide et utilise une graine contrôlée.

## Partie 2

Deux qualités sont disponibles :

- Valeur brute : `q_i = v_i`.
- Densité : `q_i = v_i / w_i`.

La normalisation min-max vaut :

```text
q'_i = (q_i - min(q)) / (max(q) - min(q))
```

Si tous les scores sont égaux, tous sont remplacés par 1.

Pour le Softmax :

```text
m = max(q_j)
a_i = exp((q_i - m) / T)
P_i = a_i / somme(a_j)
```

À température nulle, le choix est uniforme parmi les meilleurs candidats.
À température positive, un seul tirage uniforme parcourt les probabilités cumulées.

## Partie 3
=======
Partie 3 :  
>>>>>>> e9b7839ecf5497664f750eadfb2f974a9b3dca20:RENDU_README.md
-Commande d'exécution :`python main.py`, puis choisir l'option 3
-Instance :compromis_10
-Graines utilisées :`101`, `202`, `303`
-Budget :`300` tentatives par graine 
-Fichiers genérés dans `resultats/` :`resultats_compromis_10.csv` et `courbe_temperature.png`

 Explication du meilleur réglage (T = 0,15)

-Glouton (T = 0) → 0 % : Il prend toujours l'objet **A** en premier car il a la meilleure densité, mais ensuite plus aucun objet ne rentre dans le sac.

-Uniforme → 2,11 % : Comme tous les objets ont la même chance d'être tirés, le hasard tombe presque toujours sur les 7 mauvais objets (D1 à D7).

-Softmax (T = 0,15) → 55,89 % (Meilleur réglage) : Au 1er tour, il laisse assez de hasard pour éviter le piège A et prendre B ou C. Au 2e tour, comme les 7 mauvais objets ont une densité très faible, T = 0,15 les écarte et choisit presque toujours le deuxième bon objet.

Transparence sur l'usage de l'IA

-Outil utilisé :Google Gemini.

-Usage :Nous avons utilisé l'IA pour bien comprendre l'énoncé et les notions du cours (comme la graine aléatoire, la température T et la formule Softmax), vérifier nos calculs faits à la main, et nous aider à écrire et corriger nos programmes Python.

-Principales invites: Nous lui avons demandé d'expliquer chaque partie du sujet avec des mots simples, d'adapter le code pour lire les fichiers JSON du dossier `instances/`, et de simplifier le code Python pour qu'il soit facile à comprendre.

-Ce qui a été repris, modifié ou rejeté : Nous avons rejeté les codes proposés au début qui étaient trop compliqués pour nous, et nous les avons remplacés par du code plus simple que nous comprenions.


## Exécution

```powershell
python main.py
```

Choisissez ensuite une des cinq options du menu. La partie 3 peut être exécutée seule.

## Résultats

[resultats/resultats_compromis_10.csv](Team-CODEX/resultats/resultats_compromis_10.csv)
contient une ligne par stratégie et par graine. Il ne contient que les résultats mesurés.
Le fichier `resultats/courbe_temperature.png` est créé à partir de ce CSV et ne contient
aucune valeur saisie manuellement.

### Résultats mesurés

Les expériences sur `compromis_10.json` donnent les taux globaux suivants :

| Réglage | Taux global |
|---|---:|
| Uniforme | 2.11 % |
| Glouton par densité | 0.00 % |
| Softmax T=0.05 | 37.89 % |
| Softmax T=0.15 | 55.89 % |
| Softmax T=0.30 | 43.33 % |
| Softmax T=0.70 | 13.44 % |
| Softmax T=2 | 4.67 % |

Le meilleur réglage testé est donc `T=0.15`, avec `55.89 %` de succès sur les 900 tentatives
réalisées pour les trois graines. Il améliore le tirage uniforme de `53.78` points de pourcentage.
La température la plus faible n'est pas la meilleure : `T=0.05` obtient `37.89 %`, tandis que
`T=0.15` obtient `55.89 %`.

Le premier choix est important parce qu'il écarte rapidement les objets de faible valeur ou
avant que la capacité soit épuisée. Sur `compromis_10.json`, le premier choix peut être A
(poids 4, valeur 7), B ou C (poids 3, valeur 5), ou un petit objet D (poids 3, valeur 1).
Après un premier objet de poids 3, tous les objets encore admissibles au deuxième tirage
doivent être considérés selon leur poids résiduel : A peut atteindre 7 de valeur, B ou C
peut atteindre 5, et les objets D peuvent aussi rester disponibles. La stratégie doit donc
tenir compte des objets encore non sélectionnés et dont le poids respecte la capacité restante.

## Transparence sur l'utilisation de l'IA

ChatGPT ont été utilisés comme assistants de développement pour structurer
le projet