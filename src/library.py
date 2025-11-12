from datetime import datetime, timedelta
from typing import List, Optional
from .book import Book
from .borrower import Borrower

class Library:
    def __init__(self, borrow_days: int = 14):
        self.books: List[Book] = []
        self.borrowers: List[Borrower] = []
        self.borrow_days = borrow_days

    # ---------- Book operations ----------
    def add_book(self, book: Book):
        # if ISBN exists, increase quantity instead of duplicate
        existing = self.find_book_by_isbn(book.isbn)
        if existing:
            existing.quantity += book.quantity
        else:
            self.books.append(book)

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def search_books(self, title: str = "", author: str = "", genre: str = "") -> List[Book]:
        title, author, genre = title.lower(), author.lower(), genre.lower()
        results = []
        for b in self.books:
            if (not title or title in b.title.lower()) and \
               (not author or author in b.author.lower()) and \
               (not genre or genre in b.genre.lower()):
                results.append(b)
        return results

    def update_book(self, isbn: str, title=None, author=None, genre=None, quantity=None) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b:
            return False
        b.update_details(title=title, author=author, genre=genre)
        if quantity is not None:
            b.update_quantity(int(quantity))
        return True

    def remove_book(self, isbn: str) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b:
            return False
        self.books.remove(b)
        return True

    # ---------- Borrower operations ----------
    def add_borrower(self, borrower: Borrower):
        if self.find_borrower_by_id(borrower.membership_id):
            raise ValueError("Borrower with this membership ID already exists.")
        self.borrowers.append(borrower)

    def find_borrower_by_id(self, membership_id: str) -> Optional[Borrower]:
        for br in self.borrowers:
            if br.membership_id == membership_id:
                return br
        return None

    def update_borrower(self, membership_id: str, name=None, contact=None) -> bool:
        br = self.find_borrower_by_id(membership_id)
        if not br:
            return False
        if name:
            br.name = name
        if contact:
            br.contact = contact
        return True

    def remove_borrower(self, membership_id: str) -> bool:
        br = self.find_borrower_by_id(membership_id)
        if not br:
            return False
        self.borrowers.remove(br)
        return True

    # ---------- Borrowing / Returning ----------
    def borrow_book(self, membership_id: str, isbn: str) -> bool:
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            raise ValueError("Borrower not found.")
        book = self.find_book_by_isbn(isbn)
        if not book:
            raise ValueError("Book not found.")
        if book.quantity <= 0:
            return False  # not available
        if borrower.has_borrowed(isbn):
            raise ValueError("Borrower already has this book borrowed.")
        book.quantity -= 1
        due_date = datetime.now() + timedelta(days=self.borrow_days)
        borrower.add_borrowed_book(isbn, due_date)
        return True

    def return_book(self, membership_id: str, isbn: str) -> bool:
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            raise ValueError("Borrower not found.")
        if not borrower.has_borrowed(isbn):
            return False
        book = self.find_book_by_isbn(isbn)
        if not book:
            # If book was removed from catalog, treat as increasing a missing record
            # but for simplicity, we add it back with quantity 1 and unknown details
            book = Book(title="Unknown", author="Unknown", isbn=isbn, genre="Unknown", quantity=0)
            self.books.append(book)
        book.quantity += 1
        borrower.remove_borrowed_book(isbn)
        return True

    def get_borrow_status(self, membership_id: str):
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            raise ValueError("Borrower not found.")
        status = []
        for isbn, due in borrower.get_borrowed_info():
            book = self.find_book_by_isbn(isbn)
            title = book.title if book else "Unknown"
            overdue = datetime.now() > due
            status.append({
                "isbn": isbn,
                "title": title,
                "due_date": due,
                "overdue": overdue
            })
        return status

    def check_overdue_books(self) -> List[dict]:
        overdue_list = []
        for br in self.borrowers:
            for isbn, due in br.get_borrowed_info():
                if datetime.now() > due:
                    book = self.find_book_by_isbn(isbn)
                    overdue_list.append({
                        "membership_id": br.membership_id,
                        "borrower_name": br.name,
                        "isbn": isbn,
                        "title": book.title if book else "Unknown",
                        "due_date": due
                    })
        return overdue_list

    # ---------- Utility for display ----------
    def list_all_books(self) -> List[Book]:
        return list(self.books)

    def list_all_borrowers(self) -> List[Borrower]:
        return list(self.borrowers)
