import mysql.connector
from db_config import DB_CONFIG


def get_db_connection():
    """Create and return a new database connection."""
    return mysql.connector.connect(**DB_CONFIG)


def get_all_books():
    """Fetch all books from the database."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Books ORDER BY title")
        books = cursor.fetchall()
        return books
    except mysql.connector.Error as e:
        print(f"[DB ERROR - get_all_books]: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def add_book(title, author, genre, publication_year):
    """Insert a new book into the database."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        query = """
            INSERT INTO Books (title, author, genre, publication_year, status)
            VALUES (%s, %s, %s, %s, 'Available')
        """
        cursor.execute(query, (title, author, genre, publication_year))
        connection.commit()
        return cursor.rowcount > 0
    except mysql.connector.Error as e:
        print(f"[DB ERROR - add_book]: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def get_book_by_id(book_id):
    """Retrieve a book by its ID."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Books WHERE book_id = %s", (book_id,))
        book = cursor.fetchone()
        return book
    except mysql.connector.Error as e:
        print(f"[DB ERROR - get_book_by_id]: {e}")
        return None
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def update_book_status(book_id, new_status):
    """Update the availability status of a book."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("UPDATE Books SET status = %s WHERE book_id = %s", (new_status, book_id))
        connection.commit()
        return cursor.rowcount > 0
    except mysql.connector.Error as e:
        print(f"[DB ERROR - update_book_status]: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def remove_book(book_id):
    """Delete a book by its ID."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("DELETE FROM Books WHERE book_id = %s", (book_id,))
        connection.commit()
        return cursor.rowcount > 0
    except mysql.connector.Error as e:
        print(f"[DB ERROR - remove_book]: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def search_books_by_title(query):
    """Search for books whose titles partially match the query."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        search_pattern = f"%{query}%"
        cursor.execute("SELECT * FROM Books WHERE title LIKE %s ORDER BY title", (search_pattern,))
        books = cursor.fetchall()
        return books
    except mysql.connector.Error as e:
        print(f"[DB ERROR - search_books_by_title]: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def update_book_details(book_id, title, author, publication_year, status):
    """Update an existing book’s details."""
    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE Books 
            SET title = %s, author = %s, publication_year = %s, status = %s
            WHERE book_id = %s
        """, (title, author, publication_year, status, book_id))
        connection.commit()
        return cursor.rowcount > 0
    except mysql.connector.Error as e:
        print(f"[DB ERROR - update_book_details]: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
