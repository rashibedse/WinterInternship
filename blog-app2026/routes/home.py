from flask import Blueprint, render_template
from models import db, Post

home_bp = Blueprint('home', __name__)

@home_bp.route('/')
def index():
    posts= Post.query.order_by(Post.id.desc()).all()
    return render_template('index.html', posts= posts)
