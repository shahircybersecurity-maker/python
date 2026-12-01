#print(help(str))

logincode=input("Enter your login:")
if len(logincode)> 12:
    print("Your login is too long")
elif not logincode.find(" ")==-1:
    print("Your login cant contain any spaces")
elif not logincode.isalpha():
    print("Your login cant contain any numbers")        
else:
    print("Your login is valid")




username=input("Enter your name: ")
if username.isalpha():  
        print(f"your name is {username}")
else:
     print("your username cant contain any numbers")


username=input("Enter your name: ")
if username.find(" ")==-1:      
   print(f"hello{username}")
else:
   print(f"your {username} cant coantain any spaces")  


username=input("Enter your name: ")
if len(username) > 12:
    print("Your name is too long")
else:
    print(f"Good day {username}!")  









brand=input("Enter a brand number: ")
response=brand.replace("-", " ")
print(response)
print("The (-) used in the brand number is", response)



brand=input("Enter a brand number: ")
response=brand.count("-")
print(response)
print("The (-) used in the brand number is", response)


brand=input("Enter a brand: ")
response=brand.isalpha()
print(response)
print("The length of the brand name is", response)



brand=input("Enter a brand: ")
response=brand.isdigit()
print(response)
print("The length of the brand name is", response)


brand=input("Enter a brand: ")
response=brand.lower()
print(response)
print("The length of the brand name is", response)


brand=input("Enter a brand: ")
response=brand.upper()
print(response)
print("The length of the brand name is", response)


brand=input("Enter a brand: ")
response=brand.capitalize()
print(response)
print("The length of the brand name is", response)

brand=input("Enter a brand: ")
response=brand.rfind("s")
print(response)
print("The length of the brand name is", response)


brand=input("Enter a brand: ")
response=brand.find("s")
print(response)
print("The length of the brand name is", response)


brand=input("Enter a brand: ")
response=len(brand)
print(response)
print("The length of the brand name is", response)

