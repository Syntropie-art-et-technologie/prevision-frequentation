# Phase 2 DS09 — modèle avancé de prévision de fréquentation

Spécification du service contracté. La phase 1, livrée dans ce dépôt,
fournit la référence statistique simple, son évaluation chronologique et
le tableau de pilotage : la phase 2 se mesure contre ces chiffres, avec
le même schéma de sortie (`output/previsions.csv`).

## Ce que la phase 2 réalise

1. **Ingénierie des variables temporelles** — calendrier du lieu (fériés,
   vacances scolaires, nocturnes, vernissages), retards 7/14/28 jours,
   moyennes glissantes, écart à la tendance, signaux météo en option.
2. **Modèle XGBoost** entraîné et validé en *rolling origin* : chaque
   fenêtre de test reste strictement postérieure à son apprentissage.
3. **Intervalles de prévision** à 80 % et 95 %, calibrés sur les résidus
   des fenêtres de validation.
4. **Suivi d'expériences MLflow** : paramètres, métriques par fenêtre,
   importance des variables, artefacts versionnés.
5. **Exposition FastAPI** : `POST /prevoir` (horizon, date de départ) et
   `GET /evaluation` renvoient les prévisions et le rapport comparé à la
   référence de la phase 1.
6. **Tableau de pilotage enrichi** : la page de la phase 1 gagne la
   comparaison réalisé / prévu en continu et les alertes d'écart.

## Compétences mobilisées

Brendon Lucas Pereira da Silva, data scientist senior : prévision et
séries temporelles (son terrain historique — prévision de consommation
quotidienne par télémétrie, erreur réduite de 4 % à 0,8 % chez
Supergasbras), XGBoost sur séries temporelles industrielles avec
ingénierie des variables et validation chronologique (Instituto
Atlântico), pipelines MLflow / Docker / FastAPI, industrialisation
Python et cloud. Cadre : service contracté via Syntropie, rémunération
garantie, intervention séquencée après signature ; travail d'ingénierie
distante sur données agrégées, synthétiques ou anonymisées.

## Critère de réception

Le modèle avancé bat la référence de la phase 1 en MAE sur au moins deux
fenêtres de test chronologiques — ou le rapport d'évaluation documente
les conditions où la référence simple reste préférable, et la décision
de pilotage s'appuie sur ce rapport.
