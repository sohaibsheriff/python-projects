print("Welcome to the sheriff bank!")
print("Please enter your credentials to verify!")
name = str(input("Enter your name:"))
bank_num = int(input("Enter your bank number:"))
print(f"Welcome {name}, glad we could make your aquaintance!")
print("1.Deposit \n2.Check balance \n3.Withdraw \n4.Exit")
choice = int(input("Please enter your choice:"))
balance = 15000
while choice != 4:
 if choice == 1:
  Amount = int(input("Enter amount:"))
  balance += Amount
  print(f"After depositing your surplus is {balance}")
  choice = int(input("Please enter your choice:"))

 elif choice == 2:
   amount = balance 
   print(f"Your balance is {balance}")
   choice = int(input("Please enter your choice:"))
 elif choice == 3:
  amount = int(input("Enter amount:"))
  if amount > balance:
       print("Insufficient funds, brokie!")
       choice = int(input("Please enter your choice:"))
  else:
       balance -= amount
       print(f"After withdrawing your remainder is {balance}")
       choice = int(input("Please enter your choice:"))
       
if choice == 4:
 print("Thank you for using Sheriff bank!")
  

