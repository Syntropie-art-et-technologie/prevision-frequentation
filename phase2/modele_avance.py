"""Phase 2 — spécification du modèle avancé de prévision (DS09).

Ce module fixe les contrats d'interface que la phase 2 implémente dans le
cadre du service contracté. Il décrit la forme des échanges ; la réalisation
mobilise les compétences de Brendon Lucas Pereira da Silva, data scientist
senior : modélisation XGBoost, ingénierie des variables temporelles,
validation chronologique, intervalles de prévision, suivi d'expériences
MLflow et exposition par API FastAPI.

Contrat de la phase 2 :
- Entrées : historique journalier du lieu (fréquentation, calendrier,
  programmation, météo optionnelle), horizon de prévision.
- Variables : jour de semaine, jour férié, vacances scolaires, saison,
  événements de programmation (vernissages, nocturnes), retards 7/14/28 j,
  moyennes glissantes 7/28 j, écart à la tendance.
- Validation : découpage chronologique glissant (rolling origin), jamais
  de mélange temporel ; comparaison systématique à la référence de la
  phase 1 livrée dans ce dépôt.
- Sorties : prévisions journalières, intervalles à 80 % et 95 %,
  importance des variables, rapport d'évaluation versionné dans MLflow,
  endpoint FastAPI `POST /prevoir` renvoyant le même schéma que
  `output/previsions.csv` de la phase 1.
- Critère de réception : le modèle avancé bat la référence de la phase 1
  en MAE sur au moins deux fenêtres de test chronologiques, ou le rapport
  d'évaluation documente les conditions où la référence reste préférable.
"""


class ModeleAvanceNonImplemente(NotImplementedError):
    """Levée par les points d'entrée de la phase 2 avant sa réalisation."""


def construire_variables(historique, calendrier):
    """Construit la matrice de variables temporelles (voir le contrat ci-dessus).

    historique : liste de dicts {date, visiteurs, vernissage, ferme}.
    calendrier : liste de dicts {date, ferie, vacances_scolaires, evenement}.
    Renvoie une liste de dicts de variables, une par jour cible.
    """
    raise ModeleAvanceNonImplemente(
        "Phase 2 : réalisée par Brendon dans le cadre du service contracté.")


def entrainer_valider(variables, cible, fenetres):
    """Entraîne XGBoost et valide en rolling origin ; journalise dans MLflow.

    Renvoie un dict {mae_par_fenetre, importance_variables, run_mlflow}.
    """
    raise ModeleAvanceNonImplemente(
        "Phase 2 : réalisée par Brendon dans le cadre du service contracté.")


def prevoir(modele, variables_futures):
    """Prévisions et intervalles à 80 % et 95 % pour l'horizon demandé."""
    raise ModeleAvanceNonImplemente(
        "Phase 2 : réalisée par Brendon dans le cadre du service contracté.")
