import logging
from dashboard import statistics
from datetime import date, timedelta
from data_manager import save
from models import Member, BorrowingRecord, Library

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
