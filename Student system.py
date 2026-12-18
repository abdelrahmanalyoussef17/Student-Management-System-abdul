import json

# ==================== Mariam & Ahmed : Class and Menu ====================
#==========================================================================
class students:

    def __init__(self):
        self.students_data = []
        self.student_hash = {}
    def add_student(self, student_id, name, group, status):

        if student_id in self.student_hash:
            print("Student ID already exists")
        else:
            student = {
                "student_id": student_id,
                "name": name,
                "group": group,
                "status": status
            }

            self.students_data.append(student)
            self.student_hash[student_id] = student

            print("Student added successfully")

    def view_students(self):

        if len(self.students_data) == 0:
            print("No students found")

        else:
            for student in sort_by_id(self.students_data):
                print(f"Student ID   : {student['student_id']}")
                print(f"Student Name : {student['name']}")
                print(f"Student Group: {student['group']}")
                print(f"Student Status: {student['status']}")

    def update_student(self, student_id, name, group, status):

        if student_id in self.student_hash:

            student = self.student_hash[student_id]

            student["name"] = name
            student["group"] = group
            student["status"] = status

            print("Student updated successfully")

        else:
            print("Student not found")

    def delete_student(self, student_id):

        if student_id in self.student_hash:

            student = self.student_hash[student_id]

            self.students_data.remove(student)
            del self.student_hash[student_id]

            print("Student deleted successfully")
        else:
            print("Student not found")

    def build_hash_table(self):
        self.student_hash = {}

        for student in self.students_data:
            self.student_hash[student["student_id"]] = student

    def get_student_by_id(self, student_id):
        if student_id in self.student_hash:
            return self.student_hash[student_id]
        else:
            return None

manager = students()

USERNAME = "admin"
PASSWORD = "1234"

def login():
    print("\n===== TEACHER LOGIN =====")

    while True:
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username.lower() == USERNAME and password == PASSWORD:
            print("\nLogin Successful!")
            return True
        else:
            print("\nInvalid Username or Password!")
            print("Please Try Again.\n")

# جزء ال Add Student
def add_student():
    print("--- Add Student ---")
    student_id = input("Enter Student ID: ")

    if not student_id.isdigit():
        print("Invalid ID Please enter a number.")
        input("Press Enter to return to main menu: ")
    else:
        student_id = int(student_id)
        if manager.get_student_by_id(student_id) is not None:
            print("This ID already exists")
            input("Press Enter to return to main menu: ")
        else:
            name = input("Enter Student Name: ")
            group = input("Enter Student Group: ")
            status = input("Enter Student Status: ")
            manager.add_student(student_id, name, group, status)
            save_students(manager.students_data)
            input("Press Enter to return to main menu: ")

# جزء ال View Students
def view_students():
    print("--- All Students ---")
    manager.view_students()
    input("Press Enter to return to main menu: ")

# جزء ال Update Student
def update_student():
    print("--- Update Student ---")
    student_id = input("Enter Student ID: ")
    if not student_id.isdigit():
        print("Invalid ID Please enter a number.")
        input("Press Enter to return to main menu: ")
    else:
        student_id = int(student_id)
        student = manager.get_student_by_id(student_id)
        if student is None:
            print("Student not found")
            input("Press Enter to return to main menu: ")
        else:
            print("Student Found!")
            name = input("Enter New Name: ")
            group = input("Enter New Group: ")
            status = input("Enter New Status: ")
            manager.update_student(student_id, name, group, status)
            save_students(manager.students_data)
            input("Press Enter to return to main menu:")

 # جزء الdelere يا شباب
def delete_student():
    print("--- Delete Student ---")
    student_id = input("Enter Student ID: ")
    if not student_id.isdigit():
        print("Invalid ID Please enter a number.")
        input("Press Enter to return to main menu: ")
    else:
        student_id = int(student_id)
        student = manager.get_student_by_id(student_id)
        if student is None:
            print("Student not found!")
        else:
            manager.delete_student(student_id)
            save_students(manager.students_data)
            input("Press Enter to return to main menu: ")

def main_menu():
    while True:
        print("----- STUDENT MANAGEMENT SYSTEM -----")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search by Name")
        print("6. Search by ID")
        print("7. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            name_menu(manager.students_data)
            input("Press Enter to return to main menu: ")
        elif choice == "6":
            id_menu(manager.students_data)
            input("Press Enter to return to main menu: ")
        elif choice == "7":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice Please choose from 1 to 7.")
            input("Press Enter to return to main menu: ")

# ==================== Mohammed : JSON data ====================
# ===============================================================
def load_students():
    students_data = []

    try:
        file = open("students.json", "r")
        students_data = json.load(file)
        file.close()
    except FileNotFoundError:
        print("File not found")
    return students_data

def save_students(students_data):
    file = open("students.json", "w")
    json.dump(students_data, file, indent=4)
    file.close()

# ==================== Abdelrahman: Searching ====================
# ================================================================
def linear_search(students, name):
    result = []
    name = name.lower()
    for i in students:
        if i["name"].lower() == name:
            result.append(i)
    return result


def get_id(student):  # الدالة دي ي شباب ماهي الا انها بتقول ان الحاجه اللي هرتب بيها هي ال id
    return student["student_id"]


def sort_by_id(students):
    return sorted(students, key=get_id)  # اهو دي بتنادي على ال get_id لكل طالب عشان تطلع رقم لكل واحد


def binary_search(students, need_id):
    sorted_students = sort_by_id(students)  # هنا بنرتب الlist بالid الاول بالدالة اللي عملناها قبل كدا
    low = 0
    high = len(sorted_students) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_students[mid][
            "student_id"] == need_id:  # هنا يا شباب بنبص على الطالب اللي في النص. لو الـ id بتاعه هو المطلوب
            return sorted_students[mid]
        elif sorted_students[mid]["student_id"] < need_id:
            low = mid + 1
        else:
            high = mid - 1
    return None

def name_menu(students):
    name = input("Enter the student name:")
    found = linear_search(students, name)
    if len(found) == 0:
        print("Student not found")
    else:
        for i in found:
            print(i["student_id"], i["name"], i["group"], i["status"])

def id_menu(students):
    test = input("Enter the student ID: ")
    if not test.isdigit():
        print("Invalid ID, please enter a number")
        return

    x = binary_search(students, int(test))
    if x is None:
        print("Student not found")
    else:
        print(x["student_id"], x["name"], x["group"], x["status"])

manager.students_data = load_students()
manager.build_hash_table()
if login():
    main_menu()