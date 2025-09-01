import pickle as p, os
DB = 'File Handling\\studentdb.bin'
DATA = []
if not os.path.exists(DB):
    f = open(DB, 'wb')
    f.close()
with open(DB, 'rb') as f:
    while True:
        try:
            s = p.load(f)
            for students in s:
                DATA.append(students)
        except EOFError:
            break
if len(DATA) >= 1:
    print("There are data in the file from the prev session")
    keep = int(input('Enter 0 if you want to keep them or 1 if you want to remove them: '))
    if keep == 1:
        f = open(DB, 'wb')
        f.close()
        DATA.clear()
    if keep == 0:
        print('Data archived\n')
else:
    keep = 0 
def save():
    with open(DB, 'wb') as f:
        p.dump(DATA, f)
def present(id, data=DATA):
    pos = 0
    while pos < len(data):
        if id in data[pos].values():
            return pos
        pos += 1
    return None
def printStudents(data=DATA):
    for students in DATA:
        for k, v in students.items():
            print(k, ':', v)
operationTracker = []
while True:
    print('''Please enter an operation from below:
1) Add (adds a student record, enter 1 to continue with this operation)
2) Delete (deletes a student record, enter 2 to continue with this operation)
3) Modify (modify any existing student record, adds if it dosent exist, enter 3 to continue with this operation)
4) View (displays all the students logged into system, enter 4 to continue with this operation)
Enter 0 to terminate menu and display the data
Please note any previous data in the file cant be edited or removed''')
    try:
        userChoice = int(input(">>> "))
    except ValueError:
        print('Invalid choice')
        continue
    operationTracker.append(userChoice)
    if userChoice not in range(5):
        print('Invalid choice')
    elif userChoice == 1:
        print('Please enter the required details for the student')
        ID = input('Enter the ID of the student > ')
        if present(ID) is not None:
            print('Some one already exists with that ID')
        else:
            name = input('Enter the name of the student > ')
            marks = int(input('Enter the total marks of the student > '))
            d = {
                'ID': ID,
                'Name': name,
                'Total Marks': marks
            }
            DATA.append(d)
            save()  
            print('Data added successfully')
        print()
    elif userChoice == 2:
        if len(DATA) < 1 and keep == 1:
            print('No entries made in this session!\n')
        elif len(DATA) < 1 and keep == 0:
            print('Invalid Operation\n')
        else:
            print("Please enter the required details for the student you need to remove")
            ID = input('Enter the ID of the student > ')
            pos = present(ID)
            if pos is not None:
                DATA.pop(pos)
                save()  
                print('Data successfully removed')
            else:
                print('ID not found in the system please enter correctly')
            print()
    elif userChoice == 3:
        if len(DATA) < 1 and keep == 1:
            print('No entries made in this session')
        elif len(DATA) < 1 and keep == 0:
            print('Invaild Operation')
        else:
            print('Enter the details of the student you want to edit')
            ID = input('ID > ')
            pos = present(ID)
            if pos is not None:
                newMarks = int(input('Enter the new marks for this student > '))
                DATA[pos]['Total Marks'] = newMarks
                save()  
                print('Data updated successfully enter 4 to view')
            else:
                print('ID not found in the database')
                userChoice2 = input("Do you want to add this candidate? (Y/N) > ")
                if userChoice2.lower() == "y":
                    name = input('Enter the name of the student > ')
                    total_marks = int(input('Enter the marks of this student > '))
                    d = {
                        'ID': ID,
                        'Name': name,
                        'Total Marks': total_marks
                    }
                    DATA.append(d)
                    save()  
                    print('Data added successfully')
                else:
                    print('Please enter the correct ID')
            print()
    elif userChoice == 4:
        if len(DATA) < 1 and keep == 1:
            print('No entries made in this session and previous records are removed')
        elif len(DATA) < 1 and keep == 0:
            if os.path.getsize(DB) == 0:
                print('File is empty')
            else:
                with open(DB, 'rb') as f1:
                    while True:
                        try:
                            s = p.load(f1)
                            printStudents()
                        except EOFError:
                            break
        else:
            if len(DATA) == 0:
                print("File is empty")
            else:
                printStudents()
        print()
    elif userChoice == 0:
        save()  
        print('Terminating Application')
        break
