
from flask import Flask

from config import Config
from app.extensions import db, migrate, login_manager, csrf
from app.models import Organisation, User, Person, Membership
from app.routes.auth import auth


def create_app(test_config=None):

    app = Flask(__name__)

    # Load the default application configuration
    app.config.from_object(Config)

    # Override defaults when test configuration is provided
    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    # Register authentication routes
    app.register_blueprint(auth)

    # Reload logged-in users from their session ID
    @login_manager.user_loader
    def load_user(user_id):
        try:
            return db.session.get(User, int(user_id))
        except (ValueError, TypeError):
            return None

    @app.route("/")
    def home():
        return """
        <h1>FairAttend</h1>
        <p>Workforce and Institutional Management Platform</p>
        <p>Application is running successfully.</p>
        """

    return app
