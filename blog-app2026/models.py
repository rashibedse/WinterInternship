from flask_sqlalchemy import SQLAlchemy

db= SQLAlchemy()

class Post (db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title= db.Column(db.String(100), nullable= False)
    content = db.Column(db.Text, nullable= False)
    tags= db.Column(db.String(200))
    word_count = db.Column(db.Integer)
    
    def __repr__(self):
        return f"<Post {self.title}>"