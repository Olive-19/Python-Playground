balance = 0
is_Running = True

def show_balance():
    global balance
    print(f"Balance: ₹{balance:.2f}\n")

def deposit():
   global balance
   try:
      dp = int(input("Enter the deposit amount: "))
   except ValueError:
      print("Error: Please enter a valid amount\n")
   if(dp <= 0):
      print("Error: Please enter a valid deposit amount\n")
   else:
      balance += dp
      print(f"System: ₹{dp} successfully deposited\n")

def withdraw():
  global balance
  try:
       wt = int(input("Enter the withdraw amount: "))
  except ValueError:
       print("Error: Please enter a valid amount\n")
  if(wt <= 0 or wt > balance):
       print("Error: Please enter a valid withdraw amount\n")
  else:
       balance -= wt
       print(f"System: ₹{wt} successfully withdrawn\n")

while is_Running:
    print("*** BANKING SYSTEM ***")
    print("1. Show Balance\n2. Deposit\n3. Withdraw\n4. Exit")
    try:
     ch = int(input("Choose an option(1-4): "))
    except ValueError:
       print("Error: Please enter a valid number")
       continue
    match (ch):
       case 1:
          show_balance()
       case 2:
          deposit()
       case 3:
          withdraw()
       case 4:
         print("System: Session terminated\n")
         is_Running = False
       case _:
          print("Error: Please enter a valid number\n")


   
         
          