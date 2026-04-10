import os
from flask import Flask
from config import Config
from .extensions import db, login_manager


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(os.path.join(app.config["UPLOAD_FOLDER"], "notes"), exist_ok=True)
    os.makedirs(os.path.join(app.config["UPLOAD_FOLDER"], "resumes"), exist_ok=True)
    os.makedirs(os.path.join(app.config["UPLOAD_FOLDER"], "avatars"), exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from .models import User, CodingPlatform, MCQPlatform, CompanyPrep, PracticeQuestion

    from .auth.routes import auth_bp
    from .main.routes import main_bp
    from .notes.routes import notes_bp
    from .resume.routes import resume_bp
    from .roadmap.routes import roadmap_bp
    from .practice.routes import practice_bp
    from .companies.routes import companies_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(notes_bp)
    app.register_blueprint(resume_bp)
    app.register_blueprint(roadmap_bp)
    app.register_blueprint(practice_bp)
    app.register_blueprint(companies_bp)

    with app.app_context():
        db.create_all()

    return app