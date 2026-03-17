from flask import Flask
from models import db
from config import SQLALCHEMY_DATABASE_URI

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-change-in-prod'
    app.config['SQLALCHEMY_DATABASE_URI']= SQLALCHEMY_DATABASE_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    print("✅ Using DB URI:", SQLALCHEMY_DATABASE_URI)
    
    db.init_app(app)

    from routes.home import home_bp
    from routes.posts import posts_bp
    from routes.search import search_bp
    from routes.progress import progress_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(posts_bp, url_prefix='/posts')
    app.register_blueprint(search_bp, url_prefix='/search')    
    app.register_blueprint(progress_bp, url_prefix='/progress')    
    
    with app.app_context():
        db.create_all()

    return app

if __name__== '__main__':
    app= create_app()
    app.run(host='0.0.0.0', port= 5000)
    

