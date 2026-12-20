# Le Mystère du Louvre

Jeu d'enquête policière en Python, jouable dans un terminal. Quatre bijoux ont disparu du musée et le détective doit découvrir ce qui s'est passé.

## Lancer le jeu

Depuis la racine du projet, exécuter `python main.py`, puis saisir le nom du détective.

## Fonctionnement actuel (dépôt intermédiaire)

- Chapitre 1 : découverte du vol et présentation des bijoux.
- Chapitre 2 : inspection des vitrines, découverte de l'indice de l'alarme et énigme du code des caméras.
- Chapitre 3 : interrogatoires et recherche du mot-clé du registre de nuit.

Les réponses aux énigmes et les premières interrogations font évoluer le score. Pendant les interrogatoires, taper un code de personnage, `aide` ou `suite`.

La progression est sauvegardée automatiquement à la fin de chaque chapitre. Une sauvegarde peut être reprise au prochain lancement.

## Organisation

- `main.py` : lancement du jeu.
- `jeu.py` : génération de l'affaire et progression.
- `personnages.py`, `enquete.py` : personnages et interrogatoires.
- `indices.py` : gestion des indices et scores de suspicion.
- `mini_jeux.py` : énigmes.
- `utils.py`, `sauvegarde.py` : fichiers, journal et sauvegarde.
- `data/` : données JSON fournies et fichiers générés pendant la partie.
