assignments = []

# Allows the user to add an assignment and save it in the list as pending.
def add_assignments():
    course = input("Enter the course name: ")
    description = input("Enter the assignment description: ")
    due_date = input("Enter the due date (for example 12/05): ")
    assignments.append([course, description, due_date, "pending"])
    print("Assignment added.")


# Prints all assignments with a number and their details,
# or a message if the list is empty.
def view_all_assignments():
    if len(assignments) == 0:
        print("No assignments yet.")
    else:
        for i in range(len(assignments)):
            a = assignments[i]  # one assignment: [course, description, due date, status]
            print(str(i + 1) + ". " + a[0] + " | " + a[1] +
                  " | due " + a[2] + " | " + a[3])


# temporary test lines, delete when the menu is in
add_assignments()
add_assignments()
view_all_assignments()
