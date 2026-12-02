# correct_pin = 1234
# bal = 7000


# islogged = False

# for attempts in range(1,4):
#     pin = int(input("enter the 4 digit pin: "))

#     if pin == correct_pin:
#         print("Logged in succesfull")
#         islogged = True
#         withDrawl = int(input("enter amount to be withdrawl: "))
#         if withDrawl<bal:
#             bal-=withDrawl
#             print("Updated bal: ", bal)
#         else:
#             print("Insufficinet bal")
#         break
#     else:
#         print("Wrong PIN. Attempts left: ", 3 - attempts)
# if islogged == False:
#     print("Card blocked. Please contact your bank")
# ATM Simulator
correct_pin = 1234
balance = 5000

logged_in = False

for attempt in range(1, 4):
    pin = int(input("Enter your 4-digit PIN: "))

    if pin == correct_pin:
        print("Login successful! Welcome.")
        logged_in = True
        break
    else:
        print("Wrong PIN. Attempts left:", 3 - attempt)

if logged_in == False:
    print("Card blocked. Please contact your bank.")




if logged_in:
    while True:
        print("\n----- MENU -----")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            print("Your balance is Rs.", balance)

        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            if amount <= 0:
                print("Amount must be more than 0.")
            else:
                balance = balance + amount
                print("Deposited Rs.", amount, "| New balance: Rs.", balance)

        elif choice == "3":
            # 👉 YOU write this part (see below)
            pass

        elif choice == "4":
            print("Thank you for banking with us. Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1 to 4.")

        
