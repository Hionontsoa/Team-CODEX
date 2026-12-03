Partie 3 :  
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
