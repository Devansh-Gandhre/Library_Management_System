import logging
from datetime import date
from models import Library, Book, Member, BorrowingRecord
import json as j
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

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

        with open(BASE_DIR / 'library_data.json','w') as file:
            j.dump(system_dict, file, indent=4)

        with open(BASE_DIR / 'member_data.json','w') as f:
            j.dump(member_dict, f, indent=4)
    except Exception as e:
        logging.error(f"Error occur while saving - {e}")
        sys.exit()
    else:
        logging.info("Save was successful")

def load_library_data():
    with open(BASE_DIR / 'library_data.json','r') as file:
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
    claimed_books = set()
    with open(BASE_DIR / 'member_data.json', 'r') as file:
        rebuild_member = {}
        data_memb = j.load(file)
        for a, b in data_memb.items():
            mydict = {}
            mylistx = []
            borrowed = b["borrowedBooks"]
            history = b["borrowingHistory"]
            for borrow in borrowed:
                flag6 = False
                borr = borrow["book"]

                for library in system_data.values():
                    for book in library.books:
                        if (
                            book.isbn == borr["isbn"]
                            and not book.available
                            and id(book) not in claimed_books
                        ):
                            claimed_books.add(id(book))
                            mydict[book] = date.fromisoformat(borrow["due_date"])
                            flag6 = True
                            break

                    if flag6:
                        break

                if not flag6:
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