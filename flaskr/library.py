from flask import Blueprint, render_template, request, redirect, url_for
from flaskr.db import get_db

bp = Blueprint('library', __name__)

@bp.route('/')
def index():
    db = get_db()
    # Alle Bücher aus der Datenbank holen
    books = db.execute('SELECT * FROM book ORDER BY created DESC').fetchall()
    return render_template('library/index.html', books=books)

@bp.route('/add', methods=('GET', 'POST'))
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        
        db = get_db()
        db.execute(
            'INSERT INTO book (title, author) VALUES (?, ?)',
            (title, author)
        )
        db.commit()
        return redirect(url_for('library.index'))

    return render_template('library/add.html')

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    db = get_db()
    db.execute('DELETE FROM book WHERE id = ?', (id,))
    db.commit()
    return redirect(url_for('library.index'))