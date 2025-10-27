from models import get_connection
from datetime import datetime

# Fonctions pour les opérations sur les patients
def obtenir_patient_par_email(email):
    """Obtenir un patient par son adresse email."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM patients WHERE email = %s", (email,))
            patient = cursor.fetchone()
            return patient
    finally:
        conn.close()

def obtenir_patient_par_id(patient_id):
    """Obtenir un patient par son ID."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM patients WHERE id = %s", (patient_id,))
            patient = cursor.fetchone()
            return patient
    finally:
        conn.close()

def creer_patient(nom, prenom, email, mot_de_passe, date_naissance, telephone=None):
    """Créer un nouveau patient."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO patients (nom, prenom, email, mot_de_passe, date_naissance, telephone)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (nom, prenom, email, mot_de_passe, date_naissance, telephone))
            conn.commit()
            return cursor.lastrowid
    except Exception as e:
        conn.rollback()
        return None
    finally:
        conn.close()

def mettre_a_jour_patient(patient_id, nom, prenom, email, date_naissance, telephone=None):
    """Mettre à jour les informations d'un patient existant."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE patients
                SET nom=%s, prenom=%s, email=%s, date_naissance=%s, telephone=%s, updated_at=NOW()
                WHERE id=%s
            """, (nom, prenom, email, date_naissance, telephone, patient_id))
            conn.commit()
            return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()

def supprimer_patient(patient_id):
    """Supprimer un patient."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM patients WHERE id=%s", (patient_id,))
            conn.commit()
            return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()

def lister_patients():
    """Obtenir tous les patients."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM patients ORDER BY nom, prenom")
            patients = cursor.fetchall()
            return patients
    finally:
        conn.close()
