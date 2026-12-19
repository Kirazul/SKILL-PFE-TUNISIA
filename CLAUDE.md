# Instructions pour les agents IA (Codex, Cursor, Gemini, Claude, Copilot, opencode, Antigravity, Windsurf…)

Ce dépôt est un **skill** : il permet de rédiger, reprendre, corriger et vérifier les rapports de PFE / stage /
mémoire des **299 établissements tunisiens** (publics et privés), en LaTeX, au format exact de chaque école.

**Dès qu'un utilisateur parle de rapport de PFE, de stage, de mémoire, de page de garde ou de soutenance :**
1. Lis et suis `skills/pfe-tunisie/SKILL.md` (c'est la procédure complète). Toutes les commandes s'exécutent
   depuis la racine de ce dépôt : `python skills/pfe-tunisie/scripts/pfe.py <commande>`.
2. Premier lancement : `python skills/pfe-tunisie/scripts/pfe.py doctor` ; s'il manque quelque chose :
   `python skills/pfe-tunisie/scripts/pfe.py outils` (installe Tectonic + biber pour Windows, macOS, Linux).
3. Pose à l'étudiant les questions de l'étape 1 de SKILL.md (école, niveau, spécialité, titre, noms…), écris
   `projet.json`, puis `pfe.py init projet.json <dossier>` → `pfe.py build <dossier>` → `pfe.py apercu <dossier> 1`
   et regarde l'image de la page de garde avant de continuer.
4. Le rapport généré se compile aussi sur Overleaf (Compilateur : XeLaTeX).

Règles non négociables : ne jamais inventer un chiffre, un nom, une référence ou une information sur l'entreprise ;
respecter le modèle officiel de l'école quand l'étudiant le fournit ; passer `pfe.py verifier` avant de dire
« terminé ».

Pour installer le skill dans les dossiers de skills des agents : `python install.py`.
