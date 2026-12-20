"""Référence statistique simple et évaluation chronologique (phase 1).

Le modèle de référence combine deux régularités vérifiables d'un lieu
culturel : le profil par jour de semaine (moyenne des huit dernières
semaines pour chaque jour) et la persistance hebdomadaire (la valeur du
même jour, la semaine précédente). Il se compare à deux témoins : la
moyenne globale et le naïf simple (report de la dernière valeur).

L'évaluation respecte la chronologie : l'apprentissage précède toujours
le test, sans aucun mélange. Les performances se lisent contre les
témoins — une prévision vaut par l'écart qu'elle creuse avec eux.
"""
import math
from datetime import date, timedelta


def charger_serie(chemin):
    import csv
    serie = []
    with open(chemin, newline="", encoding="utf-8") as flux:
        for ligne in csv.DictReader(flux):
            serie.append({
                "date": date.fromisoformat(ligne["date"]),
                "visiteurs": int(ligne["visiteurs"]),
                "vernissage": int(ligne["vernissage"]),
                "ferme": int(ligne["ferme"]),
            })
    serie.sort(key=lambda l: l["date"])
    return serie


def decouper_chronologique(serie, jours_test):
    """Sépare apprentissage et test en conservant l'ordre du temps."""
    return serie[:-jours_test], serie[-jours_test:]


def _profil_jour_semaine(historique, jour_cible, semaines=8):
    """Moyenne des valeurs du même jour de semaine sur les semaines récentes."""
    valeurs = [
        h["visiteurs"] for h in historique
        if h["date"].weekday() == jour_cible.weekday()
    ][-semaines:]
    if not valeurs:
        return None
    return sum(valeurs) / len(valeurs)


def prevoir_reference(historique, jour_cible):
    """Prévision de référence : profil hebdomadaire et persistance, à parts égales."""
    profil = _profil_jour_semaine(historique, jour_cible)
    meme_jour = [h for h in historique if h["date"] == jour_cible - timedelta(days=7)]
    persistance = meme_jour[0]["visiteurs"] if meme_jour else None
    if jour_cible.weekday() == 0:
        return 0.0  # fermeture du lundi, règle du lieu
    if profil is not None and persistance is not None:
        return 0.6 * profil + 0.4 * persistance
    if profil is not None:
        return profil
    return float(historique[-1]["visiteurs"])


def prevoir_naif(historique, _jour_cible):
    return float(historique[-1]["visiteurs"])


def prevoir_moyenne(historique, _jour_cible):
    valeurs = [h["visiteurs"] for h in historique if not h["ferme"]]
    return sum(valeurs) / len(valeurs)


def evaluer(serie, jours_test, fonction_prevision):
    """Évalue une fonction de prévision jour après jour, en marche avant."""
    train, test = decouper_chronologique(serie, jours_test)
    historique = list(train)
    erreurs, erreurs_abs = [], []
    for jour in test:
        prevu = fonction_prevision(historique, jour["date"])
        erreur = prevu - jour["visiteurs"]
        erreurs.append(erreur)
        erreurs_abs.append(abs(erreur))
        historique.append(jour)
    mae = sum(erreurs_abs) / len(erreurs_abs)
    rmse = math.sqrt(sum(e * e for e in erreurs) / len(erreurs))
    return {"mae": round(mae, 2), "rmse": round(rmse, 2), "jours_test": jours_test}


def ecart_type_residus(serie, jours_test):
    """Dispersion des résidus de la référence sur la période de test (pour les intervalles)."""
    train, test = decouper_chronologique(serie, jours_test)
    historique = list(train)
    residus = []
    for jour in test:
        residus.append(jour["visiteurs"] - prevoir_reference(historique, jour["date"]))
        historique.append(jour)
    moyenne = sum(residus) / len(residus)
    variance = sum((r - moyenne) ** 2 for r in residus) / len(residus)
    return math.sqrt(variance)


def prevoir_horizon(serie, horizon=28, jours_test=56):
    """Prévisions jour par jour sur l'horizon, avec intervalles à 80 %."""
    sigma = ecart_type_residus(serie, jours_test)
    historique = list(serie)
    dernier = serie[-1]["date"]
    previsions = []
    for pas in range(1, horizon + 1):
        cible = dernier + timedelta(days=pas)
        valeur = prevoir_reference(historique, cible)
        marge = 1.28 * sigma
        previsions.append({
            "date": cible.isoformat(),
            "prevision": round(valeur, 1),
            "borne_basse": round(max(0.0, valeur - marge), 1),
            "borne_haute": round(valeur + marge, 1),
        })
        historique.append({"date": cible, "visiteurs": int(round(valeur)),
                            "vernissage": 0, "ferme": 1 if cible.weekday() == 0 else 0})
    return previsions
