from models import get_connection
from datetime import datetime

# Fonctions pour les opérations sur les rendez-vous
def obtenir_rdv_par_patient_id(patient_id):
    """Obtenir tous les rendez-vous d'un patient spécifique avec les détails du médecin."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT r.*, m.nom as medecin_nom, m.prenom as medecin_prenom, m.specialite
                FROM rendez_vous r
                JOIN medecins m ON r.medecin_id = m.id
                WHERE r.patient_id = %s
                ORDER BY r.date_heure DESC
            """, (patient_id,))
            rendez_vous = cursor.fetchall()
            return rendez_vous
    finally:
        conn.close()

def creer_rdv(date_heure, motif, patient_id, medecin_id, duree=30):
    """Créer un nouveau rendez-vous."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO rendez_vous (patient_id, medecin_id, date_heure, duree, motif, statut)
                VALUES (%s, %s, %s, %s, %s, 'planifie')
            """, (patient_id, medecin_id, date_heure, duree, motif))
            conn.commit()
            return cursor.lastrowid
    except Exception as e:
        conn.rollback()
        return None
    finally:
        conn.close()

def obtenir_rdv_par_id(rdv_id):
    """Obtenir un rendez-vous par son ID."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM rendez_vous WHERE id = %s", (rdv_id,))
            rdv = cursor.fetchone()
            return rdv
    finally:
        conn.close()

def annuler_rdv(rdv_id):
    """Annuler un rendez-vous."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE rendez_vous
                SET statut='annule', updated_at=NOW()
                WHERE id=%s
            """, (rdv_id,))
            conn.commit()
            return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()

def mettre_a_jour_rdv(rdv_id, date_heure=None, motif=None, statut=None, notes=None, duree=None):
    """Mettre à jour un rendez-vous."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            # Construire la requête dynamiquement
            updates = []
            params = []

            if date_heure:
                updates.append("date_heure=%s")
                params.append(date_heure)
            if motif:
                updates.append("motif=%s")
                params.append(motif)
            if statut:
                updates.append("statut=%s")
                params.append(statut)
            if notes:
                updates.append("notes=%s")
                params.append(notes)
            if duree:
                updates.append("duree=%s")
                params.append(duree)

            if updates:
                updates.append("updated_at=NOW()")
                query = f"UPDATE rendez_vous SET {', '.join(updates)} WHERE id=%s"
                params.append(rdv_id)
                cursor.execute(query, params)
                conn.commit()
                return cursor.rowcount > 0
            return False
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()

def supprimer_rdv(rdv_id):
    """Supprimer un rendez-vous."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM rendez_vous WHERE id=%s", (rdv_id,))
            conn.commit()
            return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        return False
    finally:
        conn.close()

def lister_rdv():
    """Obtenir tous les rendez-vous."""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT r.*, p.nom as patient_nom, p.prenom as patient_prenom,
                       m.nom as medecin_nom, m.prenom as medecin_prenom, m.specialite
                FROM rendez_vous r
                JOIN patients p ON r.patient_id = p.id
                JOIN medecins m ON r.medecin_id = m.id
                ORDER BY r.date_heure DESC
            """)
            rdvs = cursor.fetchall()
            return rdvs
    finally:
        conn.close()
