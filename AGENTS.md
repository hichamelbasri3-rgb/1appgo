# App GPT — règles de collaboration

## Reprendre une tâche

1. Vérifier le dépôt, la branche et le dernier commit distant. Lire ce fichier et la fiche demandée dans [TASKS.md](TASKS.md). Sans ID, reprendre d’abord le travail transmis à son rôle, puis la première tâche prête de plus haute priorité dont les dépendances sont satisfaites.
2. Lire uniquement le diff, les fichiers concernés et leurs instructions locales. Consulter [VISION.md](VISION.md) pour le périmètre, [ARCHITECTURE.md](ARCHITECTURE.md) pour les interfaces et commandes, [ROADMAP.md](ROADMAP.md) pour l’ordre des étapes.
3. Vérifier que la fiche et le code concordent. Préserver les modifications existantes. Si la branche a avancé, relire le delta avant toute écriture. Si un choix produit manque, expliquer le blocage précis sur la fiche.

## Répartition et transmission

- **Astra** cadre le besoin, limite les fichiers concernés, explicite les risques et écrit des critères observables. Elle passe la fiche à `PRÊT` pour ChatGPT.
- **ChatGPT classique** prend la fiche sur sa branche, passe à `EN COURS`, implémente le changement minimal et teste chaque critère. Il passe à `À AUDITER` pour Astra en renseignant la PR.
- **Astra** examine le diff et les preuves au dernier commit de la PR. Si un critère échoue, elle indique reproduction, attendu et observé, puis rend la main à ChatGPT en `À CORRIGER`. Sinon elle consigne son avis et le SHA audité. Toute nouvelle modification fonctionnelle impose de revoir le delta.
- **ChatGPT** corrige sur la même branche. Une fois la PR intégrée, le prochain intervenant vérifie la fusion et classe la tâche `TERMINÉ` avec sa référence. Un obstacle réel donne `BLOQUÉ` avec la condition de reprise.

Un seul rédacteur par tâche à la fois. La fiche de la branche active fait foi jusqu’à la fusion. Le modèle de PR sert de compte rendu. Pour changer de conversation, transmettre seulement le dépôt, la branche ou la PR, l’ID et l’action attendue. Si l’accès en écriture manque, fournir un diff et signaler ce qui reste à publier. Aucun relais automatique entre conversations.

## Git et qualité

- Partir de `main` à jour. Créer une branche courte par tâche, par exemple `feat/T-003-parcours`, `fix/T-004-validation` ou `docs/T-001-vision`. Chercher d’abord une PR ouverte pour cet ID. Réutiliser sa branche si elle existe.
- Commits ciblés avec ID. Ouvrir une PR vers `main`, contrôler le diff, les tests et l’audit. Préférer une fusion squash. En cas de régression, annuler par un commit de revert documenté. Ne jamais forcer un push ni écraser un changement concurrent.
- Exécuter les contrôles d’[ARCHITECTURE.md](ARCHITECTURE.md). Distinguer réussite, échec et vérification non exécutée. Ajouter un test de régression pour une correction quand le comportement est automatisable.
- Garder les secrets et données privées hors du dépôt et des journaux. Justifier toute dépendance ajoutée. Mettre à jour uniquement les documents touchés et [CHANGELOG.md](CHANGELOG.md) pour une évolution significative.
