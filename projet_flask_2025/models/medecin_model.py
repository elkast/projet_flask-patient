from models import get_connection
from datetime import datetime

# Fonctions pour les opérations sur les médecins
def creer_medecin(nom, prenom, email, mot_de_passe, specialite, telephone=None, adresse=None):
    """Créer un nouveau médecin."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO medecins (nom, prenom, email, mot_de_passe, specialite, telephone, adresse)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (nom, prenom, email, mot_de_passe, specialite, telephone, adresse))
            conn.commit()
            return cursor.lastrowid
    except Exception as e:
        conn.rollback()
        return None
    finally:
        conn.close()

def obtenir_medecin_par_id(medecin_id):
    """Obtenir un médecin par son ID."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM medecins WHERE id = %s", (medecin_id,))
            medecin = cursor.fetchone()
            return medecin
    finally:
        conn.close()

def obtenir_medecins():
    """Obtenir tous les médecins."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM medecins ORDER BY nom, prenom")
            medecins = cursor.fetchall()
            return medecins
    finally:
        conn.close()

def mettre_a_jour_medecin(medecin_id, nom, prenom, email, specialite, telephone=None, adresse=None):
    """Mettre à jour les informations d'un médecin."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE medecins
                SET nom=%s, prenom=%s, email=%s, specialite=%s, telephone=%s, adresse=%s, updated_at=NOW()
                WHERE id=%s
            """, (nom, prenom, email, specialite, telephone, adresse, medecin_id))
            conn.commit()
            return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()

def supprimer_medecin(medecin_id):
    """Supprimer un médecin."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM medecins WHERE id=%s", (medecin_id,))
            conn.commit()
            return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()
