'''
This hardcoded data acts as seed data for the first run.
If the JSON files do not exist, FileNotFoundError is handled
and this initial data is saved into the JSON files.
'''
from models import Member, Book, Library
def seed_system_data():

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
    
    return system_data

def seed_member_data():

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

    return member_data