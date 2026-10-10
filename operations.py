import logging
from dashboard import statistics
from datetime import date, timedelta
from data_manager import save
from models import Member, BorrowingRecord, Library

def create_library(system_data, member_data, library_input):
    library_input = library_input.strip()
    if library_input.lower() not in system_data:
        new_library = Library(library_input, [])
        system_data[library_input.lower()] = new_library
        save(system_data, member_data)
        logging.info(f"Library creation successful: {library_input} was created")
        return True
    else:
        logging.warning(f"Library creation failed: {library_input} already exists")
        return False

def delete_library(system_data, member_data, delete_input):
    delete_input = delete_input.strip().lower()
    if delete_input in system_data:
        del system_data[delete_input]
        save(system_data, member_data)
        logging.info(f"Library deletion successful: {delete_input} was deleted")
        return True
    else:
        logging.warning(f"Library deletion failed: {delete_input} doesn't exist")
        return False


def rename_library(system_data, member_data, rename_input, rename1_input):
    rename_input = rename_input.strip().lower()
    rename1_input = rename1_input.strip().lower()

    if rename_input not in system_data:
        logging.warning(
            f"Library rename failed: {rename_input} doesn't exist"
        )
        return False

    if rename_input == rename1_input:
        logging.warning(
            f"Library rename failed: {rename1_input} is the same name"
        )
        return False

    if rename1_input in system_data:
        logging.warning(
            f"Library rename failed: {rename1_input} already exists"
        )
        return False

    system_data[rename1_input] = system_data.pop(rename_input)
    system_data[rename1_input].name = rename1_input

    save(system_data, member_data)

    logging.info(
        f"Library rename successful: {rename_input} was renamed to {rename1_input}"
    )
    return True
    
def add_book(system_data, member_data, library_input, title_input, author_input, genre_input, isbn_input, publicYear_input):
    result = system_data[library_input].addBook(title_input, author_input, genre_input, isbn_input, publicYear_input, True)
    if result == False:
        logging.warning(f"Book addition failed: {title_input} already exists in {library_input}")
        return False
    else:
        save(system_data, member_data)
        logging.info(f"Book addition successful: {title_input} was added to {library_input}")
        return True

def remove_book(system_data, member_data, remove_input, remove1_input):
    remove_input = remove_input.strip().lower()
    remove1_input = remove1_input.strip()
    if remove_input in system_data:
        result = system_data[remove_input].remove(remove1_input)
        if result == 1:
            save(system_data, member_data)
            logging.info(f"Book removal successful: {remove1_input} was removed from {remove_input}")
            return True
        else:
            logging.warning(f"Book removal failed: {remove1_input} could not be removed from {remove_input}")
            return False
    else:
        logging.warning(f"Book removal failed: {remove_input} doesn't exist")
        return False

def search_library(system_data, library_input, book_input):
    library_input = library_input.strip().lower()
    book_input = book_input.strip()
    if library_input in system_data:
        result = system_data[library_input].searchLibrary(book_input)
        if result:
            logging.info(f"Book search successful: {book_input} found in {library_input}")
            return True
        else:
            logging.warning(f"Book search failed: {book_input} not found in {library_input}")
            return False
    else:
        logging.warning(f"Book search failed: {library_input} doesn't exist")
        return False

def search_system(system_data, book_input):
    book_input = book_input.strip()
    tracker = []
    for book in system_data.keys():
        status = system_data[book].searchSystem(book_input)

        if status == True:
            tracker.append(book)
    if tracker == []:
        logging.warning(f"Book search failed: {book_input} not found in the system")
    else:
        logging.info(f"Book search successful: {book_input} found in {tracker}")
    return tracker

def display_library(system_data, library_input):
    library_input = library_input.strip().lower()

    if library_input in system_data:
        logging.info(f"Library display successful: {library_input}")
        return system_data[library_input]
    else:
        logging.warning(f"Library display failed: {library_input} doesn't exist")
        return False

def count_books(system_data, library_input):
    library_input = library_input.strip().lower()

    if library_input in system_data:
        logging.info(f"Book count successful: {library_input}")
        return system_data[library_input].no_of_books
    else:
        logging.warning(f"Book count failed: {library_input} doesn't exist")
        return False

def create_member(member_data, member_id, member_name, member_email, system_data):
    if member_id not in member_data:
        new_member = Member(member_id, member_name, member_email, {}, [])
        member_data[member_id] = new_member
        save(system_data, member_data)
        logging.info(f"Member creation successful: member was created with ID {member_id}")
        return True
    else:
        logging.warning(f"Member creation failed: member already exists with ID {member_id}")
        return False

def list_members(member_data):
    logging.info("Member listing successful")
    return member_data

def search_member(member_data, member_id):
    if member_id in member_data:
        logging.info(f"Member search successful: member {member_id} found")
        return member_data[member_id]
    else:
        logging.warning(f"Member search failed: member {member_id} not found")
        return False

def delete_member(member_data, member_id, system_data):
    if member_id in member_data:
        member_data.pop(member_id, None)
        save(system_data, member_data)
        logging.info(f"Member deletion successful: member {member_id} was deleted")
        return True
    else:
        logging.warning(f"Member deletion failed: member {member_id} doesn't exist")
        return False

def borrow_book(system_data, member_data, borrow_input, book_input, borrow_days):
    found = False # Checks if a book was successfully found for borrowing
    flag2 = False # Checks book availability
    flag3 = False # Checks whether the member ID is correct
    flag4 = False # Checks if member already has the book
    if borrow_input in member_data:
        flag3 = True
    for i in system_data.keys():
        if system_data[i].searchSystem(book_input):
            for book in system_data[i].books:
                if flag3 == True:
                    if book_input == book.title and any(b.isbn == book.isbn for b in member_data[borrow_input].borrowedBooks):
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
        logging.info(f"Book '{book_input}' borrowed by member {borrow_input} successfully")
        return "success"
    if flag3 == False:
        logging.warning(f"Borrow book failed: member ID {borrow_input} is invalid")
        return "invalid_member"
    elif found == False and flag2 == True and flag4 == False:
        logging.warning(f"Borrow attempt failed: Book '{book_input}' is already borrowed")
        return "already_borrowed"
    elif flag3 == True and found == False and flag4 == False:
        logging.warning(f"Borrow attempt failed: Book '{book_input}' was not found")
        return "not_found"
    elif flag4 == True:
        logging.warning(f"Borrow attempt failed: Book '{book_input}' is already borrowed by member {borrow_input}")
        return "already_member"

def return_book(system_data, member_data, return_input, book_return):
    if return_input in member_data:
        for i in member_data[return_input].borrowedBooks:
            if i.title == book_return:
                i.available = True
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
                        break
                member_data[return_input].borrowedBooks.pop(i)
                save(system_data, member_data)
                return True
        logging.warning(f"Return attempt failed: Book '{book_return}' has not been borrowed by member {member_data[return_input].name}")
        return False
    else:
        return "invalid_member"

def view_borrowing_history(member_data):
    flag5 = False # Checks if record is present
    tracker = []
    for h in member_data.values():
        if h.borrowingHistory != []:
            for m in h.borrowingHistory:
                flag5 = True
                tracker.append(m)
    if flag5 == False:
        logging.info("No borrowing records found")
    else:
        logging.info("Borrowing history retrieved successfully")

    return tracker

def view_member_history(member_data, history_input):
    if history_input in member_data:
        if member_data[history_input].borrowingHistory != []:
            logging.info(f"Borrowing history retrieved for member {history_input}")
            return member_data[history_input].borrowingHistory
        else:
            logging.info(f"No borrowing records found for member {history_input}")
            return []
    else:
        logging.warning(f"Member history failed: member {history_input} doesn't exist")
        return False
    
def run_menu(system_data, member_data):
    while True:
        try:   
            user_choice = input("\nEnter your operation: libraries/createLibrary/delete/rename/add/remove/searchLib/searchSystem/display/count/createMember/listMembers/searchMember/deleteMember/borrowBook/returnBook/viewBorrowingHistory/viewMemberHistory/LibraryStatistics/exit: \n")
            match user_choice.lower():
                case 'librarystatistics':
                    statistics(system_data, member_data)
                    logging.info("User ran system statistics")
                case 'viewmemberhistory':
                    history_input = int(input("Enter the member ID: "))
                    result = view_member_history(member_data, history_input)
                    if result == False:
                        print("Member doesn't exist!")
                    elif result == []:
                        print("No borrowing records found!")
                    else:
                        for g in result:
                            print(g)
                            print("\n")
                case 'viewborrowinghistory':
                    result = view_borrowing_history(member_data)
                    if result == []:
                        print("No borrowing records found!")
                    else:
                        for m in result:
                            print(m)
                            print("\n")
                case 'returnbook':
                    return_input = int(input("Enter the member ID: "))
                    book_return = input("Enter the book name: ")
                    result = return_book(system_data, member_data, return_input, book_return)
                    if result == True:
                        print("Book returned Successfully!")
                    elif result == "invalid_member":
                        print("Member doesn't exist!")
                    else:
                        print("This book was not borrowed by this member")
                case 'borrowbook':
                    borrow_input = int(input("Enter the member ID: "))
                    book_input = input("Enter the book name: ")
                    borrow_days = int(input("Enter number of days for borrowing: "))
                    result = borrow_book(system_data, member_data, borrow_input, book_input, borrow_days)
                    if result == "success":
                        print(f"Borrowed Successully!")
                    elif result == "invalid_member":
                        print("Invalid member ID")
                    elif result == "already_borrowed":
                        print("Book has been already borrowed!")
                    elif result == "already_member":
                        print("The member has already borrowed this book!")
                    elif result == "not_found":
                        print("Book not found!")
                case 'deletemember':
                    delete_member_input = int(input("Enter Member ID: "))
                    result = delete_member(member_data, delete_member_input, system_data)
                    if result:
                        print("Member deleted Successfully!")
                    else:
                        print("Member doesn't exist!")
                case 'searchmember':
                    search_member_input = int(input("Enter Member ID: "))
                    result = search_member(member_data, search_member_input)
                    if result:
                        print("Member found!")
                        print(result.member_id)
                        print(result.name)
                        print(result.email)
                    else:
                        print("Member not found!")
                case 'listmembers':
                    result = list_members(member_data)
                    for i in result.values():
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
                    result = create_member(member_data, member_id, member_name, member_email, system_data)
                    if result:
                        print("Member created successfully!")
                    else:
                        print("Duplicate members not allowed!")
                case 'searchsystem':
                    search_system_input = input("Enter book name: ")
                    result = search_system(system_data, search_system_input)
                    if result == []:
                        print("Book not found in the system!")
                    else:
                        print(f"Book found at {result}")
                case 'searchlib':
                    search_libraries1 = input("Enter the library name: ").strip()
                    search_libraries = input("Enter the book name: ").strip()
                    result = search_library(system_data, search_libraries1, search_libraries)
                    if result:
                        print("Book found!")
                    else:
                        print("Book not found!")
                case 'remove':
                    remove_input = input("Enter the library name which consists the book that needs to be removed: ").strip().lower()
                    remove1_input = input("Enter the book name that needs to be remove: ").strip()
                    result = remove_book(system_data, member_data, remove_input, remove1_input)
                    if result:
                        print(f"Removed {remove1_input} from {remove_input} successfully!")
                    else:
                        print("Book or library doesn't exist!")
                case 'rename':
                    rename_input = input("Enter the library name you want to rename: ").strip()
                    rename1_input = input("Enter the new library name: ").strip()
                    result = rename_library(system_data, member_data, rename_input, rename1_input)
                    if result:
                        print(f"Renamed {rename_input} to {rename1_input} successfully!")
                    else:
                        print("Library names must be unique! Try a different name!")
                case 'delete':
                    delete_input = input("Enter the name of the library to be deleted: ").strip()
                    result = delete_library(system_data, member_data, delete_input)
                    if result:
                        print(f"{delete_input} deleted successfully!")
                    else:
                        print("Library doesn't exist! Check the name again!")
                case 'libraries':
                    for i in system_data.keys():
                        print(i)
                case 'createlibrary':
                    library_input = input("Enter the library name: ").strip()
                    result = create_library(system_data, member_data, library_input)
                    if result:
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
                    result = add_book(system_data, member_data, user_input2, title_input, author_input, genre_input, isbn_input, publicYear_input)
                    if result:
                        print("Book added succesfully!\n")
                    else:
                        print(f"Duplicate books not allowed!, {user_input2} already contains {title_input}({isbn_input} ISBN already exists in the library)")
                case 'display':
                    display_input = input("Enter the name of the library you want to see: ").strip()
                    result = display_library(system_data, display_input)
                    if result:
                        result.display()
                    else:
                        print("Please Enter a valid library name!")
                case 'count':
                    count_input = input("Enter the library name: \n").strip()
                    result = count_books(system_data, count_input)
                    if result == False:
                        print("Please Enter a valid library name!")
                    else:
                        print(f"No of books in {count_input} is {result}")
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