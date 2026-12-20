# Prévision de fréquentation — anticiper pour piloter un lieu culturel

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com*

---

## Français

### Ce que démontre ce projet

La méthode **DS09 (prévision intégrée au pilotage de la fréquentation, de la charge et de la demande)** du chantier « Science des données × Ingénierie de systèmes » de Syntropie, dans sa phase 1 complète : une référence statistique simple qui prévoit la fréquentation journalière d'un lieu culturel fictif, une évaluation qui respecte la chronologie, des intervalles de prévision, et un tableau de pilotage lisible par une direction des publics.

La série d'exemple couvre deux années générées par un script à graine fixe (saisonnalité hebdomadaire, fermeture du lundi, creux d'août, pointes de vernissage, tendance de croissance) : chacun peut régénérer la même série et retrouver les mêmes chiffres. Sur 56 jours de test en marche avant, la référence — profil par jour de semaine et persistance hebdomadaire — bat nettement ses deux témoins (naïf et moyenne globale) ; les trois MAE sont publiés dans le tableau de pilotage, pour que la confiance accordée aux prévisions se lise dans le tableau lui-même.

### Le service vendable

L'offre **O3 « Prévision, capacité et décision »** du chantier, et le prototype de prévision de fréquentation de sa recherche de marché : déterminer ce que les historiques d'un lieu — billetterie, réservations, production — permettent d'anticiper, et construire l'instrument de pilotage fondé sur ces limites. Une conclusion d'insuffisance des données constitue un résultat recevable du diagnostic : elle précède tout investissement dans un modèle complexe. Ce démonstrateur prolonge, en phase 1 autonome, les propositions adressées aux lieux et réseaux de fréquentation dans les vagues de Syntropie.

### Phasage

- **Phase 1 — Jackson Cardoso Leite + IA (ce démonstrateur).** Audit des historiques, référence statistique simple fonctionnelle, évaluation chronologique contre témoins, intervalles à 80 %, maquette du tableau de pilotage : le diagnostic complet, livrable sur les données du lieu.
- **Phase 2 — Brendon Lucas Pereira da Silva, data scientist senior, dans le cadre d'un service contracté à rémunération garantie.** Ses compétences portent le modèle avancé spécifié dans `phase2/` : **XGBoost** et ingénierie des variables temporelles, **validation chronologique** en rolling origin, intervalles calibrés, suivi d'expériences **MLflow**, exposition **FastAPI**, industrialisation Python/cloud. Son parcours porte exactement ce geste : prévision de consommation quotidienne par télémétrie avec erreur réduite de 4 % à 0,8 %, modèles XGBoost sur séries temporelles industrielles. Son intervention démarre à la signature du contrat de service.

### Architecture

```
prevision-frequentation/
├── generer_donnees.py        # série synthétique reproductible (graine fixe)
├── data/frequentation.csv    # 730 jours du lieu fictif
├── src/prevision/
│   ├── modeles.py            # référence simple, témoins, évaluation en marche avant, horizon
│   └── pilotage.py           # prévisions CSV, évaluation JSON, tableau HTML
├── phase2/
│   ├── SPEC_PHASE2.md        # spécification du modèle avancé et critère de réception
│   └── modele_avance.py      # contrats d'interface de la phase 2
├── run.py                    # évaluation sur 56 jours, puis prévision à 28 jours
├── tests/                    # 5 tests : chronologie, gain contre témoins, horizon, intervalles
└── output/                   # evaluation.json, previsions.csv, pilotage.html
```

### Utilisation

```bash
python generer_donnees.py
python run.py
python -m unittest discover -s tests -v
```

### Licence

MIT — voir `LICENSE`. Série synthétique ; aucune donnée personnelle.
