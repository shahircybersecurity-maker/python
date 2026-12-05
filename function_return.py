





def create_name (first_name, last_name):
    first_name = first_name.strip().title().capitalize()
    last_name = last_name.strip().title().capitalize()
    return first_name + " " + last_name
create_name("  john", "doe  ")
print(create_name("  john", "doe  "))
    










def add (x, y):
    z = x + y
    return z

def subtract (x, y):
    z = x - y
    return z

def multiply (x, y):
    z = x * y
    return z

def divide (x, y):
    z = x / y
    return z

print(add(1, 2))
print(subtract(1, 2))
print(multiply(1, 2))
print(divide(1, 2))