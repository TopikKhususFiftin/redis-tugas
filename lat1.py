from dataclasses import dataclass
from typing import Dict

import redis


@dataclass
class Book:
    title: str
    author: str
    year: int
    genre: str
    isbn: str

    def to_dict(self) -> Dict[str, str]:
        return {
            "title": self.title,
            "author": self.author,
            "year": str(self.year),
            "genre": self.genre,
            "isbn": self.isbn,
        }

    @classmethod
    def from_dict(cls, data: Dict[bytes, bytes]) -> "Book":
        # Redis returns bytes values; decode them to strings.
        decoded = {k.decode(): v.decode() for k, v in data.items()}
        return cls(
            title=decoded.get("title", ""),
            author=decoded.get("author", ""),
            year=int(decoded.get("year", "0")),
            genre=decoded.get("genre", ""),
            isbn=decoded.get("isbn", ""),
        )


REDIS_KEY_BASE = "book"


def main() -> None:
    # 1) Connect to Redis (localhost:6379 by default)
    r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=False)

    # 2) Create the book data you want to store
    books = [
        Book(title="Laskar Pelangi", author="Andrea Hirata", year=2005, genre="Novel", isbn="9789793062792"),
        Book(title="Bumi", author="Tere Liye", year=2014, genre="Fantasi", isbn="9786020332956"),
        Book(title="Negeri 5 Menara", author="Ahmad Fuadi", year=2009, genre="Inspirasi", isbn="9789791227209"),
        Book(title="Dilan 1990", author="Pidi Baiq", year=2014, genre="Romantis", isbn="9786027870864"),
        Book(title="Ayat-Ayat Cinta", author="Habiburrahman El Shirazy", year=2004, genre="Religi", isbn="9789793210605"),
    ]

    # 3) Store each book in Redis (as a hash)
    for idx, book in enumerate(books, start=1):
        key = f"{REDIS_KEY_BASE}:{idx}"
        r.hset(key, mapping=book.to_dict())

    # 4) Read them back from Redis and print
    print("Data Buku dari Redis:")
    for idx in range(1, len(books) + 1):
        key = f"{REDIS_KEY_BASE}:{idx}"
        stored = r.hgetall(key)
        loaded_book = Book.from_dict(stored)

        print(f"\n-- Buku #{idx} --")
        print(f"Judul   : {loaded_book.title}")
        print(f"Penulis : {loaded_book.author}")
        print(f"Tahun   : {loaded_book.year}")
        print(f"Genre   : {loaded_book.genre}")
        print(f"ISBN    : {loaded_book.isbn}")


if __name__ == "__main__":
    main()