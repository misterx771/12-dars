import sqlite3
import os

class Database:
    def __init__(self, path="database/books.db"):
        self.path = path
        d = os.path.dirname(self.path)
        if d and not os.path.exists(d):
            os.makedirs(d, exist_ok=True)
        self.create_tables()

    def connect(self):
        return sqlite3.connect(self.path, check_same_thread=False)

    def create_tables(self):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tg_id INTEGER UNIQUE,
                    lang TEXT DEFAULT 'uz'
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS genres (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name_uz TEXT NOT NULL,
                    name_ru TEXT NOT NULL,
                    name_en TEXT NOT NULL
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    genre_id INTEGER,
                    name_uz TEXT NOT NULL,
                    name_ru TEXT NOT NULL,
                    name_en TEXT NOT NULL,
                    description_uz TEXT,
                    description_ru TEXT,
                    description_en TEXT,
                    price TEXT,
                    photo TEXT,
                    FOREIGN KEY (genre_id) REFERENCES genres(id)
                )
            """)
            con.commit()

    def add_user(self, tg_id, lang='uz'):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("INSERT OR IGNORE INTO users (tg_id, lang) VALUES (?, ?)", (tg_id, lang))
            con.commit()

    def get_user_lang(self, tg_id):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT lang FROM users WHERE tg_id=?", (tg_id,))
            r = cur.fetchone()
            return r[0] if r else None

    def update_language(self, tg_id, lang):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("INSERT OR IGNORE INTO users (tg_id, lang) VALUES (?, ?)", (tg_id, lang))
            cur.execute("UPDATE users SET lang=? WHERE tg_id=?", (lang, tg_id))
            con.commit()

    def add_genre(self, name_uz, name_ru, name_en):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("INSERT INTO genres (name_uz, name_ru, name_en) VALUES (?, ?, ?)",
                       (name_uz, name_ru, name_en))
            con.commit()

    def get_genres(self):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT id, name_uz, name_ru, name_en FROM genres")
            return cur.fetchall()

    def add_book(self, genre_id, name_uz, name_ru, name_en,
                 description_uz, description_ru, description_en, price, photo):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("""INSERT INTO books 
                (genre_id, name_uz, name_ru, name_en, 
                 description_uz, description_ru, description_en, price, photo) 
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (genre_id, name_uz, name_ru, name_en,
                 description_uz, description_ru, description_en, price, photo))
            con.commit()

    def get_books_by_genre(self, genre_id):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT id, name_uz, name_ru, name_en FROM books WHERE genre_id=?", (genre_id,))
            return cur.fetchall()

    def get_book(self, book_id):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("""SELECT 
                b.name_uz, b.name_ru, b.name_en,
                b.description_uz, b.description_ru, b.description_en,
                b.price, b.photo,
                g.name_uz, g.name_ru, g.name_en
                FROM books b JOIN genres g ON b.genre_id = g.id
                WHERE b.id=?""", (book_id,))
            return cur.fetchone()

    def delete_genre(self, genre_id):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("DELETE FROM genres WHERE id=?", (genre_id,))
            con.commit()

    def delete_book(self, book_id):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("DELETE FROM books WHERE id=?", (book_id,))
            con.commit()

    def get_all_books(self):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT id, name_uz, name_ru, name_en FROM books")
            return cur.fetchall()