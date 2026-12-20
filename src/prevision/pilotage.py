"""Tableau de pilotage : la prévision rendue lisible pour décider.

Le tableau présente, pour chaque jour de l'horizon : la prévision, son
intervalle à 80 %, et le repère du même jour de la semaine précédente.
La page HTML autonome reprend les indicateurs d'évaluation de la phase 1
(MAE de la référence contre ses deux témoins) pour que la confiance
accordée au tableau se lise dans le tableau lui-même.
"""
import csv
import html
import json
import os


def ecrire_previsions(previsions, chemin):
    with open(chemin, "w", newline="", encoding="utf-8") as flux:
        ecr = csv.DictWriter(flux, fieldnames=["date", "prevision", "borne_basse", "borne_haute"])
        ecr.writeheader()
        ecr.writerows(previsions)
    return chemin


def ecrire_evaluation(evaluation, chemin):
    with open(chemin, "w", encoding="utf-8") as flux:
        json.dump(evaluation, flux, ensure_ascii=False, indent=2)
    return chemin


def ecrire_pilotage_html(serie, previsions, evaluation, chemin):
    recentes = serie[-28:]
    max_val = max([l["visiteurs"] for l in recentes] + [p["borne_haute"] for p in previsions] + [1])
    def barre(valeur, couleur):
        largeur = max(1.0, 100.0 * valeur / max_val)
        return '<div style="background:{};height:10px;width:{:.1f}%"></div>'.format(couleur, largeur)
    lignes = []
    for l in recentes:
        lignes.append("<tr><td>{}</td><td>{}</td><td>{}</td></tr>".format(
            l["date"].isoformat(), l["visiteurs"], barre(l["visiteurs"], "#9db4d0")))
    for p in previsions:
        lignes.append("<tr><td>{}</td><td><strong>{:.0f}</strong> ({} – {})</td><td>{}</td></tr>".format(
            p["date"], p["prevision"], int(p["borne_basse"]), int(p["borne_haute"]),
            barre(p["prevision"], "#0b3d91")))
    page = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>Pilotage de la fréquentation — démonstrateur DS09</title>
<style>body{{font-family:Georgia,serif;margin:2rem auto;max-width:60rem;color:#14213d}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #9db4d0;padding:.3rem .5rem;text-align:left}}
h1,h2{{color:#0b3d91}}</style></head><body>
<h1>Pilotage de la fréquentation — lieu culturel fictif</h1>
<p>Évaluation sur {jours} jours de test, en marche avant : référence statistique
MAE {mae_ref} visiteurs ; naïf MAE {mae_naif} ; moyenne globale MAE {mae_moy}.
La phase 2 (modèle avancé, spécifiée dans le dépôt) se mesure contre ces chiffres.</p>
<h2>28 derniers jours observés, puis 28 jours de prévision (intervalle à 80 %)</h2>
<table><tr><th>Date</th><th>Visiteurs / prévision</th><th>Niveau</th></tr>
{lignes}</table>
<p>Syntropie — démonstrateur de la méthode DS09. Série synthétique reproductible (graine fixe).</p>
</body></html>""".format(
        jours=evaluation["reference"]["jours_test"],
        mae_ref=evaluation["reference"]["mae"],
        mae_naif=evaluation["naif"]["mae"],
        mae_moy=evaluation["moyenne_globale"]["mae"],
        lignes="\n".join(lignes))
    with open(chemin, "w", encoding="utf-8") as flux:
        flux.write(page)
    return chemin
