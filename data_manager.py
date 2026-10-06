import logging
from datetime import date
from models import Library, Book, Member, BorrowingRecord
import json as j
import sys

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