password=input("Enter the password:")
if len(password) <6:
    print("Weak password")
elif len(password)<10:
    print("Medium password")
elif len(password)>10:
    print("Strong Password")