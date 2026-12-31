import json
try:
    with open("students.json") as f:
        students=json.load(f)
except FileNotFoundError:
    students={}
    

while True:
    print("1. Add  2. View  3. Exit 4.search 5.delete")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        try:
            mark = int(input("Mark: "))
            if mark>=0 and mark<=100:
                students[name]=mark
            else:
                print("enter the numbers between 0 to 100")
        except ValueError:
            print("insert the integer value")
    elif choice == "2":
        for i in students:
            if students[i]>=50:
                print(i,students[i],"pass")
            else:
                print(i,students[i],"fail")

        pass
    elif choice == "3":
        
        with open("students.json", "w") as f:
            json.dump(students, f)            
        print("added")
        break
    elif choice == "4":
        name = input("Name to search: ")
        if name in students:
            print(name,students[name])
        else:
            print("Not found")

    elif choice == "5":
        name = input("Name to delete: ")
        if name in students:
            del students[name]
            print("deleted")
        else:
            print("not found")
    else:
        print("Wrong choice")    


