#Age group Categorization
age=int(input("Enter your age:"))
if age==0:
    print("Please Enter the valid age ")
elif age>0 and age <13:
    print("Child")
elif age>=13 and age <=19:
    print("Teenage")
elif age>=20 and age <=59:
    print("Adult")
elif age>=60:
    print("Senior citizen")