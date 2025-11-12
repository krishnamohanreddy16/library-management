class Book:
    def __init__(self, title: str, author: str, isbn: str, genre: str, quantity: int):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.quantity = max(0, int(quantity))

    def is_available(self) -> bool:
        return self.quantity > 0

    def update_quantity(self, new_quantity: int):
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = int(new_quantity)

    def update_details(self, title=None, author=None, genre=None):
        if title:
            self.title = title
        if author:
            self.author = author
        if genre:
            self.genre = genre

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r}, isbn={self.isbn!r}, genre={self.genre!r}, quantity={self.quantity})"
