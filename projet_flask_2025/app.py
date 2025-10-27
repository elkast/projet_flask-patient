from flask import Flask, render_template, request, redirect, url_for, flash, session
from models.patient_model import obtenir_patient_par_email, obtenir_patient_par_id, creer_patient, mettre_a_jour_patient
from models.medecin_model import obtenir_medecins
from models.rdv_model import obtenir_rdv_par_patient_id, creer_rdv, obtenir_rdv_par_id, annuler_rdv
from config import SECRET_KEY
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)

# Configuration simple
app.config['SECRET_KEY'] = SECRET_KEY

# Routes principales
@app.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html')

# Routes patients
@app.route('/patient/inscription', methods=['GET', 'POST'])
def inscription_patient():
    """Inscription d'un patient"""
    if request.method == 'POST':
        nom = request.form['nom']
        prenom = request.form['prenom']
        email = request.form['email']
        mot_de_passe = request.form['mot_de_passe']
        date_naissance = request.form['date_naissance']
        telephone = request.form['telephone']

        mot_de_passe_hash = generate_password_hash(mot_de_passe, method='pbkdf2:sha256')

        if obtenir_patient_par_email(email):
            flash('Cet email est déjà enregistré.', 'danger')
            return redirect(url_for('inscription_patient'))

        patient_id = creer_patient(nom, prenom, email, mot_de_passe_hash, date_naissance, telephone)
        if patient_id:
            flash('Inscription réussie! Vous pouvez maintenant vous connecter.', 'success')
            return redirect(url_for('connexion_patient'))
        else:
            flash('Une erreur est survenue lors de l\'inscription.', 'danger')

    return render_template('patient/inscription.html')

@app.route('/patient/connexion', methods=['GET', 'POST'])
def connexion_patient():
    """Connexion d'un patient"""
    if request.method == 'POST':
        email = request.form['email']
        mot_de_passe = request.form['mot_de_passe']

        patient = obtenir_patient_par_email(email)

        if patient and check_password_hash(patient['mot_de_passe'], mot_de_passe):
            session['patient_id'] = patient['id']
            flash('Connexion réussie!', 'success')
            return redirect(url_for('dashboard_patient'))
        else:
            flash('Email ou mot de passe incorrect.', 'danger')

    return render_template('patient/connexion.html')

@app.route('/patient/dashboard')
def dashboard_patient():
    """Tableau de bord du patient"""
    if 'patient_id' not in session:
        flash('Veuillez vous connecter pour accéder à votre tableau de bord.', 'warning')
        return redirect(url_for('connexion_patient'))

    patient = obtenir_patient_par_id(session['patient_id'])
    rendez_vous = obtenir_rdv_par_patient_id(session["patient_id"])

    return render_template('patient/dashboard.html', patient=patient, rendez_vous=rendez_vous)

@app.route('/patient/profil', methods=['GET', 'POST'])
def profil_patient():
    """Profil du patient"""
    if 'patient_id' not in session:
        return redirect(url_for('connexion_patient'))

    patient = obtenir_patient_par_id(session['patient_id'])

    if request.method == 'POST':
        nom = request.form['nom']
        prenom = request.form['prenom']
        email = request.form['email']
        date_naissance = request.form['date_naissance']
        telephone = request.form['telephone']

        if mettre_a_jour_patient(session['patient_id'], nom, prenom, email, date_naissance, telephone):
            flash('Profil mis à jour avec succès!', 'success')
        else:
            flash('Une erreur est survenue lors de la mise à jour du profil.', 'danger')
        return redirect(url_for('profil_patient'))

    return render_template('patient/profil.html', patient=patient)

@app.route('/patient/deconnexion')
def deconnexion_patient():
    """Déconnexion du patient"""
    session.pop('patient_id', None)
    flash('Vous avez été déconnecté.', 'info')
    return redirect(url_for('index'))

# Routes rendez-vous
@app.route('/rdv/nouveau', methods=['GET', 'POST'])
def nouveau_rdv():
    """Créer un nouveau rendez-vous"""
    if 'patient_id' not in session:
        return redirect(url_for('connexion_patient'))

    medecins = obtenir_medecins()

    if request.method == 'POST':
        date_heure_str = request.form['date_heure']
        motif = request.form['motif']
        medecin_id = request.form['medecin_id']
        patient_id = session['patient_id']

        try:
            date_heure = datetime.strptime(date_heure_str, '%Y-%m-%dT%H:%M')
        except ValueError:
            flash('Format de date et heure invalide.', 'danger')
            return redirect(url_for('nouveau_rdv'))

        if creer_rdv(date_heure, motif, patient_id, medecin_id):
            flash('Rendez-vous pris avec succès!', 'success')
            return redirect(url_for('dashboard_patient'))
        else:
            flash('Une erreur est survenue lors de la prise de rendez-vous.', 'danger')

    return render_template('rdv/nouveau.html', medecins=medecins)

@app.route('/rdv/liste')
def liste_rdv():
    """Liste des rendez-vous du patient"""
    if 'patient_id' not in session:
        return redirect(url_for('connexion_patient'))

    rendez_vous = obtenir_rdv_par_patient_id(session['patient_id'])
    return render_template('rdv/liste.html', rendez_vous=rendez_vous)

@app.route('/rdv/details/<int:rdv_id>')
def details_rdv(rdv_id):
    """Détails d'un rendez-vous"""
    if 'patient_id' not in session:
        return redirect(url_for('connexion_patient'))

    rdv = obtenir_rdv_par_id(rdv_id)

    if not rdv or rdv['patient_id'] != session['patient_id']:
        flash('Rendez-vous introuvable ou vous n\'avez pas les permissions nécessaires.', 'danger')
        return redirect(url_for('liste_rdv'))

    return render_template('rdv/details.html', rdv=rdv)

@app.route('/rdv/annuler/<int:rdv_id>', methods=['POST'])
def annuler_rdv_route(rdv_id):
    """Annuler un rendez-vous"""
    if 'patient_id' not in session:
        return redirect(url_for('connexion_patient'))

    rdv = obtenir_rdv_par_id(rdv_id)

    if not rdv or rdv['patient_id'] != session['patient_id']:
        flash('Rendez-vous introuvable ou vous n\'avez pas les permissions nécessaires.', 'danger')
        return redirect(url_for('liste_rdv'))

    if request.method == 'POST':
        if annuler_rdv(rdv_id):
            flash('Rendez-vous annulé avec succès.', 'success')
        else:
            flash('Une erreur est survenue lors de l\'annulation du rendez-vous.', 'danger')

    return redirect(url_for('liste_rdv'))

# Routes médecins
@app.route('/medecins')
def liste_medecins():
    """Afficher la liste de tous les médecins"""
    from models.medecin_model import obtenir_medecins
    medecins = obtenir_medecins()
    return render_template('medecins/liste.html', medecins=medecins)

@app.route('/medecins/<int:medecin_id>')
def details_medecin(medecin_id):
    """Afficher les détails d'un médecin spécifique"""
    from models.medecin_model import obtenir_medecin_par_id
    medecin = obtenir_medecin_par_id(medecin_id)
    if not medecin:
        flash('Médecin introuvable.', 'danger')
        return redirect(url_for('liste_medecins'))

    return render_template('medecins/details.html', medecin=medecin)

if __name__ == '__main__':
    app.run(debug=True)
