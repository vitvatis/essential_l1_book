class Book():
    def __init__(self, title: str, author: str, year: int, genre: str):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre

    def __str__(self):
        return f"Назва: {self.title}, Автор: {self.author}, Рік: {self.year}, Жанр: {self.genre}"

    def __repr__(self):
        return f"Book(author='{self.author}', title='{self.title}', year={self.year}, genre='{self.genre}')"

book1 = Book("Стівен Кінг", "Сяйво", 1977, "жахи")
book2 = Book("Ніл Ґейман", "Американські боги", 2001, "фентезі")
book3 = Book("Джордж Р. Р. Мартін", "Гра престолів", 1996, "фентезі")

print(book1)
print(repr(book1))