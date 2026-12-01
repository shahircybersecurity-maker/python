#conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#Print or assign one of two values based on a condition
#X if condition else Y


user_role = "guest"
access_level = "full access" if user_role == "admin" else "limited access"
print(access_level)

user_role = "admin"
access_level = "full access" if user_role == "admin" else "limited access"
print(access_level)

age = 5
boy = 6
girl = 7

boy_girl = boy if boy > girl else girl
print(boy_girl)

print("positive" if age > 0 else "negative")

age_result = "yes" if age % 2 == 0 else "no"
print(age_result)

print("You are eligible" if age > 20 and age < 30 else "You are not eligible")


