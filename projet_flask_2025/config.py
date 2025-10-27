import os

SECRET_KEY = os.urandom(24)

# Configuration MariaDB (base de données créée dans phpMyAdmin)
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Modifier selon votre configuration phpMyAdmin
    'password': '',   # Modifier selon votre configuration phpMyAdmin
    'database': 'rdv_m',
    'port': 3306,
    'charset': 'utf8mb4'
}

SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}?charset={DB_CONFIG['charset']}"
SQLALCHEMY_TRACK_MODIFICATIONS = False

