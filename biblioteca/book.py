class Book:
    def __init__(self, title, author, quantity):
        if quantity < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self.title = title
        self.author = author
        self._quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    def decrease_quantity(self):
        if self._quantity <= 0:
            raise ValueError("Não há mais exemplares disponíveis.")
        self._quantity -= 1

    def increase_quantity(self):
        self._quantity += 1

    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}', quantity={self.quantity})"
