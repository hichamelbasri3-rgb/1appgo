# Tâches

P0 bloque la suite, P1 sert la prochaine livraison, P2 désigne une amélioration différable. Lire la fiche correspondant à l’ID transmis. Les règles de passage figurent dans [AGENTS.md](AGENTS.md).

Pour ajouter une fiche, reprendre le format ci-dessous avec un nouvel ID, une priorité, un état, le prochain intervenant, les dépendances séparées par une virgule ou un tiret, un périmètre, des critères numérotés et un relais. Ajouter la référence de PR dès son ouverture.

## T-000 — Vérifier l’initialisation

P0 | EN COURS | ChatGPT | -

Périmètre — Documents racine et dossier `.github`.

- C1 — Les six documents sont lisibles sur main et les liens internes fonctionnent.
- C2 — Le premier workflow sur main termine avec succès et son lien est consigné.

Relais — Publier sans écraser de fichiers, vérifier le résultat GitHub Actions et inscrire la preuve ici.

## T-001 — Définir le premier parcours

P0 | À CADRER | Astra | -

Périmètre — VISION.md et critères métier de T-003.

- C1 — Le porteur du projet confirme la cible, la plateforme et un exemple entrée → action → résultat.
- C2 — Un cas d’échec, les données sensibles éventuelles et les exclusions de la première version sont explicités.

Relais — Recueillir le scénario auprès du porteur du projet et remplacer les questions ouvertes par les décisions.

## T-002 — Choisir l’architecture minimale

P1 | BLOQUÉ | Astra | T-001

Périmètre — ARCHITECTURE.md et préparation de T-003.

- C1 — Deux options sont comparées selon les contraintes confirmées et le choix est justifié.
- C2 — Le flux de données, les erreurs attendues, les composants et la stratégie de test sont décrits.

Relais — À la validation de T-001, cadrer le changement et préciser les fichiers à créer pour T-003.

## T-003 — Réaliser le parcours validé

P1 | BLOQUÉ | ChatGPT | T-000, T-002

Périmètre — Premier parcours uniquement, documentation de démarrage, tests et workflow.

- C1 — Depuis une copie propre, les commandes documentées reproduisent le résultat de T-001.
- C2 — Les scénarios de succès et d’échec sont testés localement et dans GitHub Actions.
- C3 — La PR contient les résultats et le verdict d’Astra sur la version examinée.

Relais — Attendre le périmètre technique de T-002 et les critères métier de T-001 avant de passer à PRÊT.
