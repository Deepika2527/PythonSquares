'''
For a long time, Python had no switch statement. Since Python 3.10 it has match/case.

Version note: match only works on Python 3.10 or newer, and older code you read won't use it. In real Django codebases, if/elif/else is still far more common, so match is good to know, but if/elif is what you'll write most.'''

'''match subject:
    case pattern1:
        # code that runs if subject matches pattern1
    case pattern2 | pattern3:
        # code that runs if subject matches pattern2 OR pattern3
    case pattern4 if condition:
        # code that runs if subject matches pattern4 AND condition is True
    case _:
        # code that runs if nothing above matched (default)'''
day = "Sunday"
match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case "Monday":
        print("Start of the week")
    case _:
        print("Weekday")
''' | in match this means or not bitwise or- and generally we dont have anysymbol like this for end , below code is the examples for and'''
signal = "green"
pedestrian_waiting = True

match signal:
    case "green" if not pedestrian_waiting:
        print("Go")
    case "green":
        print("Wait, pedestrians are crossing")
    case "red":
        print("Stop")
    case _:
        print("Invalid signal")

''' The _ means "any value, I don't care."'''

role = "admin"
is_logged_in = False

match (role, is_logged_in):
    case ("admin", True):
        print("Admin panel")
    case (_, True):
        print("User dashboard")      # any role, logged in
    case (_, False):
        print("Please log in")