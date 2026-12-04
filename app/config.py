import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config(object):
    """Base Config Object"""
    DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY', 'Ahnf8_InND$yujE63-1')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', "sqlite:///app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False # This avoids Flask-SQLAlchemy’s unnecessary event-tracking overhead.
    CARS_FOLDER = './uploads/cars'
    USERS_FOLDER = './uploads/users'

class DevelopmentConfig(Config):
    """Development Config that extends the Base Config Object"""
    DEVELOPMENT = True
    DEBUG = True

class ProductionConfig(Config):
    """Production Config that extends the Base Config Object"""
    DEBUG = False
