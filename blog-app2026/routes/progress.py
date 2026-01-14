from flask import Blueprint, render_template
from models import db, Post

progress_bp = Blueprint('progress', __name__)
@progress_bp.route('/')
def progress():
    total_posts = Post.query.count()
    total_words = db.session.query(db.func.sum(total_posts.word_count)).scalar() or 0
    avg_words = round(total_words/total_posts, 1) if total_posts else 0

    return render_template('progress.html', total_posts=total_posts, total_words= total_words, avg_words=avg_words)