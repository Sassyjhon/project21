"""
Smart Expense Tracker - Flask Backend
Main application entry point
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask
from flask_cors import CORS
from database import db
from routes.auth import auth_bp
from routes.transactions import transactions_bp
from routes.categories import categories_bp
from routes.budgets import budgets_bp
from routes.reports import reports_bp
from routes.savings import savings_bp

def create_app():
    app = Flask(__name__,
                template_folder=os.path.join(os.path.dirname(__file__), 'frontend', 'templates'),
                static_folder=os.path.join(os.path.dirname(__file__), 'frontend', 'static'))

    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///expense_tracker.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'data', 'uploads')
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(transactions_bp, url_prefix='/api/transactions')
    app.register_blueprint(categories_bp, url_prefix='/api/categories')
    app.register_blueprint(budgets_bp, url_prefix='/api/budgets')
    app.register_blueprint(reports_bp, url_prefix='/api/reports')
    app.register_blueprint(savings_bp, url_prefix='/api/savings')

    # Serve frontend
    from flask import render_template

    @app.route('/')
    @app.route('/<path:path>')
    def serve_frontend(path=''):
        return render_template('index.html')

    # Initialize database
    with app.app_context():
        db.create_all()
        from utils.seed_data import seed_demo_data
        seed_demo_data()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
