#!/usr/bin/env python3
"""Point d'entrée DS09 : évaluation chronologique, puis prévision à 28 jours."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from prevision import modeles, pilotage

JOURS_TEST = 56
HORIZON = 28


def executer(chemin_serie, dossier_sortie):
    os.makedirs(dossier_sortie, exist_ok=True)
    serie = modeles.charger_serie(chemin_serie)
    evaluation = {
        "reference": modeles.evaluer(serie, JOURS_TEST, modeles.prevoir_reference),
        "naif": modeles.evaluer(serie, JOURS_TEST, modeles.prevoir_naif),
        "moyenne_globale": modeles.evaluer(serie, JOURS_TEST, modeles.prevoir_moyenne),
    }
    previsions = modeles.prevoir_horizon(serie, HORIZON, JOURS_TEST)
    pilotage.ecrire_evaluation(evaluation, os.path.join(dossier_sortie, "evaluation.json"))
    pilotage.ecrire_previsions(previsions, os.path.join(dossier_sortie, "previsions.csv"))
    pilotage.ecrire_pilotage_html(serie, previsions, evaluation,
                                   os.path.join(dossier_sortie, "pilotage.html"))
    return {"evaluation": evaluation, "jours_prevus": len(previsions)}


def main():
    ici = os.path.dirname(os.path.abspath(__file__))
    parseur = argparse.ArgumentParser(description="Prévision de fréquentation — Syntropie (DS09)")
    parseur.add_argument("--serie", default=os.path.join(ici, "data", "frequentation.csv"))
    parseur.add_argument("--output-dir", default=os.path.join(ici, "output"))
    args = parseur.parse_args()
    bilan = executer(args.serie, args.output_dir)
    print("Évaluation (MAE, jours de test =", JOURS_TEST, ") :")
    for nom, res in bilan["evaluation"].items():
        print(" -", nom, ":", res["mae"], "visiteurs ; RMSE", res["rmse"])
    print("Prévisions écrites :", bilan["jours_prevus"], "jours")


if __name__ == "__main__":
    main()
