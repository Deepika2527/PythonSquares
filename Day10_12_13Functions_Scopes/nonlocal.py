# def show_function():
#     attempts =3
#     def display():
#         print(" 1.Deposit \n 2.Withdrawl \n 3.checkbal")
#         attempts = attempts-1
#     display()
# show_function()
'''UnboundLocalError: cannot access local variable 'attempts' where it is not associated with a value'''


def show_function():
    attempts =3
    def display():
        print(" 1.Deposit \n 2.Withdrawl \n 3.checkbal")
        nonlocal attempts
        attempts = attempts-1
        print(attempts) 
    display()
    display()
show_function()


def show_function():
    attempts =3
    def display():
        print(" 1.Deposit \n 2.Withdrawl \n 3.checkbal")
        nonlocal attempts
        attempts = attempts-1
        return attempts
    f1=display()
    return f1  
f2=show_function()
print(f2)



def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20
        print("inner:", x)

    inner()
    print("outer:", x)

outer()


def atm_session():
    balance = 5000

    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        print("Deposited Rs.", amount)

    deposit(1000)
    deposit(1000)
    print("Final balance:", balance)


atm_session()

'''"global is used inside a function when we want to change a variable defined at the top level of the file. It tells Python the name refers to the global variable, so no local copy is created.
nonlocal is used inside a nested function when we want to change a variable of the enclosing (outer) function.
Neither keyword is needed just to read these variables, only to assign to them."'''

