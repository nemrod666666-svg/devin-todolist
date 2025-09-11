from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Liste globale des tâches (pour test, en mémoire)
taches = []

@app.route('/')
def index():
    return render_template('index.html', taches=taches)

@app.route('/ajouter', methods=['POST'])
def ajouter():
    tache = request.form.get('tache')
    if tache:
        taches.append(tache)
    return redirect(url_for('index'))

@app.route('/supprimer/<int:index>')
def supprimer(index):
    if 0 <= index < len(taches):
        taches.pop(index)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

