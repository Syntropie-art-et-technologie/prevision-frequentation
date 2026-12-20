#!/usr/bin/env python3
"""Génère la série synthétique de fréquentation du lieu fictif.

Deux années de fréquentation journalière d'un centre d'art fictif :
saisonnalité hebdomadaire (samedi fort, lundi fermé), saisonnalité
annuelle (creux d'août, pics de printemps), tendance de croissance,
pointes les jours de vernissage, bruit quotidien. Graine fixe :
la série est reproductible à l'identique.
"""
import csv
import math
import os
import random
from datetime import date, timedelta

GRAINE = 20270214
DEBUT = date(2025, 1, 1)
JOURS = 730


def generer():
    rng = random.Random(GRAINE)
    lignes = []
    for i in range(JOURS):
        jour = DEBUT + timedelta(days=i)
        jsem = jour.weekday()  # lundi = 0
        if jsem == 0:
            base = 0.0  # fermeture du lundi
        else:
            base = {1: 210, 2: 240, 3: 265, 4: 320, 5: 520, 6: 410}[jsem]
        saison = 1.0 + 0.22 * math.sin(2 * math.pi * (jour.timetuple().tm_yday - 100) / 365.0)
        if jour.month == 8:
            saison *= 0.72
        tendance = 1.0 + 0.00035 * i
        vernissage = (i % 61 == 40) and jsem != 0
        valeur = base * saison * tendance
        if vernissage:
            valeur *= 1.85
        valeur += rng.gauss(0, 22)
        visiteurs = max(0, int(round(valeur))) if jsem != 0 else 0
        lignes.append({
            "date": jour.isoformat(),
            "visiteurs": visiteurs,
            "vernissage": 1 if vernissage else 0,
            "ferme": 1 if jsem == 0 else 0,
        })
    return lignes


def main():
    ici = os.path.dirname(os.path.abspath(__file__))
    chemin = os.path.join(ici, "data", "frequentation.csv")
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    lignes = generer()
    with open(chemin, "w", newline="", encoding="utf-8") as flux:
        ecr = csv.DictWriter(flux, fieldnames=["date", "visiteurs", "vernissage", "ferme"])
        ecr.writeheader()
        ecr.writerows(lignes)
    print("serie ecrite :", chemin, "-", len(lignes), "jours")


if __name__ == "__main__":
    main()
