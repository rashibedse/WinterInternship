# routes/search.py
from flask import Blueprint, request, render_template
from models import Post

search_bp = Blueprint('search', __name__)

@search_bp.route('/', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if query:
        posts = Post.query.filter(
            Post.title.contains(query) | Post.content.contains(query)
        ).all()
    else:
        posts = []
    return render_template('search_results.html', posts=posts, query=query)