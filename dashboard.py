from datetime import date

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

def most_borrowed(system_data, member_data):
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
    most_borrowed(system_data, member_data)
    print("\n")
    print("Most popular genre: ")
    most_popular_genre(system_data, member_data)