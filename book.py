class Book:
    def __init__(self, title: str, author: str, year: int, genre: str):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.reviews = []

    def __str__(self):
        inf = f"Назва: {self.title}, Автор: {self.author}, Рік: {self.year}, Жанр: {self.genre}\n"
        if self.reviews:
            inf += "Відгуки:\n"
            for review in self.reviews:
                inf += f"{review}"
        return inf


    def __repr__(self):
        return f"Book(author='{self.author}', title='{self.title}', year={self.year}, genre='{self.genre}')"

    def add_review(self, review: "Review"):
        self.reviews.append(review)


class Review:
    def __init__(self, reviewer: str, rewiew: str, score: int):
        self.reviewer = reviewer
        self.rewiew = rewiew
        self.score = score

    def __str__(self):
        return (f"{self.reviewer}\n"
                f"{self.rewiew}\n"
                f"Оцінка: {self.score}\n")


book1 = Book("Стівен Кінг", "Сяйво", 1977, "жахи")
book2 = Book("Ніл Ґейман", "Американські боги", 2001, "фентезі")
book3 = Book("Джордж Р. Р. Мартін", "Гра престолів", 1996, "фентезі")

book1.add_review(Review("Vitaliy", "Крута книга", 5))
print(book1)
print(repr(book1))