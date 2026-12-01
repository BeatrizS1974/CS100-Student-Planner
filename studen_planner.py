assignments = []

# Allows the user to add an assignment and save it in the list as pending.
def add_assignments():
    course = input("Enter the course name: ").strip()
    description = input("Enter the assignment description: ").strip()
    due_date = input("Enter the due date (for example 12/05): ").strip()

    if course == "" or description == "" or due_date == "":
        print("Error: All fields are required.")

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
            a = assignments[i]  # one assignment: [course, description, due date, status]
            print(str(i + 1) + ". " + a["course"] + " | " + a["assignment_name"] +
                  " | due " + a["due_date"] + " | " + a["status"])

# Allows the user to change the completion status of an assignment.
def update_status():
    if len(assignments) == 0:
        print("No assignments to update.")
        return

    number = 1

    for assignment in assignments:
        print(f"{number}. {assignment['course']} - {assignment['assignment_name']}")
        number += 1

    choice = input("Enter the number of the assignment to update: ")

    # Checks if the user entered a number.
    if not choice.isdigit():
        print("Invalid input. Please enter a number.")
        return

    choice = int(choice)

    # Checks if the assignment number is valid.
    if choice < 1 or choice > len(assignments):
        print("Invalid assignment number.")
        return

    print("1. Pending")
    print("2. Completed")

    status_choice = input("Select the new status: ")

    # Subtracts 1 because list indexes start at 0.
    if status_choice == "1":
        assignments[choice - 1]["status"] = "Pending"
    elif status_choice == "2":
        assignments[choice - 1]["status"] = "Completed"
    else:
        print("Invalid status selection.")
        return

    updated_assignment = assignments[choice - 1]

    print(f"{updated_assignment['assignment_name']} has been updated to {updated_assignment['status']}.")

# Displays assignments based on their completion status.
def view_assignments(status="All"):
    if len(assignments) == 0:
        print("No assignments found.")
        return

    found = False

    for assignment in assignments:
        if status == "All" or assignment["status"] == status:
            found = True
            print(f"Course: {assignment['course']}")
            print(f"Assignment: {assignment['assignment_name']}")
            print(f"Due Date: {assignment['due_date']}")
            print(f"Status: {assignment['status']}")
            print("-" * 30)

    # Displays a message if no assignments match the selected status.
    if found == False:
        print("No matching assignments found.")
# Checks that the user enters a valid number within the allowed range.
def get_number(prompt, minimum, maximum):
    while True:
        number = input(prompt)

        if number.isdigit():
            number = int(number)

            if minimum <= number <= maximum:
                return number

        print("Invalid selection. Please try again.")
        
def delete_assignment():
    """Show all assignments with numbers, then remove the one the user picks."""
    if len(assignments) == 0:
        print("No assignments to delete.")
        return
        
    view_all_assignments()

    number = get_number("Which assignment number should be deleted? ", 1, len(assignments))
    # lists start at 0 but the menu starts at 1, so we subtract 1
    removed = assignments.pop(number - 1)
    print("Deleted: " + removed["course"] + " - " + removed["assignment_name"])

# Allows the user to search assignments by course, due date, or status.
def search_assignments():
    if len(assignments) == 0:
        print("No assignments to search.")
        return

    print("1. Search by course")
    print("2. Search by due date")
    print("3. Search by completion status")

    choice = input("Select a search option: ")

    if choice == "1":
        key = "course"
    elif choice == "2":
        key = "due_date"
    elif choice == "3":
        key = "status"
    else:
        print("Invalid search option.")
        return

    search_value = input("Enter your search value: ").strip()
    found = False

    # Searches each assignment using the selected dictionary key.
    for assignment in assignments:
        if assignment[key].lower() == search_value.lower():
            found = True
            print(f"Course: {assignment['course']}")
            print(f"Assignment: {assignment['assignment_name']}")
            print(f"Due Date: {assignment['due_date']}")
            print(f"Status: {assignment['status']}")
            print("-" * 30)

    if found == False:
        print("No matching assignments found.")

# Displays the main menu and allows the user to select an option.
def main():
    while True:
        print("\n================================")
        print("Student Assignment Scheduler")
        print("================================")
        print("1. Add Assignment")
        print("2. Delete Assignment")
        print("3. View All Assignments")
        print("4. View Pending Assignments")
        print("5. View Completed Assignments")
        print("6. Search Assignments")
        print("7. Update Assignment Status")
        print("8. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_assignments()
        elif choice == "2":
            delete_assignment()
        elif choice == "3":
            view_all_assignments()
        elif choice == "4":
            view_assignments("Pending")
        elif choice == "5":
            view_assignments("Completed")
        elif choice == "6":
            search_assignments()
        elif choice == "7":
            update_status()
        elif choice == "8":
            print("Thank you for using the Student Assignment Scheduler!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 8.")


main()
