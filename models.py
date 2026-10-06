def greet(fx):
    def mfx(*args, **kwargs):
        print(f"Welcome to the {fx.__name__} function!")
        result = fx(*args, **kwargs)
        print(f"Thanks for using the {fx.__name__} function!")
        return result
    return mfx

class Library:
    def __init__(self, name, books):
        self.name = name
        self.books = books
            
    @property
    def no_of_books(self):
        return len(self.books)

    @greet
    def display(self):
        print(f"{self.name} contains this books: \n")
        print(f"                   {self.name}               \n")
        for i,value in enumerate(self.books):
            print(f"{i+1}. {value}")
        print("\n")
        print(f"No of Books: {self.no_of_books}")

    @greet
    def addBook(self, title, author, genre, isbn, publicYear, availability):
        for i in self.books:
            if i.isbn == isbn:
                return False
        else:
            obj = Book(title, author, genre, isbn, publicYear, availability)
            self.books.append(obj)
            return True

    @greet
    def remove(self, book_name):
        for i in self.books:
            if i.title == book_name:
                self.books.remove(i)
                flag = 1
                return flag
        else:
            print("Book doesnt exist in the library!")
            flag = 0
        return flag

    @greet
    def searchLibrary(self, book_name):
        for i in self.books:
            if i.title == book_name:
                print("Book found!")
                return 
        else:
            print("Book not found!")

    def searchSystem(self,book_name):
        for i in self.books:
            if i.title == book_name:
                return True
        else:
            return False
    def to_dict(self):
        lst = []
        for i in self.books:
            result = i.to_dict()
            lst.append(result)
        return{
            "name": self.name,
            "books": lst
        }

class Book:
    def __init__(self, title, author, genre, isbn, publicYear, available):
        self.title = title
        self.author = author
        self.genre = genre
        self.isbn = isbn 
        self.publicYear = publicYear
        self.available = available
    def __str__(self):
        return f"{self.title}, {self.author}, {self.genre}, {self.isbn}, {self.publicYear}, {self.available}"
    def to_dict(self):
        return{
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "isbn": self.isbn,
            "publicYear": self.publicYear,
            "available": self.available
        }

class Member:
    def __init__(self, member_id, name, email, borrowedBooks, borrowingHistory):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowedBooks = borrowedBooks
        self.borrowingHistory = borrowingHistory
    def to_dict(self):
        lst = []
        for i,k in self.borrowedBooks.items():
            result = {
                "book": i.to_dict(),
                "due_date": k.isoformat()
            }
            lst.append(result)
        lst1 = []
        for j in self.borrowingHistory:
            result = j.to_dict()
            lst1.append(result)
        return{
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "borrowedBooks": lst,
            "borrowingHistory": lst1
        }

class BorrowingRecord:
    def __init__(self, book_name, ISBN, borrow_date, due_date, return_date, returned, fine):
        self.book_name = book_name
        self.ISBN = ISBN
        self.borrow_date = borrow_date
        self.due_date = due_date
        self.return_date = return_date
        self.returned = returned
        self.fine = fine
    def __str__(self):
            return f"Book name: {self.book_name}\nISBN: {self.ISBN}\nBorrowing Date: {self.borrow_date}\nDue date: {self.due_date}\nReturn date: {self.return_date}\nReturned Status: {self.returned}\nLate fine: ₹{self.fine}"
    
    def to_dict(self):
        if self.return_date != None:
            result = self.return_date.isoformat()
        else:
            result = None
        return{
            "book_name": self.book_name,
            "ISBN": self.ISBN,
            "borrow_date": self.borrow_date.isoformat(),
            "due_date": self.due_date.isoformat(),
            "return_date": result,
            "returned": self.returned,
            "fine": self.fine
        }