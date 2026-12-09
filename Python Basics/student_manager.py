student = {}

print("\n---------STUDENT MANAGER---------")

while True:
    print("1. Add Student")
    print("2. View Stuendts")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter the choice: ")

    #Add student
    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name] = marks
        print("student added sucessfully!")

    elif choice == "2":
        if not student:
            print("student not found")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    elif choice == "3":
        name = input("Enter student name: ")

        if name in student:
            marks = student[name]

            if marks>=40:
                print("PASS")
            else: 
                print("FAIL")
        else:
            print("student not found!")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invaid input")