import os
from datetime import timedelta
from dotenv import load_dotenv
from urllib.parse import quote_plus

# Charge les variables du fichier .env dans l'environnement du système
load_dotenv()

class Config:
    """
    Configuration de base partagée par tous les environnements.
    """

    # Clé secrète de l'application
    SECRET_KEY = os.getenv("SECRET_KEY", "cle_par_defaut_si_non_trouvee")

    # Réconstitution dynamique de l'URL PostgreSQL
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD", ""))
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME")

    SQLALCHEMY_DATABASE_URI = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Configuration JWT
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "cle_jwt_par_defaut_si_non_trouvée")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)


class DevelopmentConfig(Config):
    """
    Configuration pour le developpement local.
    """

    DEBUG = True


class TestingConfig(Config):
    """
    Configuration pour les tests automatisés.
    """

    TESTING = True

    # Base de données temporaire / Séparée pour les tests
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


class ProductionConfig(Config):
    """
    Configuration pour la mise en production.
    """

    DEBUG = False

    # En production, on s'assure que la clé provient STRICTEMENT des variables d'environnement
    SECRET_KEY = os.environ.get("SECRET_KEY")


# Dictionnaire pour basculer facilement d'un environnement à l'autre
config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig
}