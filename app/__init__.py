import os
from flask import Flask, render_template
from config import config
from extensions import db, login_manager

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Ensure upload directory exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(os.path.join(app.root_path, '..', 'instance'), exist_ok=True)

    # Register blueprints
    from app.routes.main_routes import main_bp
    from app.routes.auth_routes import auth_bp
    from app.routes.dashboard_routes import dashboard_bp
    from app.routes.profile_routes import profile_bp
    from app.routes.skill_routes import skill_bp
    from app.routes.request_routes import request_bp
    from app.routes.session_routes import session_bp
    from app.routes.review_routes import review_bp
    from app.routes.notification_routes import notification_bp
    from app.routes.admin_routes import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
    app.register_blueprint(profile_bp, url_prefix='/profile')
    app.register_blueprint(skill_bp, url_prefix='/skills')
    app.register_blueprint(request_bp, url_prefix='/requests')
    app.register_blueprint(session_bp, url_prefix='/sessions')
    app.register_blueprint(review_bp, url_prefix='/reviews')
    app.register_blueprint(notification_bp, url_prefix='/notifications')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # Global context processor
    @app.context_processor
