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
        roll = input("Roll no: ")
        if roll in students:
            print("Roll number already exists")
        else:
            name = input("Name: ")
           
        
            try:
                mark = int(input("Mark: "))
                if mark>=0 and mark<=100:
                    students[roll]={"name":name,"mark":mark}
                else:
                    print("enter the numbers between 0 to 100")
            except ValueError:
                print("insert the integer value")
    elif choice == "2":
        for roll in students:
            name=students[roll]["name"]
            mark=students[roll]["mark"]
            if mark>=50:
                print(roll,name,mark,"pass")
            else:
                print(roll,name,mark,"fail")
            

        
    elif choice == "3":
        
        with open("students.json", "w") as f:
            json.dump(students, f)            
        print("added")
        break
    elif choice == "4":
        roll=input("enter the rollno:")
        if roll in students:
            print(roll,students[roll]["name"],students[roll]["mark"])
        else:
            print("Not found")

    elif choice == "5":
        roll = input("rollno to delete: ")
        if roll in students:
            del students[roll]
            print("deleted")
        else:
            print("not found")
    else:
        print("Wrong choice")    


