age=int(input("Enter your Age :"))
price=0
day=input("Enter the day:").lower()
if age <18:
    price+=8
elif age>=18:
    price+=12
if day == "wednesday":
    price-=2
print("Your ticket fare is:",str(price)+"$")

#Another way
age =26
day ="Wednesday"
price=12 if age>18 else 8

if day=="Wednesday":
    price-=2
print("Your Fare is : $",price)