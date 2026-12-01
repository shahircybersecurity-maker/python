unit=input("please enter if you are angry or happy: (a/h): ")
mood=float(input("Enter your mood level: "))


if unit == "a":
    mood= round((mood * 1.5)/5+30, 1)
    unit="angry"
    print(f"Your mood level is {round(mood, 1)} {unit}° ")
elif unit == "h":
    mood= round((mood * 2)/5*3+20, 1)
    unit="happy"
    print(f"Your mood level is {round(mood, 1)} {unit}° ")
else:
    print(f"Invalid {unit}. Please enter 'a' for angry or 'h' for happy.")    




operator=input("Enter the operator (w/h): ")
weight=float(input("Enter your weight in kg: "))


if operator == "w":
    weight=weight * 2.20462
    operator="lb"
    print(f"Your weight in {round(weight, 1)} {operator} ")
elif operator == "h":
    weight=weight * 3.28084
    operator="ft"
    print(f"Your height in  {round(weight, 1)} {operator} ")
else:
    print(f"Invalid {operator}. Please enter 'w' for weight or 'h' for height.")

