students = [
    {
        "id": "BIT/23/SS/23",
        "name" : "Thomas",
        "age" : 18,
        "courses": [ "Python", "Graphics"]
    }
]

def add_student():
    student_id = input("Enter student id: ")
    name = input("Enter name: ")
    age = input("Enter age: ")
    courses = input("Enter courses(Use commas to separate them): ")
    courses = courses.split(",")

    student = {
        id : student_id,
        name :name,
        age :age,
        courses : courses
    }

    students.append(student)

def view_students():
    if not students:
        print("There are no students to view")

    for student in students:
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        for i in student["courses"]:
            print(f"Courses: {i}")

def search_student():
    if not students:
        print("There are no students to view")

    stu_id = input("Enter student id to search for: ")
    for i in students:
        if i["id"] == stu_id:
            print(f"{i}")

def get_unique_courses():
    if not students:
        print("There are no students to view")
        #
    course_set = set()

    for i in students:
        course_set.update(i["courses"])

    print("The unique courses are: ")
    for i in course_set:
        print(i)

def remove_student():
    if not students:
        print("There are no students to delete")
    student_id = input("Enter student id to delete: ")
    for i in students:
        if i["id"] == student_id:
            students.remove(i)

def menu_interface():
    choice = 1
    while choice:
        print("1. Add student")
        print("2. View students")
        print("3. Search students")
        print("4. Unique courses")
        print("5. Remove student")
        print("6. Exit")
        choice = int(input("Enter choice: "))
        match choice:
            case 1:
                add_student()
            case 2:
                view_students()
            case 3:
                search_student()
            case 4:
                get_unique_courses()
            case 5:
                remove_student()
            case 6:
                return
            case _:
                print("Invalid choice")

menu_interface()