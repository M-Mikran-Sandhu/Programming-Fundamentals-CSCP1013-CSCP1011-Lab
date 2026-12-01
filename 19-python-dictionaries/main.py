students = {}

print("Enter students. Type done as the name to finish.")
while True:
    name = input("Name: ").strip()
    if name.lower() == "done":
        break
    if name == "":
        print("Name cannot be empty.")
        continue

    text = input("Marks (0 to 100): ").strip()
    if not text.isdecimal() or int(text) > 100:
        print("Marks must be a whole number from 0 to 100. Not saved.")
        continue

    if name in students:
        print(name, "already existed, marks updated.")
    students[name] = int(text)

if len(students) == 0:
    print("No students entered.")
else:
    total = 0
    top_name = ""
    top_marks = -1
    for name in students:
        total = total + students[name]
        if students[name] > top_marks:
            top_marks = students[name]
            top_name = name

    print()
    print("Name".ljust(12) + "Marks")
    print("-----------------")
    for name in sorted(students):
        print(name.ljust(12) + str(students[name]))

    print()
    print("Students:", len(students))
    print("Average :", round(total / len(students), 2))
    print("Topper  :", top_name, "(" + str(top_marks) + ")")

    search = input("Search a name: ").strip()
    if search in students:
        print(search, "has", students[search], "marks.")
    else:
        print(search, "was not found.")
