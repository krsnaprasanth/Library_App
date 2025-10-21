from flask import Flask, render_template, request, redirect, url_for, flash
import models 

app = Flask(__name__)
app.secret_key = 'your_super_secret_key_here'

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/search', methods=['GET']) 
def search_books_route():
    search_query = request.args.get('query', '').strip()
    return redirect(url_for('all_books_route', query=search_query))
   

@app.route('/all_books')
def all_books_route():
    search_query = request.args.get('query', '').strip()
    books = []
    if search_query:
        books = models.search_books_by_title(search_query)
        if not books:
            flash(f"No books found matching '{search_query}'.", 'info')
    else:
        books = models.get_all_books()
        if not books:
            flash('No books currently in the library. Add some!', 'info')

    return render_template('all_books.html', books=books, query=search_query)



@app.route('/add', methods=['GET', 'POST'])
def add_book_route():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        genre = request.form.get('genre', '').strip()
        publication_year_str = request.form.get('publication_year', '').strip()
        publication_year = int(publication_year_str)

        if models.add_book(title, author, genre, publication_year):
            flash(f'Book "{title}" added successfully!', 'success')
            return redirect(url_for('all_books_route'))
        else:
            flash('Error adding book. Please check database connection and try again.', 'error')
            return render_template('add_book.html',
                                   title=title, author=author, genre=genre, publication_year=publication_year_str)
    return render_template('add_book.html')


@app.route('/toggle_status/<int:book_id>')
def toggle_book_status(book_id): # Toggles the status of a book between 'Available' and 'Borrowed'.
    book = models.get_book_by_id(book_id)
    current_status = book['status']
    if current_status == 'Available':
        new_status = 'Borrowed'
        message = f'Book "{book["title"]}" has been borrowed.'
        flash_category = 'info'
    else: # current_status == 'Borrowed'
        new_status = 'Available'
        message = f'Book "{book["title"]}" has been returned.'
        flash_category = 'info'
        

    if models.update_book_status(book_id, new_status):
        flash(message, flash_category)
    else:
        flash('Error updating book status. Please try again.', 'error')

    return redirect(url_for('all_books_route'))


@app.route('/delete/<int:book_id>')
def remove_book_route(book_id):
    book = models.get_book_by_id(book_id)
    if book:
        models.remove_book(book_id)
        flash(f'Book "{book["title"]}" deleted successfully!', 'success')
        return redirect(url_for('all_books_route'))


@app.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book_route(book_id):
    """Handles editing an existing book."""
    book = models.get_book_by_id(book_id)
    if not book:
        flash('Book not found for editing.', 'error')
        return redirect(url_for('all_books_route'))

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        publication_year_str = request.form.get('publication_year', '').strip()
        status = request.form.get('status', '').strip()

        if not title or not author or not publication_year_str or not status:
            flash('All fields are required to update a book.', 'error')
            return render_template('edit_book.html', book=book)

        try:
            publication_year = int(publication_year_str)
            if not (1000 <= publication_year <= 2100):
                flash('Publication year must be a realistic number (e.g., between 1000 and 2100).', 'error')
                return render_template('edit_book.html', book=book)
        except ValueError:
            flash('Publication year must be a valid number.', 'error')
            return render_template('edit_book.html', book=book)

        if status not in ['Available', 'Borrowed']:
            flash('Invalid status. Must be "Available" or "Borrowed".', 'error')
            return render_template('edit_book.html', book=book)

        if models.update_book_details(book_id, title, author, publication_year, status):
            flash(f'Book "{title}" updated successfully!', 'success')
            return redirect(url_for('all_books_route'))
        else:
            flash('Error updating book. Please check database connection and try again.', 'error')
            return render_template('edit_book.html', book=book)

    return render_template('edit_book.html', book=book)


if __name__ == '__main__':
    app.run(debug=True)