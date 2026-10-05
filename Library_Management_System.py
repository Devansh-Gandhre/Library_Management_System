from datetime import date, timedelta
import json as j
import logging
import sys

logging.basicConfig(
    filename = "Course/Projects/Library_Management_System/library.log",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Library Management System started")
print("\n")
print(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~WELCOME TO LIBRARY MANAGEMENT SYSTEM~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print(f"Todays Date: {date.today()}")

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
'''
This hardcoded data acts as seed data for the first run.
If the JSON files do not exist, FileNotFoundError is handled
and this initial data is saved into the JSON files.
'''
member1 = Member(1001, "TestUser_01", "testuser01@example.com", {}, [])
member2 = Member(1002, "TestUser_02", "testuser02@example.com", {}, [])
member3 = Member(1003, "TestUser_03", "testuser03@example.com", {}, [])
member4 = Member(1004, "TestUser_04", "testuser04@example.com", {}, [])
member5 = Member(1005, "TestUser_05", "testuser05@example.com", {}, [])
member6 = Member(1006, "TestUser_06", "testuser06@example.com", {}, [])
member7 = Member(1007, "TestUser_07", "testuser07@example.com", {}, [])
member8 = Member(1008, "TestUser_08", "testuser08@example.com", {}, [])
member9 = Member(1009, "TestUser_09", "testuser09@example.com", {}, [])
member10 = Member(1010, "TestUser_10", "testuser10@example.com", {}, [])


book1 = Book("Atomic Habits", "James Clear", "Self-help", "9780735211292", 2018, True)
book2 = Book("The Psychology of Money", "Morgan Housel", "Finance", "9780857197689", 2020, True)
book3 = Book("Deep Work", "Cal Newport", "Productivity", "9781455586691", 2016, True)
book4 = Book("The Alchemist", "Paulo Coelho", "Fiction", "9780062315007", 2014, True)
book5 = Book("Rich Dad Poor Dad", "Robert T. Kiyosaki", "Personal Finance", "9780446691262", 1997, True)

book6 = Book("Harry Potter", "J.K. Rowling", "Fantasy", "9781408855652", 1997, True)
book7 = Book("The Hobbit", "J.R.R. Tolkien", "Fantasy", "9780547928227", 1937, True)
book8 = Book("1984", "George Orwell", "Dystopian", "9780451524935", 1949, True)
book9 = Book("The Great Gatsby", "F. Scott Fitzgerald", "Classic", "9780743273565", 1925, True)
book10 = Book("To Kill a Mockingbird", "Harper Lee", "Classic", "9780061120084", 1960, True)
book11 = Book("Atomic Habits", "James Clear", "Self-help", "9780735211292", 2018, True)

book12 = Book("Ikigai", "Héctor García & Francesc Miralles", "Self-help", "9780143130727", 2016, True)
book13 = Book("Think and Grow Rich", "Napoleon Hill", "Self-help", "9781585424337", 1937, True)
book14 = Book("The 7 Habits of Highly Effective People", "Stephen R. Covey", "Self-help", "9781982137274", 1989, True)
book15 = Book("Can't Hurt Me", "David Goggins", "Memoir", "9781544512280", 2018, True)
book16 = Book("The Subtle Art of Not Giving a F*ck", "Mark Manson", "Self-help", "9780062457714", 2016, True)

book17 = Book("The Power of Now", "Eckhart Tolle", "Spirituality", "9781577314806", 1997, True)
book18 = Book("Sapiens", "Yuval Noah Harari", "History", "9780062316097", 2011, True)
book19 = Book("Educated", "Tara Westover", "Memoir", "9780399590504", 2018, True)
book20 = Book("The Kite Runner", "Khaled Hosseini", "Historical Fiction", "9781594631931", 2003, True)
book21 = Book("The Book Thief", "Markus Zusak", "Historical Fiction", "9780375842207", 2005, True)
book22 = Book("Atomic Habits", "James Clear", "Self-help", "9780735211292", 2018, True)

book23 = Book("Meditations", "Marcus Aurelius", "Philosophy", "9780140449334", 180, True)
book24 = Book("Man's Search for Meaning", "Viktor E. Frankl", "Psychology", "9780807014295", 1946, True)
book25 = Book("The Stranger", "Albert Camus", "Philosophical Fiction", "9780679720201", 1942, True)
book26 = Book("Animal Farm", "George Orwell", "Political Satire", "9780451526342", 1945, True)
book27 = Book("Pride and Prejudice", "Jane Austen", "Classic Romance", "9780141439518", 1813, True)

library1 = Library("Library1",[book1, book2, book3, book4, book5])

library2 = Library("Library2", [book6, book7, book8, book9, book10, book11])

library3 = Library("Library3", [book12, book13, book14, book15, book16])

library4 = Library("Library4", [book17, book18, book19, book20, book21, book22])

library5 = Library("Library5", [book23, book24, book25, book26, book27])

system_data = {
    "library1" : library1,
    "library2" : library2,
    "library3" : library3,
    "library4" : library4,
    "library5" : library5
}

member_data = {
    1001: member1,
    1002: member2,
    1003: member3,
    1004: member4,
    1005: member5,
    1006: member6,
    1007: member7,
    1008: member8,
    1009: member9,
    1010: member10
}

def save(system_data, member_data):
    try:
        system_dict = {}
        member_dict ={}
        for lib,obj in system_data.items():
            converted = obj.to_dict()
            system_dict[lib] = converted

        for memb, obj in member_data.items():
            member_conversion = obj.to_dict()
            member_dict[memb] = member_conversion

        with open('Course/Projects/Library_Management_System/library_data.json','w') as file:
            j.dump(system_dict, file, indent=4)

        with open('Course/Projects/Library_Management_System/member_data.json','w') as f:
            j.dump(member_dict, f, indent=4)
    except Exception as e:
        logging.error(f"Error occur while saving - {e}")
        sys.exit()
    else:
        logging.info("Save was successful")

def load_library_data():
    with open('Course/Projects/Library_Management_System/library_data.json','r') as file:
        rebuild_dict = {}
        data_lib = j.load(file)
        for a,b in data_lib.items():
            mylst = []
            books = b["books"]
            for book_data in books:
                book = Book(**book_data)
                mylst.append(book)
            rebuild_dict[a] = Library(b["name"], mylst)
    return rebuild_dict        

def load_member_data(system_data):
    with open('Course/Projects/Library_Management_System/member_data.json', 'r') as file:
        rebuild_member = {}
        data_memb = j.load(file)
        for a, b in data_memb.items():
            mydict = {}
            mylistx = []
            borrowed = b["borrowedBooks"]
            history = b["borrowingHistory"]
            for borrow in borrowed:
                flag6 = False # Checks if the system_data book matches to json converted book
                borr = borrow["book"]
                for i in system_data.values():
                    for book in i.books:
                        if book.isbn == borr["isbn"]:
                            d = book
                            mydict[d] = date.fromisoformat(borrow["due_date"])
                            flag6 = True
                            break
                if flag6 == False:
                    print("ISBN was not found!")
                        
            for histo in history:
                histo["borrow_date"] = date.fromisoformat(histo["borrow_date"])
                histo["due_date"] = date.fromisoformat(histo["due_date"])
                if histo["return_date"] != None:
                    histo["return_date"] = date.fromisoformat(histo["return_date"])
                hist = BorrowingRecord(**histo)
                mylistx.append(hist)
            rebuild_member[int(a)] = Member(b["member_id"], b["name"], b["email"], mydict, mylistx)
    return rebuild_member

try:
    loaded_system_data = load_library_data()
    loaded_member_data = load_member_data(loaded_system_data)
except Exception as e:
    if isinstance(e,FileNotFoundError):
        save(system_data, member_data)
        logging.info("JSON files not found. Creating initial library data.")
    elif isinstance(e, j.JSONDecodeError):
        logging.error(f"JSON files have been corrupted: {e}")
        sys.exit(f"Exiting program (Reason: Corrupted JSON data - {e})")
    else:
        logging.error(f"Exiting Program - Error occurred {e}")
        sys.exit()
else:
    system_data = loaded_system_data
    member_data = loaded_member_data
    logging.info("JSON files were loaded properly")

def total_books(system_data):
    count = 0
    for i in system_data.values():
        count += len(i.books)
    return count

def available_books(system_data):
    count = 0
    for i in system_data.values():
        for j in i.books:
            if j.available:
                count += 1
    return count

def borrowed_books(system_data):
    count = 0
    for i in system_data.values():
        for j in i.books:
            if j.available == False:
                count += 1
    return count

def total_members(member_data):
    return len(member_data)

def overdue_books(member_data):
    count = 0
    for i in member_data.values():
        for j in i.borrowedBooks.values():
            if  j < date.today():
                count += 1
    return count

def most_borrowed(member_data):
    flag6 = False # Checks if borrowing history contains data
    myresult = {}
    resu = {}
    counts = {}
    highest = 0
    for i in member_data.values():
        for j in i.borrowingHistory:
                flag6 = True
                if j.ISBN not in counts:
                    counts[j.ISBN] = 1
                else:
                    temp = counts[j.ISBN]
                    counts[j.ISBN] = temp + 1
    if flag6 == False:
        print("No records found!")
    for a,b in counts.items():
        if b > highest:
            highest = b
    for a, b in counts.items():
        if b == highest:
            myresult[a] = b
    for j,k in myresult.items():
        for a in system_data.values():
            for x in a.books:
                if j == x.isbn:
                    resu[x.title] = k
    if flag6 == True:
        for p,q in resu.items():
            print(f"- {p} - {q}")
        return resu
        
def most_popular_genre(system_data, member_data):
    flag7 = False # Checks if borrowing history contains data
    counts = {}
    res = {}
    highest = 0
    for i in member_data.values():
        for j in i.borrowingHistory:
                flag8 = False # Check if corresponding book found
                flag7 = True
                for k in system_data.values():
                    for d in k.books:
                        if j.ISBN == d.isbn:
                            if d.genre not in res:
                                res[d.genre] = 1
                               
                            else:
                                temp = res[d.genre] 
                                res[d.genre] = temp + 1
                            flag8 = True
                            break
                    if flag8 == True:
                        break
    if flag7 == False:
        print("No records found!")
    for a,b in res.items():
        if b > highest:
            highest = b
    for a, b in res.items():
        if b == highest:
            counts[a] = b
    if flag7 == True:
        for p,q in counts.items():
            print(f"- {p} - {q}")
        return counts

def total_libraries(system_data):
    return len(system_data)

def statistics(system_data, member_data):
    print(f"========== LIBRARY STATISTICS ==========")
    print("\n")
    print("Libraries         :",total_libraries(system_data))
    print("Total Books       :",total_books(system_data))
    print("Available Books   :",available_books(system_data))
    print("Borrowed Books    :",borrowed_books(system_data))
    print("Total Members     :",total_members(member_data))
    print("Overdue Books     :",overdue_books(member_data))
    print("\n")
    print("Most Borrowed: ")
    most_borrowed(member_data)
    print("\n")
    print("Most popular genre: ")
    most_popular_genre(system_data, member_data)

while True:
    try:   
        user_choice = input("\nEnter your operation: libraries/createLibrary/delete/rename/add/remove/searchLib/searchSystem/display/count/createMember/listMembers/searchMember/deleteMember/borrowBook/returnBook/viewBorrowingHistory/viewMemberHistory/LibraryStatistics/exit: \n")
        match user_choice.lower():
            case 'librarystatistics':
                statistics(system_data, member_data)
                logging.info("User ran system statistics")
            case 'viewmemberhistory':
                history_input = int(input("Enter the member ID: "))
                if history_input in member_data:
                    if member_data[history_input].borrowingHistory != []:
                        for g in member_data[history_input].borrowingHistory:
                            print(g)
                            print("\n")
                    else:
                        print("No borrowing records found!")
                else:
                    print("Member doesn't exist!")
            case 'viewborrowinghistory':
                flag5 = False # Checks if record is present
                for h in member_data.values():
                    if h.borrowingHistory != []:
                        for m in h.borrowingHistory:
                            flag5 = True
                            print(m)
                            print("\n")
                if flag5 == False:
                    print("No borrowing records found!")
                    
            case 'returnbook':
                return_input = int(input("Enter the member ID: "))
                book_return = input("Enter the book name: ")
                if return_input in member_data:
                    for i in member_data[return_input].borrowedBooks:
                        if i.title == book_return:
                            i.available = True
                            print("Book returned Successfully!")
                            logging.info(f"Book '{book_return}' returned successfully by member {member_data[return_input].name}")
                            for record in member_data[return_input].borrowingHistory:
                                if record.ISBN == i.isbn and record.returned == False:
                                    record.return_date = date.today()
                                    record.returned = True
                                    late_days = (record.return_date - record.due_date).days
                                    if late_days > 0:
                                        record.fine = 10 * late_days
                                    else:
                                        record.fine = 0
                            member_data[return_input].borrowedBooks.pop(i)
                            save(system_data, member_data)
                            break
                    else:
                        print("This book was not borrowed by this member")
                        logging.warning(f"Return attempt failed: Book '{book_return}' has not been borrowed by member {member_data[return_input].name}")
                else:
                    print("Member doesn't exist!")
            case 'borrowbook':
                found = False # Checks if a book was successfully found for borrowing
                flag2 = False # Checks book availability
                flag3 = False # Checks whether the member ID is correct
                flag4 = False # Checks if member already has the book
                borrow_input = int(input("Enter the member ID: "))
                book_input = input("Enter the book name: ")
                borrow_days = int(input("Enter number of days for borrowing: "))
                if borrow_input in member_data:
                    flag3 = True
                for i in system_data.keys():
                    if system_data[i].searchSystem(book_input):
                       for book in system_data[i].books:
                            if flag3 == True:
                                if book in member_data[borrow_input].borrowedBooks and book.title == book_input:
                                    print("The member has already borrowed this book!")
                                    flag4 = True
                                    break
                            if book_input == book.title and book.available == False:
                                flag2 = True
                            if book.available == True and flag4 == False:
                                if book_input == book.title:
                                    if borrow_input in member_data:
                                        book.available = False
                                        found = True
                                        break
                    if flag4 == True:
                        break
                    if found == True:
                        break
                              
                if found == True:
                    borrow_date = date.today()
                    due_date = borrow_date + timedelta(days = borrow_days)
                    member_data[borrow_input].borrowedBooks[book] = due_date 
                    record = BorrowingRecord(book.title, book.isbn, borrow_date, due_date, None, False, 0)
                    member_data[borrow_input].borrowingHistory.append(record)
                    save(system_data, member_data)
                    print(f"Borrowed Successully!")
                    logging.info(f"Book '{book_input}' borrowed by member {borrow_input} successfully")
                if flag3 == False:
                    print("Invalid member ID")
                    logging.warning(f"Borrow book failed: member ID {borrow_input} is invalid")
                elif found == False and flag2 == True and flag4 == False:
                    print("Book has been already borrowed!")
                    logging.warning(f"Borrow attempt failed: Book '{book_input}' is already borrowed")
                elif flag3 == True and found == False and flag4 == False:
                    print("Book not found!")
                    logging.warning(f"Borrow attempt failed: Book '{book_input}' was not found")
                        
            case 'deletemember':
                delete_member = int(input("Enter Member ID: "))
                if delete_member in member_data:
                    member_data.pop(delete_member, None)
                    save(system_data, member_data)
                    print("Member deleted Successfully!")
                    logging.info(f"Member deletion successful: member {delete_member} was deleted")
                else:
                    print("Member doesn't exist!")
                    logging.warning(f"Member deletion failed: member {delete_member} doesn't exist")
            case 'searchmember':
                search_member = int(input("Enter Member ID: "))
                if search_member in member_data:
                    print("Member found!")
                    logging.info(f"Member search successful: member {search_member} found")
                    print(search_member)
                    print(member_data[search_member].name)
                    print(member_data[search_member].email)
                else:
                    print("Member not found!")
                    logging.warning(f"Member search failed: member {search_member} not found")
            case 'listmembers':
                for i in member_data.values():
                    print("\n")
                    print(f"Member ID: {i.member_id}")
                    print(f"Member name: {i.name}")
                    print(f"Member Email: {i.email}")
                    if i.borrowedBooks != {}:
                        for j in i.borrowedBooks:
                            print(f"Borrowed Books: {j}")
                    else:
                        print("Borrowed Books: None")
                    if i.borrowingHistory != []:
                        for k in i.borrowingHistory:
                            print(f"\nBorrowing History: ")
                            print(k)
                    else:
                        print("Borrowing History: None")
                    print("\n")
            case 'createmember':
                member_id = int(input("Enter member id: "))
                member_name = input("Enter member name: ")
                member_email = input("Enter Email: ")
                if member_id not in member_data:
                    new_member = Member(member_id, member_name, member_email, {}, [])
                    member_data[member_id] = new_member
                    save(system_data,member_data)
                    print("Member created successfully!")
                    logging.info(f"Member creation successful: member was created with ID {member_id}")
                else:
                    print("Duplicate members not allowed: ")
                    logging.warning(f"Member creation failed: member already exists with ID {member_id}")

            case 'searchsystem':
                search_system = input("Enter book name: ")
                print(f"Welcome to the searchSystem function!")
                tracker = []
                for book in system_data.keys():
                    status = system_data[book].searchSystem(search_system)
                    if status == True:
                        tracker.append(book)
                if tracker == []:
                    print("Book not found in the system!")
                else:
                    print(f"Book found at {tracker}")
                print(f"Thanks for using the searchSystem function!")
            case 'searchlib':
                search_libraries1 = input("Enter the library that needs to be searched: ")
                search_libraries = input("Enter book name: ")
                system_data[search_libraries1].searchLibrary(search_libraries)

            case 'remove':
                remove_input = input("Enter the library name which consists the book that needs to be removed: ").strip().lower()
                if remove_input in system_data:
                    remove1_input = input("Enter the book name that needs to be remove: ").strip()
                    flag = system_data[remove_input].remove(remove1_input)
                    if flag == 1:
                        save(system_data, member_data)
                        print(f"Removed {remove1_input} from {remove_input} successfully!")
                else:
                    print("Library doesn't exist!")
            case 'rename':
                rename_input = input("Enter the library name you want to rename: ").strip().lower()
                rename1_input = input("Enter the new library name: ").strip()
                if rename1_input not in system_data:
                    system_data[rename1_input] = system_data.pop(rename_input, None)
                    save(system_data, member_data)
                    print(f"Renamed {rename_input} to {rename1_input} successfully!")
                else:
                    print("Library names must be unique! Try a different name!")
            case 'delete':
                delete_input = input("Enter the name of the library to be deleted: ").strip().lower()
                if delete_input in system_data:
                    del system_data[delete_input]
                    save(system_data, member_data)
                    print(f"{delete_input} deleted successfully!")
                else:
                    print("Library doesn't exist! Check the name again!")
            case 'libraries':
                for i in system_data.keys():
                    print(i)

            case 'createlibrary':
                library_input = input("Enter the library name: ").strip()
                if library_input.lower() not in system_data:
                    new_library = Library(library_input, [])
                    system_data[library_input.lower()] = new_library 
                    save(system_data, member_data)
                    print(f"{library_input} has been created succesfully! \n")
                else:
                    print("Library name must be unique!(please check the existing libraries using libraries operation)")
            case 'add':
                user_input2 = input("Enter the library name: \n").strip()
                title_input = input("Enter the book name: \n").strip()
                author_input = input(f"Enter the author of: {title_input}")
                genre_input = input(f"Enter the genre of: {title_input}")
                isbn_input = input(f"Enter the isbn of: {title_input}")
                publicYear_input = input(f"Enter the Public Year of: {title_input}")
                result = system_data[user_input2].addBook(title_input, author_input, genre_input, isbn_input, publicYear_input, True)
                if result == False:
                    print(f"Duplicate books not allowed!, {user_input2} already contains {title_input}({isbn_input} ISBN already exists in the library)")
                else:
                    save(system_data, member_data)
                    print("Book added succesfully!\n")
            case 'display':
                display_input = input("Enter the name of the library you want to see: \n").strip()
                print("\n")
                system_data[display_input].display()
            case 'count':
                count_input = input("Enter the library name: \n").strip()
                print("\n")
                print(f"No of books in {system_data[count_input].name} is {system_data[count_input].no_of_books}")
                print("\n")
            case 'exit':
                print("Exiting Library System Goodbye...\n")
                logging.info("Library Management System exited by the user")
                break
            case _:
                print("Please enter a valid operation!\n")
    except KeyboardInterrupt:
        logging.info("Library Management System stopped by the user")
        print("\nProgram exited by the user")
        break
    except Exception as e:
        if isinstance(e, KeyError):
            print("Please Enter a valid library name!")
        elif isinstance(e, ValueError):
            print("Please Enter a valid Integer!")
        else:
            logging.error(f"Unexpected Error: {e}")
