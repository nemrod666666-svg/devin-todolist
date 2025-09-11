# Application Flask de Liste de Tâches

Une application web simple en Python avec Flask qui permet de gérer une liste de tâches (todo list) entièrement en français.

## Fonctionnalités

- ✅ **Ajouter des tâches** : Créer de nouvelles tâches avec titre et description
- ✅ **Afficher les tâches** : Visualiser toutes les tâches avec leur statut
- ✅ **Marquer comme terminé** : Basculer le statut des tâches (terminé/en cours)
- ✅ **Supprimer des tâches** : Supprimer définitivement les tâches
- 🎨 **Interface moderne** : Design responsive avec Bootstrap et CSS personnalisé
- 🇫🇷 **Interface française** : Tous les textes et messages en français

## Installation

1. Cloner le dépôt :
```bash
git clone https://github.com/nemrod666666-svg/devin-todolist.git
cd devin-todolist
```

2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

1. Lancer l'application :
```bash
python app.py
```

2. Ouvrir votre navigateur et aller à : `http://localhost:5000`

3. Commencer à gérer vos tâches !

## Structure du projet

```
devin-todolist/
├── app.py                 # Application Flask principale
├── requirements.txt       # Dépendances Python
├── templates/            # Templates HTML
│   ├── base.html         # Template de base
│   ├── index.html        # Page d'accueil (liste des tâches)
│   └── ajouter.html      # Formulaire d'ajout de tâche
├── static/              # Fichiers statiques
│   └── css/
│       └── style.css    # Styles CSS personnalisés
└── taches.json          # Fichier de données (créé automatiquement)
```

## Technologies utilisées

- **Backend** : Python 3, Flask
- **Frontend** : HTML5, CSS3, Bootstrap 5
- **Stockage** : JSON (fichier local)
- **Icons** : Font Awesome

## Fonctionnement

L'application utilise Flask pour le backend et stocke les données dans un fichier JSON local (`taches.json`). Chaque tâche contient :

- Un identifiant unique
- Un titre (obligatoire)
- Une description (optionnelle)
- Un statut (terminé/en cours)
- Une date de création

## Développement

L'application est configurée en mode debug pour le développement. Pour la production, il est recommandé d'utiliser un serveur WSGI comme Gunicorn.

## Auteur

Créé par Devin AI pour @nemrod666666-svg
