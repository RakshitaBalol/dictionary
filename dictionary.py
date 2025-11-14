

library = {}        # Main dictionary to store all books

# 1. Add a Book

def add_book(book_id, title, author, year, category):
    if book_id in library:
        print("Book ID already exists. Cannot add again.")
    else:
        library[book_id] = {
            "title": title,
            "author": author,
            "year": year,
            "category": category
        }
        print("Book added successfully!")

# 2. Remove a Book

def remove_book(book_id):
    if book_id in library:
        del library[book_id]
        print("Book removed successfully!")
    else:
        print("Book ID not found.")

# 3. Search Book (by title, author, category)

def search_book(key, value):
    print("\nSearch Results:")
    found = False

    for book_id, book_info in library.items():
        if book_info[key].lower() == value.lower():
            print(f"ID: {book_id} → {book_info}")
            found = True

    if not found:
        print("No matching book found.")

# 4. Update Book Info

def update_book(book_id, key, new_value):
    if book_id in library:
        library[book_id][key] = new_value
        print("Book updated successfully!")
    else:
        print("Book ID not found.")

# 5. Generate Report – Show All Books

def show_all_books():
    if not library:
        print("Library is empty.")
    else:
        print("\n----- ALL BOOKS -----")
        for book_id, info in library.items():
            print(f"{book_id}: {info}")

def library_stats():
    total_books = len(library)

    # Counting books by category using dictionary
    category_count = {}

    for book_id, info in library.items():
        cat = info["category"]
        category_count[cat] = category_count.get(cat, 0) + 1

    print("\n----- LIBRARY STATISTICS -----")
    print("Total Books:", total_books)
    print("Books by Category:", category_count)


add_book("B1", "Clean Code", "Robert C. Martin", 2008, "Programming")
add_book("B2", "Harry Potter", "J.K. Rowling", 1997, "Fantasy")
add_book("B3", "Wings of Fire", "A.P.J Abdul Kalam", 1999, "Biography")

show_all_books()

search_book("author", "J.K. Rowling")

update_book("B2", "year", 2001)

remove_book("B3")

library_stats()

show_all_books()
