print("hello")
Student = [
    [101,"Bharat" , 18 , 85],
    [102,"Rohit" , 19 , 90],
    [103,"Suresh" , 17 , 80],
    [104,"Amit" , 18 , 75],
    [105,"Rahul" , 19 , 95],
    [106,"Vijay" , 20 , 88]
    
]

    
def add_student():
    id = int (input("Enter the Student Id: "))
    for i in Student:
        if i[0] == id:
            print("Student Id Already Exists")
            return
         
    name = input("Enter the Student's Name: ")
    age = int (input("Enter The Student's Age As per the records: "))
    marks = int (input("Enter The Student's Marks: "))
    
    Student.append([id,name,age,marks])
    
    print("Student Added Successfully")
    for i in Student:
        print(i)
    
def display_student():
    print("Student Details")
    print("ID\tName\tAge\tMarks")
    for i in Student:
        print("{0}\t{1}\t{2}\t{3}".format(i[0], i[1], i[2], i[3]))
    print("Total Students: ",len(Student))
    print("Studet Display Successfully")

def search_Student():
    id = int (input("Enter the Student Id: "))
    for i in Student:
        if i[0] == id:
            print("Student Found")
            print(i)
            break
    else:
        print("Student Not Found")

def update_student():
    id = int (input("Enter the Student's Id: "))
    for i in Student:
        if i[0] == id:
            print("Student Found")
            print(i)
            name = input("Enter the Student's Name: ")
            age = int (input("Enter The Student's Age As per the records: "))
            marks = int (input("Enter The Student's Marks: "))
            i[1] = name
            i[2] = age
            i[3] = marks    
            print("Student Updated Successfully")
            print(i)
            break
    else:
        print("Student Not Found")

def delete_student():
    id = int (input("Enter the Student's Id: "))
    for i in Student:
        if i[0] == id:
            print("Student Found")
            print(i)
            Student.remove(i)
            print("Student Deleted Successfully")
            break
    else:
        print("Student Not Found")

    

while True:
    print("1. Add All Students ")
    print("2. Disply All Students")
    print("3. Search Student By ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    
    choice = int (input("Enter your choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        display_student()
    elif choice == 3:
        search_Student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        print("Exiting the program...")
        break
    else:
        print("Invalid Choice. Please Try Again.\n")


   



    
      
          
    
    

