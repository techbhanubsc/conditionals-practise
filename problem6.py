distance=int(input("Enter the distance:"))
if distance<3:
    mode="walk"
elif distance<=15:
    mode="Bike"
elif distance>15:
    mode="car"
print("You should go by ",mode)