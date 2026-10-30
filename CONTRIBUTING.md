# Conventions de travail — Projet 1 CAMELYON17

Ce fichier décrit comment l'équipe (Anaïs, Juliette, Coumba, Khouloud) travaille sur ce dépôt.
Le suivi des tickets se fait dans le Google Sheet « Suivi projet — CAMELYON17 » (Drive de l'équipe).

## 1. Un ticket = une branche

- Chaque ticket du tableau de suivi (T01 à T51) a sa propre branche.
- Le nom de la branche est celui de la colonne « Nom de la branche » du tableau.
  Exemple : `T10-exploration-volume-classes`
- Personne ne pousse directement sur `main`. Tout passe par une pull request.

## 2. Démarrer un ticket

```bash
git checkout main
git pull
git checkout -b T10-exploration-volume-classes
git push -u origin T10-exploration-volume-classes
```

Puis passer le statut du ticket à « En cours » dans le tableau de suivi.

## 3. Travailler et envoyer son travail

Chaque message de commit commence par l'identifiant du ticket :

```bash
git add <fichiers>
git commit -m "T10 : comptage des patchs par hôpital"
git push
```

## 4. Terminer un ticket

Un ticket est **terminé** uniquement quand les 3 conditions sont remplies :

1. **Pull request fusionnée** : ouvrir une pull request vers `main` sur GitHub, la faire relire et approuver par un autre membre, puis la fusionner.
2. **Section rédigée dans le document commun** (Google Doc « Doc commun — Projet 1 CAMELYON17 » sur le Drive) : la section a pour Titre 1 « Txx — Titre du ticket » et contient l'objectif, ce qui a été fait, les résultats, les choix et justifications, les limites, les sources et l'usage de l'IA.
3. **Call d'environ 5 minutes** : la personne responsable explique son travail aux 3 autres, qui posent leurs questions.

Ensuite, cocher « Section rédigée » et « Call de 5 min fait » dans le tableau, puis passer le statut à « Terminé ».

## 5. Règles importantes

- **Données et poids des modèles** : jamais dans Git (dossier `camelyon_data/`, fichiers `.pt` / `.pth`). Ils restent en local ou sur le Drive.
- **Notebooks** : un notebook par ticket, un seul auteur principal, pour éviter les conflits difficiles à fusionner.
- **Toujours `git pull`** avant de commencer à travailler.
- **Bloquée ?** Passer le ticket en « Bloqué » et prévenir la gestion de projet (Anaïs) le jour même.
- **Transparence** : noter les sources et l'usage de l'IA dans la section du document commun (obligatoire selon le sujet).

## 6. Point d'équipe

10 minutes à chaque séance : ce qui est fait, ce qui est en cours, ce qui bloque. Le compte rendu est noté dans le journal de bord (ticket T04).
