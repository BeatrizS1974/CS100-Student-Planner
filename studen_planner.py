assignments = []

def add_assignments():
  course = input("Enter the course name: ")
  description = input("Enter the assignments description: ")
  due_date = input("Enter the due date (for example 12/05): ")
  assignments.append([course, description, due_date, "pending"])
  print("Assignment added.")

def view_all_assignments():
  if len(assignments) == 0:
    print("No assignment yet.")
  else:
    for i in range (len(assignments)):
      a = assignments [i]
      print(str(i+1)+"."+a[0]+"|" + a[1] + "|due "+ a[2] + "|" + a[3])
