# Vision d’App GPT

## Objectif confirmé

Permettre à Astra de cadrer et d’auditer chaque évolution, puis à ChatGPT classique de la développer et de la corriger. Une nouvelle conversation doit pouvoir reprendre la tâche à partir de son ID et de la branche, sans recopier l’historique.

## Première décision produit

Le dépôt initial est vide. Le nom App GPT ne suffit pas à préciser le public, la plateforme ni l’usage éventuel d’un modèle d’IA. Pour T-001, recueillir auprès du porteur du projet les éléments suivants.

- Qui rencontre quel problème, et dans quel contexte ?
- Quelle action unique doit être possible dans la première version ? Quel résultat montre qu’elle a réussi ?
- Quelles données entrent et sortent ? Quelles contraintes de confidentialité, de coût et de plateforme faut-il respecter ?
- Quel cas d’erreur faut-il traiter dès le début ? Que reporte-t-on explicitement ?

Remplacer ces questions par les choix validés et un exemple concret avant de lancer le développement du parcours.

## Critères de réussite

- Une autre session retrouve le prochain geste sans relire la conversation précédente.
- Chaque critère d’une tâche livrée dispose d’une preuve reproductible.
- Le premier parcours se lance depuis une copie propre et son comportement attendu est testé en intégration continue.
