from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'votre_cle_secrete_ici'

DATA_FILE = 'taches.json'

def charger_taches():
    """Charge les tâches depuis le fichier JSON"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []

def sauvegarder_taches(taches):
    """Sauvegarde les tâches dans le fichier JSON"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    """Page d'accueil affichant toutes les tâches"""
    taches = charger_taches()
    return render_template('index.html', taches=taches)

@app.route('/ajouter', methods=['GET', 'POST'])
def ajouter_tache():
    """Ajouter une nouvelle tâche"""
    if request.method == 'POST':
        titre = request.form.get('titre', '').strip()
        description = request.form.get('description', '').strip()
        
        if not titre:
            flash('Le titre de la tâche est obligatoire!', 'error')
            return render_template('ajouter.html')
        
        taches = charger_taches()
        
        nouvel_id = max([t.get('id', 0) for t in taches], default=0) + 1
        
        nouvelle_tache = {
            'id': nouvel_id,
            'titre': titre,
            'description': description,
            'terminee': False,
            'date_creation': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        taches.append(nouvelle_tache)
        sauvegarder_taches(taches)
        
        flash('Tâche ajoutée avec succès!', 'success')
        return redirect(url_for('index'))
    
    return render_template('ajouter.html')

@app.route('/supprimer/<int:tache_id>')
def supprimer_tache(tache_id):
    """Supprimer une tâche"""
    taches = charger_taches()
    taches = [t for t in taches if t.get('id') != tache_id]
    sauvegarder_taches(taches)
    
    flash('Tâche supprimée avec succès!', 'success')
    return redirect(url_for('index'))

@app.route('/terminer/<int:tache_id>')
def terminer_tache(tache_id):
    """Marquer une tâche comme terminée ou non terminée"""
    taches = charger_taches()
    
    for tache in taches:
        if tache.get('id') == tache_id:
            tache['terminee'] = not tache.get('terminee', False)
            break
    
    sauvegarder_taches(taches)
    flash('Statut de la tâche mis à jour!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
