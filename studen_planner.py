assignments = []

# Allows the user to add an assignment and save it in the list as pending.
def add_assignments():
    course = input("Enter the course name: ").strip()
    description = input("Enter the assignment description: ").strip()
    due_date = input("Enter the due date (MM/DD/YYYY): ").strip()

    # Checks that all required fields have been entered.
    if course == "" or description == "" or due_date == "":
        print("Error: All fields are required.")
        return

    assignments.append({
        "course": course,
        "assignment_name": description,
        "due_date": due_date,
        "status": "Pending"
    })

    print("Assignment added.")


# Prints all assignments with a number and their details,
# or a message if the list is empty.
def view_all_assignments():
    if len(assignments) == 0:
        print("No assignments yet.")
    else:
        for i in range(len(assignments)):
            a = assignments[i]  # Retrieves one assignment dictionary.
            print(str(i + 1) + ". " + a["course"] + " | " +
                  a["assignment_name"] + " | due " +
                  a["due_date"] + " | " + a["status"])


# Temporary test lines, delete when the menu is in.
add_assignments()
add_assignments()
view_all_assignments()