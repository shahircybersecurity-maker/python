# logical operators = evaluate multiple conditions (or, and, not)
#or = at least one condition must be True
#and = both conditions must be True
#not = inverts the condition (not False, not True)

temp = -5
is_sunny = False

if temp >= 28 and is_sunny: 
    print ("It is HOT outside")
    print ("It is SUNNY")
elif temp <= 0 and is_sunny: 
    print ("It is COLD outside")
    print ("It is SUNNY")
elif 28 > temp > 0 and is_sunny:
    print ("It is WARM outside")
    print ("It is SUNNY")

if temp >= 28 and not is_sunny: 
    print ("It is HOT outside")
    print ("It is NOT SUNNY")
elif temp <= 0 and not is_sunny: 
    print ("It is COLD outside")
    print ("It is NOT SUNNY")
elif 28 > temp > 0 and not is_sunny:
    print ("It is WARM outside")
    print ("It is NOT SUNNY")    







age= 1
is_student= False
if age <=0 and is_student:
    print("You are eligible for the student discount")
elif age <=18 and not is_student:
    print("You are not eligible for the student discount") 
elif 18 < age < 21 and is_student:
    print("You are and a student, so you are eligible for the discount")
elif age <=0 and not is_student:
    print("You are eligible for the student discount but you are not a student")
elif age >=18 and not is_student:
    print("You are not eligible for the student discount but yes you are eligible for the discount") 
elif 18 < age < 21 and not is_student:
    print("You are and a student, so you are not eligible for the discount")       








age = 1
color_skin="white"
if age >20 or age <30 or color_skin=="white":
    print("You are eligible")
else: 
    print("You are not eligible")  





