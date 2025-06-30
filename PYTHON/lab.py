import sqlite3

# Connect to the SQLite database (create if not exists)
conn = sqlite3.connect('library.db')
c = conn.cursor()

# Create the table if not exists
c.execute('''CREATE TABLE IF NOT EXISTS books
             (id INTEGER PRIMARY KEY, title TEXT, author TEXT, year INTEGER)''')

# Insert some sample data into the table
c.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", ('Book 1', 'Author 1', 2000))
c.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", ('Book 2', 'Author 2', 2005))
c.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", ('Book 3', 'Author 3', 2010))
conn.commit()

# Display all records in the table
def display_books():
    c.execute("SELECT * FROM books")
    books = c.fetchall()
    if not books:
        print("No books found.")
    else:
        print("Books in the database:")
        for book in books:
            print("ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Year:", book[3])
            print()

# Delete a record from the table by ID
def delete_book(book_id):
    c.execute("DELETE FROM books WHERE id=?", (book_id,))
    conn.commit()
    print("Book with ID", book_id, "deleted successfully.")

# Display all books
display_books()

# Example usage: Delete a book by ID
book_id_to_delete = input("Enter the ID of the book to delete: ")
delete_book(book_id_to_delete)

# Display all books after deletion
display_books()

# Close the database connection
conn.close()
