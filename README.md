# 🏋️ PDM Musculation — PPL Tracker

Application de suivi d'entraînement pour un programme **Push / Pull / Legs** orienté **prise de masse**, conçu pour un débutant complet (3 séances/semaine, profil longiligne).

## 🚀 Utilisation

Application accessible ici : **https://terroba-l.github.io/PDM-musculation/**

Aucune installation : tout tient dans une seule page HTML, utilisable sur téléphone à la salle. Les données sont sauvegardées localement dans le navigateur (localStorage).

## ✨ Fonctionnalités

- **3 séances détaillées** (Push, Pull, Legs) avec pour chaque exercice : photos des positions de départ et d'arrivée, la technique expliquée, les erreurs à éviter et une charge de départ conseillée pour débutant (à ajuster).
- **Échauffement guidé** en 3 étapes au début de chaque séance.
- **Saisie des charges** série par série, avec rappel automatique des charges de la dernière séance et bouton de préremplissage.
- **📅 Calendrier** : vue mensuelle des séances effectuées (pastilles Push/Pull/Legs), compteur hebdomadaire (objectif 3/3) et mensuel.
- **📈 Progression** : graphique d'évolution de la charge par exercice, statistiques et historique complet.
- **Export / import** des données en JSON pour sauvegarde ou changement d'appareil.

## 📋 Le programme

| Jour | Séance | Focus |
|------|--------|-------|
| Lundi | PUSH | Pectoraux · Épaules · Triceps |
| Mercredi | PULL | Dos · Arrière d'épaules · Biceps |
| Vendredi | LEGS | Quadriceps · Ischios · Fessiers · Mollets |

**Règle de progression (surcharge progressive)** : quand le haut de la fourchette de répétitions est atteint sur toutes les séries → +2,5 kg la séance suivante.

La fiche explicative complète (programme, technique, nutrition, récupération) est disponible dans [`programme_ppl.pdf`](programme_ppl.pdf).

## 🖼 Crédits images

Les photos d'exercices proviennent de [free-exercise-db](https://github.com/yuhonas/free-exercise-db) (domaine public), servies via le CDN jsDelivr.

## 🔧 Activer GitHub Pages

Settings → Pages → Source : branche `main`, dossier `/ (root)` → Save. L'appli est alors servie à l'adresse ci-dessus.
