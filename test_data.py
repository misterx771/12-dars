# test_data.py
from database.db import get_db


def add_test_data():
    conn = get_db()
    cursor = conn.cursor()

    # Janrlar qo'shamiz
    cursor.execute("INSERT INTO genres (name_uz, name_ru, name_en) VALUES (?, ?, ?)",
                   ("Fantastika", "Фантастика", "Fantasy"))
    cursor.execute("INSERT INTO genres (name_uz, name_ru, name_en) VALUES (?, ?, ?)",
                   ("Detektiv", "Детектив", "Detective"))

    # Kitoblar qo'shamiz
    cursor.execute('''INSERT INTO books (genre_id, name_uz, name_ru, name_en, 
                  description_uz, description_ru, description_en, photo) 
                  VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                   (1, "Harry Potter", "Гарри Поттер", "Harry Potter",
                    "Mashhur fantastik roman", "Популярный фантастический роман",
                    "Popular fantasy novel", "harry_potter.jpg"))

    cursor.execute('''INSERT INTO books (genre_id, name_uz, name_ru, name_en, 
                  description_uz, description_ru, description_en, photo) 
                  VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                   (2, "Sherlok Xolms", "Шерлок Холмс", "Sherlock Holmes",
                    "Mashhur detektiv", "Популярный детектив",
                    "Popular detective", "sherlock.jpg"))

    conn.commit()
    conn.close()


if __name__ == '__main__':
    add_test_data()