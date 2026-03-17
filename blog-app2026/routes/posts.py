from flask import Blueprint, render_template, request, redirect, url_for
from models import db, Post

posts_bp = Blueprint('posts', __name__)

@posts_bp.route('/new', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        tags = request.form.get('tags', '')
        word_count = len(content.split())

        post = Post(title = title, content= content, tags= tags, word_count= word_count)
        db.session.add(post)
        db.session.commit()
        return redirect('/')
    return render_template('post_form.html')