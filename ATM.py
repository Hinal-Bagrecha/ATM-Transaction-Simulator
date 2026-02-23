#ATM TRANSACTION SIMULATOR
pin=2345
while True:
    user_pin=int(input("Enter your pin to procced-: "))
    if user_pin==pin:
        print("Correct pin, WELCOME!")
        break
    else:
        print("Incorrect pin, try again!")

balance = 1000.0
while True:
        print("\n ATM MENU")
        print("1.Deposit")
        print("2.Withdraw")
        print("3.Check balance")
        print("4.Exit")

        choice = int(input("Enter your choice- "))
        if choice == 1:
            amount = float(input("Enter amount-:"))
            if amount <= 0:
                print("Invalid input")
            else:
                balance = balance + amount
                print("Amount deposited successfully.")

        elif choice == 2:
            amount = float(input("Enter withdrawl amount-:"))
            if amount > balance:
                print("Insufficient Balance.")
            else:
                balance -= amount
                print("Amount is withdrawn successfully.")

        elif choice == 3:
            print("Your total balance is-:", balance)

        elif choice == 4:
            print("Exiting ATM!, THANK YOU.")
            break

        else:
            print("Error, try again!")
