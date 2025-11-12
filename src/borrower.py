from typing import List, Tuple
from datetime import datetime

class Borrower:
    def __init__(self, name: str, contact: str, membership_id: str):
        self.name = name
        self.contact = contact
        self.membership_id = membership_id
        # borrowed_books will contain tuples: (isbn, due_date (datetime))
        self.borrowed_books: List[Tuple[str, datetime]] = []

    def update_contact(self, new_contact: str):
        self.contact = new_contact

    def add_borrowed_book(self, isbn: str, due_date: datetime):
        self.borrowed_books.append((isbn, due_date))

    def remove_borrowed_book(self, isbn: str):
        self.borrowed_books = [t for t in self.borrowed_books if t[0] != isbn]

    def has_borrowed(self, isbn: str) -> bool:
        return any(isbn == t[0] for t in self.borrowed_books)

    def get_borrowed_info(self):
        return list(self.borrowed_books)

    def __repr__(self):
        return f"Borrower(name={self.name!r}, contact={self.contact!r}, membership_id={self.membership_id!r})"
