class todolist:
  def __init__(self):
    self.tasks=[]
  def addtask(self,task):
    self.tasks.append({"task":task,"status":"Pending"})
    print("Task added Successfully")
  def view_task(self):
    if not self.tasks:
      print("No tasks available")
    else:
      for index,value in enumerate(self.tasks,start=1):
        print(f"{index}.{value['task']}-{value['status']}")
  def mark_completed(self,task_no):
    if 0<task_no<=len(self.tasks):
      self.tasks[task_no-1]["status"]="completed"
      print("Taks marked as completed")
    else:
      print("Invalid task number")
  def delete_task(self,task_no):
    if 0<task_no<=len(self.tasks):
      self.tasks.pop(task_no-1)
      print("Task deleted")
    else:
      print("Invalid task no")

todo=todolist()
while True:
  print("\n To Do List")
  print("1. Add task")
  print("2. view Task")
  print("3. Mark as completed")
  print("4. Delete Task")
  print("5. Exit")

  ch=input("Enter Your choice")
  if ch=="1":
    task=input("Enter your task")
    todo.addtask(task)
  elif ch=="2":
    todo.view_task()
  elif ch=="3":
    n=int(input("Enter the task no that completed"))
    todo.mark_completed(n)
  elif ch=="4":
    n=int(input("enter Task to be deleted"))
    todo.delete_task(n)
  elif ch=="5":
    print("Exiting To Do List")
    break
  else:
    print("Invalid choice")

    



