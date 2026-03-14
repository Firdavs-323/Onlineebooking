from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_socketio import SocketIO

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
socketio = SocketIO()

# Login manager configuration
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Iltimos, tizimga kiring.'
login_manager.login_message_category = 'info'