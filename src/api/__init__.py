# Blueprint registration
def register_blueprints(app):
    from .routes import api_bp
    app.register_blueprint(api_bp)
