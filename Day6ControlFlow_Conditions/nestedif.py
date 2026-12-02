is_logged_in = True
role = "admin"

if is_logged_in:
    print("Welcome!")
    if role == "admin":
        print("Showing admin panel")
    else:
        print("Showing user dashboard")
else:
    print("Please log in")
    