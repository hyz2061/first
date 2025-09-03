from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager



DEBUG = True

db = SQLAlchemy()
login_manager = LoginManager()