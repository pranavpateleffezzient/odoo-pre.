# Question 1: Contact Form Validator 
# Build a console-based contact form validator that accepts:
# Full Name (no digits)
# Email (must contain @ and end with .com or .in)
# Phone Number (must be 10 digits)
# If any input is invalid, it should:
# Show an error message.
# Ask the user to re-enter using recursion.
# At the end, print a confirmation message with validated inputs.

def get_username():
    while True:
        username = input("Enter your username: ").strip()

        if username == "":
            print("Enter username first.")
        elif not username.isalpha():
            print("Enter valid username (letters only).")
        else:
            print("Done")
            break

def get_mail():
    while True:
        email = input("Enter your mail ID: ").strip()

        if email == "":
            print("Enter email first.")
        elif not "@" in email:
            print("Your email must contain '@'.")
        elif not (email.endswith(".com") or email.endswith(".in")):
            print("Your email must end with '.com' or '.in'.")
        elif email[0].isdigit():
            print("Your email cannot start with a digit.")
        else:
            break

def get_pass():
    while True:
        password = input("Enter Your 10 digit password :- ")

        if password == "" :
             print("Enter password first.")
        elif len(password) == 9:
             print("Enter 10 digit password")
        elif not password.isdigit():
             print("Invaild format")
        else :
            break

def form_vaildation():
    get_username() 
    get_mail() 
    get_pass()

    print("Form vaildtion done")

form_vaildation()