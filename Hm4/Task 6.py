import sqlite3
from contextlib import closing


def prepare_database(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    seat TEXT PRIMARY KEY,
                    name TEXT NOT NULL
                )
            """)

            con.execute("DELETE FROM tickets")

            con.execute(
                "INSERT INTO tickets (seat, name) VALUES (?, ?)",
                ("A1", "Капитан")
            )


def book_trip(db_path, bookings):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            for seat, name in bookings:
                con.execute(
                    "INSERT INTO tickets (seat, name) VALUES (?, ?)",
                    (seat, name)
                )


def show_tickets(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            cursor = con.execute(
                "SELECT seat, name FROM tickets ORDER BY seat"
            )

            for seat, name in cursor.fetchall():
                print(seat, name)


prepare_database("ship.db")

try:
    book_trip("ship.db", [("A2", "Кот"), ("A3", "Робот")])
    print("Бронирование успешно")
except sqlite3.IntegrityError:
    print("Ошибка бронирования")

show_tickets("ship.db")


prepare_database("ship.db")

try:
    book_trip("ship.db", [("A2", "Кот"), ("A1", "Пират")])
    print("Бронирование успешно")
except sqlite3.IntegrityError:
    print("Ошибка: место уже занято")

show_tickets("ship.db")