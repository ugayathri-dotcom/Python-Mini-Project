import csv
expenses=[]
def add_expense():
  amount=float(input("\nEnter Amount:"))
  category=input("\nEnter Category:")
  expenses.append({'amount':amount,'category':category})
  print("Expense Added")
def view_expense():
  if not expenses:
    print("No expences")
    return
  for i,e in enumerate (expenses):
    print(f"{i+1}.{e['amount']}-{e['category']}")

def total_expense():
    total=0
    for e in expenses:
      total+=e["amount"]
    # total=sum(e["amount"] for e in expenses)
    print("Total Expense",total)
def search():
  c=input("Enter Category :")
  found=False
  for e in expenses:
    if e["category"]==c:
      print(e["amount"],"-",e["category"])
      found=True
  if found==False:
    print("Expense not found")
def save():
  with open("expenses.csv","w",newline="")as file:
    writer=csv.writer(file)
    writer.writerow(["amount","category"])
    for e in expenses:
      writer.writerow([e["amount"],e["category"]])
    print("saved to expences.csv")

while True:
  print("\n Expense Tracker \n1.Add \n2.View \n3.Total Expense \n4.Search \n5.Save \n6.Exit")
  ch=input("Enter your choice:")
  if ch=="1":
    add_expense()
  elif ch=="2":
    view_expense()
  elif ch=="3":
    total_expense()
  elif ch=="4":
    search()
  elif ch=="5":
    save()
  elif ch=="6":
    break
  else:
    print("Invalid Choice \n")

  
  