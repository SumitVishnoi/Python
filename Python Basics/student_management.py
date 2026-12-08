student = {}

while True:
    print("\n-------Student Manager APP-------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Reuslt")
    print("4. Exit")

    choice = input("Enter your choice: ")

    #Add Student
    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name] = marks
        print("Student added successfully!")

    #View students
    elif choice == "2":
        if not student:
            print("Student not found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    #check result
    if choice == "3":
        name = input("Enter student name: ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("PASS")
            else:
                print("FAIL")
        else:
            print("Student Not found!")


    #Exit
    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid input")