import sqlite3
from abc import ABC, abstractmethod

# =========================
# DATABASE CONNECTION
# =========================

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER
)
""")

conn.commit()


# =========================
# MODEL CLASS
# =========================

class Book:
    
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


# Inheritance Example
class DigitalBook(Book):

    def __init__(self, title, author, year, filesize):
        super().__init__(title, author, year)
        self.filesize = filesize


# =========================
# INTERFACE
# =========================

class RepositoryInterface(ABC):

    @abstractmethod
    def add_book(self, book):
        pass

    @abstractmethod
    def get_books(self):
        pass


# =========================
# SERVICE CLASS
# =========================

class BookService(RepositoryInterface):

    # CREATE
    def add_book(self, book):

        cursor.execute(
            "INSERT INTO books(title,author,year) VALUES(?,?,?)",
            (book.title, book.author, book.year)
        )

        conn.commit()


    # READ
    def get_books(self):

        cursor.execute("SELECT * FROM books")

        return cursor.fetchall()


    # UPDATE
    def update_book(self, id, title, author, year):

        cursor.execute(
            "UPDATE books SET title=?, author=?, year=? WHERE id=?",
            (title, author, year, id)
        )

        conn.commit()


    # DELETE
    def delete_book(self, id):

        cursor.execute(
            "DELETE FROM books WHERE id=?",
            (id,)
        )

        conn.commit()


# =========================
# PROGRAM FUNCTIONS
# =========================

service = BookService()


def show_books():

    books = service.get_books()   # array/list

    if len(books) == 0:
        print("Data buku masih kosong")
    else:

        for book in books:   # looping

            print("\nID:", book[0])
            print("Judul:", book[1])
            print("Penulis:", book[2])
            print("Tahun:", book[3])
            print("-----------------------")


def add_book():

    title = input("Masukkan judul buku: ")
    author = input("Masukkan penulis: ")
    year = int(input("Masukkan tahun: "))

    book = Book(title, author, year)

    service.add_book(book)

    print("Buku berhasil ditambahkan")


def update_book():

    id = int(input("Masukkan ID buku: "))

    title = input("Judul baru: ")
    author = input("Penulis baru: ")
    year = int(input("Tahun baru: "))

    service.update_book(id, title, author, year)

    print("Data berhasil diupdate")


def delete_book():

    id = int(input("Masukkan ID buku: "))

    service.delete_book(id)

    print("Data berhasil dihapus")


# =========================
# MENU PROGRAM
# =========================

def menu():

    while True:

        print("\n============================")
        print(" SISTEM MANAJEMEN BUKU ")
        print("============================")
        print("1. Tambah Buku")
        print("2. Lihat Buku")
        print("3. Update Buku")
        print("4. Hapus Buku")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        # Percabangan

        if pilihan == "1":

            add_book()

        elif pilihan == "2":

            show_books()

        elif pilihan == "3":

            update_book()

        elif pilihan == "4":

            delete_book()

        elif pilihan == "5":

            print("Program selesai")
            break

        else:

            print("Pilihan tidak tersedia")


# =========================
# RUN PROGRAM
# =========================

menu()