import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    """Database model mapped explicitly to the SQLite 'users' table."""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(50), default='Member')


def init_db():
    """Create the 'users' table and seed sample records if empty."""
    with app.app_context():
        db.create_all()
        if User.query.count() == 0:
            sample_users = [
                User(name='Sanika Ajankar', email='sanika@example.com', role='Admin'),
                User(name='Aarav Sharma', email='aarav@example.com', role='Developer'),
                User(name='Priya Patel', email='priya@example.com', role='Designer'),
            ]
            db.session.add_all(sample_users)
            db.session.commit()


init_db()


@app.route('/')
@app.route('/users')
def list_users():
    """Query all records from the SQLite 'users' table and render them on a web page."""
    try:
        users = User.query.order_by(User.id.asc()).all()
        return render_template('users.html', users=users, error=None), 200
    except SQLAlchemyError:
        return render_template('users.html', users=[], error="Failed to load users from database."), 500


if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG', '0') == '1')
