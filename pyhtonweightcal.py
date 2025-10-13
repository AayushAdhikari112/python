weight = float(input("Enter your weight:"))

unit = input("Kilograms or pound? (K or L):")

if unit == "k":
    weight = weight*  2.205
    unit ="lbs."
elif unit == "l":
    weight = weight / 2.205
    unit = "Kgs."
else:
    print(f"{unit} was not valid ")
    
print(f"your weight is : {weight} {unit}")