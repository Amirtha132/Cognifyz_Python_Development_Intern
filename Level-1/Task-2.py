temp=float(input("Enter the temperature:"))
unit=input("Enter the unit(C/F):").upper()

if unit=="C":
    ft=(temp*9/5)+32
    print(f"{temp}°C={ft:.2f}°F")
elif unit=="F":
    celsius=(temp-32)*5/9
    print(f"{temp}°F={celsius:.2f}°C")
else:
    print("Invalid unit!please enter C or F.")