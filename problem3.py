marks=int(input("Enter your marks:"))
grade="A" 
if marks>=101:
    print("please verify your marks again")
    exit()
if marks>=90:
    print("Grade A")
elif marks>=80 :
    print("Grade B")
elif marks >=70 :
    print("Grade C")
elif marks >=60 :
    print("Grade D")
else:
    print("Grade F")