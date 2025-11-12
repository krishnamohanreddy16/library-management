import sys
from src.book import Book
from src.borrower import Borrower
from src.library import Library
from datetime import datetime

def print_menu():
    menu = """
===== Library Management =====
1. Add Book
2. Update Book
3. Remove Book
4. List/Search Books
5. Add Borrower
6. Update Borrower
7. Remove Borrower
8. Borrow Book
9. Return Book
10. Check Borrower Status
11. Check Overdue Books
12. List All Borrowers
13. Exit
=============================
"""
    print(menu)

def prompt_book_details():
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    isbn = input("ISBN: ").strip()
    genre = input("Genre: ").strip()
    while True:
        qty = input("Quantity (integer): ").strip()
        try:
            qty_int = int(qty)
            if qty_int < 0:
                raise ValueError
            break
        except Exception:
            print("Please enter a non-negative integer for quantity.")
    return title, author, isbn, genre, qty_int

def main():
    lib = Library()
    while True:
        print_menu()
        choice = input("Enter choice number: ").strip()
        try:
            if choice == '1':
                print("Add Book")
                title, author, isbn, genre, qty = prompt_book_details()
                b = Book(title, author, isbn, genre, qty)
                lib.add_book(b)
                print("Book added/updated successfully.")

            elif choice == '2':
                isbn = input("Enter ISBN of book to update: ").strip()
                title = input("New title (leave blank to skip): ").strip() or None
                author = input("New author (leave blank to skip): ").strip() or None
                genre = input("New genre (leave blank to skip): ").strip() or None
                qty = input("New quantity (leave blank to skip): ").strip()
                qty_val = int(qty) if qty != "" else None
                ok = lib.update_book(isbn, title=title, author=author, genre=genre, quantity=qty_val)
                print("Updated." if ok else "Book not found.")

            elif choice == '3':
                isbn = input("Enter ISBN to remove: ").strip()
                ok = lib.remove_book(isbn)
                print("Removed." if ok else "Book not found.")

            elif choice == '4':
                print("Search by (press Enter to skip field)")
                title = input("Title contains: ").strip()
                author = input("Author contains: ").strip()
                genre = input("Genre contains: ").strip()
                results = lib.search_books(title=title, author=author, genre=genre)
                if not results:
                    print("No books found.")
                else:
                    print(f"Found {len(results)} book(s):")
                    for bk in results:
                        print(f"- {bk.title} | {bk.author} | ISBN: {bk.isbn} | Genre: {bk.genre} | Qty: {bk.quantity}")

            elif choice == '5':
                name = input("Borrower name: ").strip()
                contact = input("Contact: ").strip()
                membership_id = input("Membership ID: ").strip()
                try:
                    br = Borrower(name, contact, membership_id)
                    lib.add_borrower(br)
                    print("Borrower added.")
                except ValueError as ve:
                    print("Error:", ve)

            elif choice == '6':
                mid = input("Membership ID to update: ").strip()
                name = input("New name (blank skip): ").strip() or None
                contact = input("New contact (blank skip): ").strip() or None
                ok = lib.update_borrower(mid, name=name, contact=contact)
                print("Updated." if ok else "Borrower not found.")

            elif choice == '7':
                mid = input("Membership ID to remove: ").strip()
                ok = lib.remove_borrower(mid)
                print("Removed." if ok else "Borrower not found.")

            elif choice == '8':
                mid = input("Membership ID: ").strip()
                isbn = input("ISBN to borrow: ").strip()
                try:
                    ok = lib.borrow_book(mid, isbn)
                    if ok:
                        print("Borrow successful.")
                    else:
                        print("Book is not available (0 copies).")
                except ValueError as ve:
                    print("Error:", ve)

            elif choice == '9':
                mid = input("Membership ID: ").strip()
                isbn = input("ISBN to return: ").strip()
                try:
                    ok = lib.return_book(mid, isbn)
                    print("Return processed." if ok else "This borrower did not borrow that ISBN.")
                except ValueError as ve:
                    print("Error:", ve)

            elif choice == '10':
                mid = input("Membership ID: ").strip()
                try:
                    status = lib.get_borrow_status(mid)
                    if not status:
                        print("No borrowed books for this borrower.")
                    else:
                        for s in status:
                            due = s['due_date'].strftime("%Y-%m-%d %H:%M:%S")
                            print(f"- {s['title']} (ISBN: {s['isbn']}), Due: {due}, Overdue: {s['overdue']}")
                except ValueError as ve:
                    print("Error:", ve)

            elif choice == '11':
                overdue = lib.check_overdue_books()
                if not overdue:
                    print("No overdue books.")
                else:
                    print("Overdue books:")
                    for o in overdue:
                        print(f"- Member: {o['membership_id']} ({o['borrower_name']}), {o['title']} (ISBN: {o['isbn']}), Due: {o['due_date'].strftime('%Y-%m-%d %H:%M:%S')}")

            elif choice == '12':
                borrowers = lib.list_all_borrowers()
                if not borrowers:
                    print("No borrowers.")
                else:
                    for br in borrowers:
                        print(f"- {br.name} | ID: {br.membership_id} | Contact: {br.contact}")

            elif choice == '13':
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice; please enter a number from the menu.")
        except Exception as e:
            print("An error occurred:", e)

if __name__ == "__main__":
    main()
