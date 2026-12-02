def say_welcome():
    print("Welcome to the Student Marks Helper!")
    print("-----------------------------------")

say_welcome()
say_welcome()

print("Function with arguments and parameters")
def greet_student(name):
    print("Hello,", name)

greet_student("Ravi")
greet_student("Anu")

def add_marks(maths, science):
    total = maths + science
    return total

result = add_marks(80, 75)
print("Total:", result)

def with_print(a, b):
    print(a + b)

def with_return(a, b):
    return a + b

x = with_print(2, 3)    # shows 5 on screen
y = with_return(2, 3)   # shows nothing

print(x)   # None, because nothing was returned
print(y)   # 5



def items_cart(cart):
    for item in cart:
        print(item)
items_cart(["Moblie","watch","Shoes"])


def greet_customer(name="Guest"):
    print("Hello,", name)

greet_customer("Deepi")   # Hello, Deepi
greet_customer()          # Hello, Guest
