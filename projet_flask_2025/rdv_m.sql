-- Base de données complète pour le système de gestion des rendez-vous médicaux
-- Projet Flask 2025 - rdv_m
-- Compatible avec MySQL/MariaDB

-- Création de la base de données
CREATE DATABASE IF NOT EXISTS rdv_m CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE rdv_m;

-- Table des patients
CREATE TABLE IF NOT EXISTS patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    mot_de_passe VARCHAR(255) NOT NULL,
    date_naissance DATE NOT NULL,
    telephone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table des médecins
CREATE TABLE IF NOT EXISTS medecins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    mot_de_passe VARCHAR(255) NOT NULL,
    specialite VARCHAR(100) NOT NULL,
    telephone VARCHAR(20),
    adresse VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table des rendez-vous
CREATE TABLE IF NOT EXISTS rendez_vous (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    medecin_id INT NOT NULL,
    date_heure DATETIME NOT NULL,
    duree INT DEFAULT 30 COMMENT 'durée en minutes',
    motif VARCHAR(500),
    statut ENUM('planifie', 'confirme', 'annule', 'termine') DEFAULT 'planifie',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    -- Contraintes de clés étrangères
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (medecin_id) REFERENCES medecins(id) ON DELETE CASCADE,

    -- Index pour optimiser les performances
    INDEX idx_patient_date (patient_id, date_heure),
    INDEX idx_medecin_date (medecin_id, date_heure),
    INDEX idx_date_heure (date_heure),
    INDEX idx_statut (statut)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insertion de données d'exemple pour les médecins
INSERT INTO medecins (nom, prenom, email, mot_de_passe, specialite, telephone, adresse) VALUES
('Kouassi', 'Koffi', 'koffi.kouassi@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', 'Cardiologie', '01-23-45-67-89', '123 Rue de la Santé, Paris'),
('Traoré', 'Marie', 'marie.traore@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', 'Dermatologie', '01-23-45-67-90', '456 Avenue des Spécialistes, Lyon'),
('Koné', 'Pierre', 'pierre.kone@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', 'Ophtalmologie', '01-23-45-67-91', '789 Boulevard Médical, Marseille'),
('Ouattara', 'Sophie', 'sophie.ouattara@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', 'Pédiatrie', '01-23-45-67-92', '321 Place de la Médecine, Toulouse'),
('Yao', 'Luc', 'luc.yao@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', 'Orthopédie', '01-23-45-67-93', '654 Rue des Chirurgiens, Nice');

-- Insertion de données d'exemple pour les patients
INSERT INTO patients (nom, prenom, email, mot_de_passe, date_naissance, telephone) VALUES
('Leroy', 'Alice', 'alice.leroy@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', '1990-05-15', '06-12-34-56-78'),
('Simon', 'Bruno', 'bruno.simon@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', '1985-08-22', '06-12-34-56-79'),
('Michel', 'Claire', 'claire.michel@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', '1992-03-10', '06-12-34-56-80'),
('Lefebvre', 'David', 'david.lefebvre@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', '1988-11-30', '06-12-34-56-81'),
('Garcia', 'Emma', 'emma.garcia@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPjlpK0tUo0W', '1995-07-18', '06-12-34-56-82');

-- Insertion de données d'exemple pour les rendez-vous
INSERT INTO rendez_vous (patient_id, medecin_id, date_heure, duree, motif, statut, notes) VALUES
(1, 1, '2025-01-15 09:00:00', 30, 'Consultation cardiologique de routine', 'planifie', 'Premier rendez-vous'),
(2, 2, '2025-01-16 10:30:00', 45, 'Problème de peau', 'confirme', 'Rash cutané persistant'),
(3, 3, '2025-01-17 14:00:00', 30, 'Contrôle de la vue', 'planifie', 'Maux de tête fréquents'),
(4, 4, '2025-01-18 11:15:00', 30, 'Vaccination enfant', 'planifie', 'Vaccin DTP'),
(5, 5, '2025-01-19 15:45:00', 60, 'Douleur au genou', 'annule', 'Annulé par le patient'),
(1, 2, '2025-01-20 08:30:00', 30, 'Suivi dermatologique', 'termine', 'Amélioration constatée'),
(2, 1, '2025-01-21 13:00:00', 30, 'Échographie cardiaque', 'planifie', 'Préparation à l\'examen'),
(3, 4, '2025-01-22 16:30:00', 30, 'Consultation pédiatrique', 'confirme', 'Contrôle de croissance'),
(4, 3, '2025-01-23 09:45:00', 30, 'Problème de vision', 'planifie', 'Vision trouble'),
(5, 1, '2025-01-24 12:00:00', 45, 'Consultation spécialisée', 'planifie', 'Douleurs thoraciques');

-- Création d'utilisateurs pour l'administration (optionnel)
-- CREATE USER 'rdv_user'@'localhost' IDENTIFIED BY 'secure_password';
-- GRANT ALL PRIVILEGES ON rdv_m.* TO 'rdv_user'@'localhost';
-- FLUSH PRIVILEGES;

-- Requêtes utiles pour les statistiques et rapports
-- Nombre total de patients
-- SELECT COUNT(*) as total_patients FROM patients;

-- Nombre total de médecins
-- SELECT COUNT(*) as total_medecins FROM medecins;

-- Nombre de rendez-vous par statut
-- SELECT statut, COUNT(*) as nombre FROM rendez_vous GROUP BY statut;

-- Rendez-vous du jour
-- SELECT r.id, p.prenom, p.nom, m.prenom as medecin_prenom, m.nom as medecin_nom, r.date_heure, r.motif
-- FROM rendez_vous r
-- JOIN patients p ON r.patient_id = p.id
-- JOIN medecins m ON r.medecin_id = m.id
-- WHERE DATE(r.date_heure) = CURDATE()
-- ORDER BY r.date_heure;

-- Patients avec le plus de rendez-vous
-- SELECT p.prenom, p.nom, COUNT(r.id) as nombre_rdv
-- FROM patients p
-- LEFT JOIN rendez_vous r ON p.id = r.patient_id
-- GROUP BY p.id, p.prenom, p.nom
-- ORDER BY nombre_rdv DESC;

-- Requêtes pour mettre à jour les noms des médecins existants à l'ivoirienne
-- UPDATE medecins SET nom='Kouassi', prenom='Koffi', email='koffi.kouassi@email.com' WHERE id=1;
-- UPDATE medecins SET nom='Traoré', prenom='Marie', email='marie.traore@email.com' WHERE id=2;
-- UPDATE medecins SET nom='Koné', prenom='Pierre', email='pierre.kone@email.com' WHERE id=3;
-- UPDATE medecins SET nom='Ouattara', prenom='Sophie', email='sophie.ouattara@email.com' WHERE id=4;
-- UPDATE medecins SET nom='Yao', prenom='Luc', email='luc.yao@email.com' WHERE id=5;
