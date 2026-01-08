import json
import os

file = "student.json"

if not os.path.exists(file):
    with open(file, "w") as f:
        json.dump([], f, indent=4)

# read function
def read_data():
    with open(file, "r") as f:
        return json.load(f)

# write function
def write_data(data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

while True:
    print("\n1 Add  2 Show  3 Update  4 Delete  5 Search  6 Exit")
    choice = input("Choice: ")

    data = read_data()

    # ADD
    if choice == "1":
        name = input("Name: ")
        age = input("Age: ")
        course = input("Course: ")
        data.append({"name": name, "age": age, "course": course})
        write_data(data)
        print("Student Added")

    # SHOW
    elif choice == "2":
        if not data:
            print("No Record Found")
        for i, student in enumerate(data, start=1):
            print(i, student["name"], student["age"], student["course"])

    # UPDATE
    elif choice == "3":
        num = int(input("Student No: "))
        if 1 <= num <= len(data):
            data[num-1]["name"] = input("New Name: ")
            data[num-1]["age"] = input("New Age: ")
            data[num-1]["course"] = input("New Course: ")
            write_data(data)
            print("Updated")
        else:
            print("Invalid Student Number")

    # DELETE
    elif choice == "4":
        num = int(input("Student No: "))
        if 1 <= num <= len(data):
            data.pop(num-1)
            write_data(data)
            print("Deleted")
        else:
            print("Invalid Student Number")

    # SEARCH
    elif choice == "5":
        key = input("Search by Name: ").lower()
        found = False
        for i, student in enumerate(data, start=1):
            if key in student["name"].lower():
                print(i, student["name"], student["age"], student["course"])
                found = True
        if not found:
            print("No Record Found")

    # EXIT
    elif choice == "6":
        print("Bye")
        break

    else:
        print("Wrong Choice")
