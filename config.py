import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    FLASK_DEBUG = os.environ.get('FLASK_DEBUG') or 0
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(32).hex()
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'app/uploads')
    TESTING = 0
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME') or 'admin'
    PASSWORD_HASH = os.environ.get('PASSWORD_HASH') or ''
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
    f"sqlite:///{os.path.join(basedir, 'app.db')}"
    
    SQLALCHEMY_ENGINE_OPTIONS = {
    "pool_recycle": 280,
    "pool_pre_ping": True,
    }
    RAW_CSV_FOLDER = os.path.join(basedir,'app/datasets/raw')
    PROCESSED_CSV_FOLDER = os.path.join(basedir,'app/datasets/processed')
