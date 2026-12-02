a = 20

def test():
    print(a)
print(a)


city = "Hyderabad"        # global

def show_city():
    city = "London"       # a NEW local variable that happens to have the same name
    print("Inside:", city)

show_city()
print("Outside:", city)


def my_fun():
    b = 200
    print(b)
my_fun()
# print(b)  #cant access b outside the function as b is local

def test_fun():
  global name 
  name = "python"
  print(name)
test_fun()
print(name)
'''Scope = where a variable name can be used.
Local = created inside a function (parameters too). It lives only while that function runs.
Global = created outside functions. Functions can read it.
Assigning to a name inside a function creates a new local variable that shadows the global one.'''