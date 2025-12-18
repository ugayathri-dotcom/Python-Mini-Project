#ATM Machine
def main():
  account={
    "name":"Gayathri U",
    "pin":"2222",
    "balance":5000.00
  }
  attempts=0
  max_attempts=3

  while attempts<max_attempts:
    pin=input("Enter 4 digit PIN:").strip()
    if pin==account['pin']:
      print(f"Welcome,{account['name']}")
      break
    else:
      attempts+=1
      rem=max_attempts-attempts
      print("Incorrect Pin.Remaining attempts",rem)
  else:
    print("Too Many attempts")
    return
  
  while True:
    print("\n ATM MENU")
    print("1.View Balance")
    print("2.Witdrawel")
    print("3.Deposit")
    print("4.Change Pin")
    print("5.Exit")

    ch=input("Choose an option(1-5)").strip()

    if ch=="1":
      print(f"Your Current Balance {account['balance']:.2f}")
    elif ch=="2":
      withdraw=float(input("Enter the amount to withdraw"))
      if account['balance']<withdraw:
        print("Insufficient Balance")
      else:
        account['balance']=account['balance']-withdraw
        print(f"Balance after withdrawel {account['balance']:.2f}")
    elif ch=="3":
      deposit=float(input("Enter Amount to Deposit"))
      account['balance']=account['balance']+deposit
      print(f"Balance after deposit{account['balance']:.2f}")
    elif ch=="4":
      old=input("Enter current PIN")
      if account['pin']==old:
        new=input("Enter New 4 Digit PIN")
        account['pin']=new
        print("Pin Changed succefully")
      else:
        print("PIN not correct")
    elif ch=="5":
      print("Thank you!!!.Have a Good Day")
      break
    else:
      print("Invalid choice Please select 1-5")


main()

