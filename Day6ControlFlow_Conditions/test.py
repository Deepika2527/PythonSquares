'''Store a temperature in a variable called temp. If it's above 30, print "Hot day".'''
temp = 30
if temp > 30:
    print("This is Hot day...")
else:
    print("Not soooo hot..")


'''Store a number in num. If it's equal to 0, print "Zero", otherwise print "Not zero".'''
num = 0
if num == 0:
    print("This is zero.")
else:
    print("Not zero")
'''Store speed. If it's over 100, print "Too fast". If it's over 60, print "Normal". Otherwise print "Slow". Test with 120, 80, and 40.'''

speed = 40
if speed>100:
    print("Too fast")
elif speed >60:
    print("Normal")
else:
    print("slow")

'''Exam result: store marks and attendance (a percentage). Print "Pass" only if marks are 40 or more and attendance is 75 or more. Otherwise print "Fail".'''
# marks = int(input("Enter the marks: "))
# att = int(input("Enter the Attendance: "))

# if marks >=40 and att >= 75:
#     print("pass✅")
# else:
#     print("fail❌")

'''Free ticket: store age. Print "Free ticket" if age is under 5 or over 60. Otherwise print "Paid ticket".'''

# age = int(input("Enter the age"))
# if age < 5 or age > 60:
#     print("Free Ticket🎉")
# else:
#     print('Need to take')

'''Login check: store is_logged_in = False. Using not, print "Please log in" when the user is not logged in. Otherwise print "Welcome back".'''
is_logged_in = False
if not is_logged_in:
    print("User didnt logged in")
else: print("Welcome back")


''' '''
colors = ["red", "green", "blue"]
if "green" in colors:
    print("Found")
if "yellow" not in colors:
    print("Missing")
