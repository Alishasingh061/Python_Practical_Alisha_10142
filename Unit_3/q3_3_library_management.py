# Name: Alisha
# Roll Number: 10142
# Unit: 3
# Question Number: 3.3 - OOP Library Management Capstone

import datetime


class LibraryError(Exception):
    """Raised for any clean library-rule violation."""


class Book:
    def __init__(self, isbn, title, author):
        if not Book.is_valid_isbn(isbn):
            raise LibraryError(f"Invalid ISBN: {isbn}")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def is_valid_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"[{self.isbn}] {self.title} by {self.author} - {status}"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}  # isbn -> issue date
        self.fine_balance = 0.0


class Library:
    loan_days = 14
    fine_per_day = 2.0

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def _log(self, text):
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log.append(f"{stamp} | {text}")

    def add_book(self, book):
        self.catalog[book.isbn] = book
        self._log(f"Book added: {book.title}")

    def add_member(self, member):
        self.members[member.member_id] = member
        self._log(f"Member added: {member.name}")

    def issue(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None:
            raise LibraryError("Member not found.")
        if book is None:
            raise LibraryError("Book not found.")
        if not book.available:
            raise LibraryError(f"'{book.title}' is currently unavailable.")
        if len(member.borrowed) >= Member.MAX_BOOKS:
            raise LibraryError(f"Borrowing limit ({Member.MAX_BOOKS}) reached.")
        if member.fine_balance > 0:
            raise LibraryError(f"Clear pending fine of Rs.{member.fine_balance:.2f} first.")
        book.available = False
        member.borrowed[isbn] = datetime.date.today()
        self._log(f"{member.name} issued '{book.title}' (due in {self.loan_days} days)")

    def return_book(self, member_id, isbn, days_kept):
        member = self.members.get(member_id)
        if member is None or isbn not in member.borrowed:
            raise LibraryError("This member has not borrowed that book.")
        late = max(0, days_kept - self.loan_days)
        fine = late * self.fine_per_day
        member.fine_balance += fine
        del member.borrowed[isbn]
        self.catalog[isbn].available = True
        self._log(f"{member.name} returned '{self.catalog[isbn].title}' (late {late} days, fine Rs.{fine:.2f})")
        return fine

    def search(self, keyword):
        kw = keyword.lower()
        return [b for b in self.catalog.values() if kw in b.title.lower() or kw in b.author.lower()]


lib = Library()
for isbn, title, author in [
    ("9780132350884", "Clean Code", "Robert Martin"),
    ("9780262033848", "Introduction to Algorithms", "Thomas Cormen"),
    ("9781491957660", "Fluent Python", "Luciano Ramalho"),
    ("9780135957059", "The Pragmatic Programmer", "Andrew Hunt"),
    ("0201633612", "Design Patterns", "Erich Gamma"),
]:
    lib.add_book(Book(isbn, title, author))
lib.add_member(Member(1, "Alisha"))
lib.add_member(Member(2, "Riya"))

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Show catalog   2. Search   3. Issue book   4. Return book")
    print("5. Member status  6. Set loan days   7. View log   8. Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            for b in lib.catalog.values():
                print(b)
        elif choice == "2":
            results = lib.search(input("Title/author keyword: "))
            print(*results, sep="\n") if results else print("No matches.")
        elif choice == "3":
            lib.issue(int(input("Member ID: ")), input("ISBN: ").strip())
            print("Book issued successfully.")
        elif choice == "4":
            fine = lib.return_book(int(input("Member ID: ")), input("ISBN: ").strip(),
                                   int(input("Days book was kept: ")))
            print(f"Returned. Fine charged: Rs.{fine:.2f}")
        elif choice == "5":
            m = lib.members.get(int(input("Member ID: ")))
            if m is None:
                raise LibraryError("Member not found.")
            print(f"{m.name}: {len(m.borrowed)} book(s) borrowed, fine Rs.{m.fine_balance:.2f}")
        elif choice == "6":
            Library.set_loan_days(int(input("New default loan days: ")))
            print("Loan days updated to", Library.loan_days)
        elif choice == "7":
            print(*lib.log, sep="\n")
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
    except LibraryError as e:
        print("Error:", e)
    except ValueError:
        print("Error: please enter a valid number.")
