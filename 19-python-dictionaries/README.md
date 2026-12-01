# 19 - Python Dictionaries

## Objective
Store student marks in a dictionary (name to marks) and use it to show, sort and search the data.

## Concepts
- Dictionary: key and value pairs
- Adding and updating with `students[name] = marks`
- Checking a key with `in`
- Looping through a dictionary
- `sorted()` to show the names in order
- `while True` with `break` and `continue`
- Input validation

## Requirements
The user enters names and marks (0 to 100) until the name `done` is typed. The program then shows a table sorted by name, the number of students, the average, the topper, and lets the user search for a name.

- A repeated name updates the old marks.
- Names are case sensitive when searching.

## How to run
```
python main.py        # on some computers: python3 main.py
```

## Sample run
```
Enter students. Type done as the name to finish.
Name: Ali
Marks (0 to 100): 78
Name: Sara
Marks (0 to 100): 92
Name: Hamza
Marks (0 to 100): 85
Name: done

Name        Marks
-----------------
Ali         78
Hamza       85
Sara        92

Students: 3
Average : 85.0
Topper  : Sara (92)
Search a name: Sara
Sara has 92 marks.
```

Invalid marks and a repeated name:
```
Name: Ali
Marks (0 to 100): abc
Marks must be a whole number from 0 to 100. Not saved.
Name: Ali
Marks (0 to 100): 78
Name: Ali
Marks (0 to 100): 90
Ali already existed, marks updated.
```

## What I learned
- A dictionary stores data as key and value pairs, so I can find marks directly by name.
- students[name] = marks adds a new key, or changes the value if the key is already there.
- "name in students" checks if a key exists.
- Looping over a dictionary gives the keys, and sorted(students) gives them in order.
- continue skips the rest of the loop and starts the next round, and break leaves the loop.
