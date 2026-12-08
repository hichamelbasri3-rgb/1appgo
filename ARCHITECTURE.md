# Architecture et vérification

## État initial

Le dépôt `hichamelbasri3-rgb/1appgo` a été trouvé sans commit. Le socle de collaboration ne contient aucun serveur, client, modèle de données ou service distant. Python sert uniquement aux contrôles du dépôt. Aucun choix de langage applicatif ni de fournisseur d’IA n’est engagé.

## Fonctionnement du dépôt

| Source | Responsabilité |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Rôles, règles Git et passage de relais |
| [VISION.md](VISION.md) et [ROADMAP.md](ROADMAP.md) | Besoin et ordre des livraisons |
| [TASKS.md](TASKS.md) | État, dépendances, critères et prochaine action |
| [Modèle de PR](.github/pull_request_template.md) | Preuves par critère et verdict sur le commit |
| [CHANGELOG.md](CHANGELOG.md) | Évolutions significatives |
| [Workflow](.github/workflows/ci.yml) | Lance les contrôles en lecture seule sur PR vers main, push sur main et demande manuelle |

## Reproduire la CI

Depuis la racine avec Python 3.10 ou supérieur, sans paquet supplémentaire, exécuter les deux commandes suivantes.

```sh
python3 -B .github/check_repo.py
python3 -B -m unittest discover -s .github -p 'test_*.py' -v
```

Le [validateur](.github/check_repo.py) vérifie la présence des documents, leurs liens locaux simples et la cohérence des fiches. Ses [tests](.github/test_check_repo.py) simulent des erreurs sur des copies temporaires. Ces contrôles ne couvrent encore aucun comportement utilisateur. Le workflow ne déploie rien et ne possède aucun secret applicatif.

## Prochaine décision technique

À T-002, consigner ici le scénario validé, les contraintes, les options comparées, le choix et son coût de retour arrière. Décrire le trajet des données, les frontières entre composants, les erreurs, les versions requises et les commandes d’installation, de démarrage et de test. Ajouter les contrôles applicatifs à la CI dès le premier code exécutable. Vérifier qu’une régression volontaire est détectée, puis la retirer avant publication.
