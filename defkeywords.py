
def contact_info(country, city, first_name, last_name):
    print(f"{country} {city} {first_name} {last_name}")
contact_info( city="New York", first_name="John", last_name="Doe" ,country="USA")  # Example usage: prints "USA New York John Doe"    




def name(country, city, firts, last):
    return f"{firts} {last} from {city}, {country}"
ok_name=name("USA", "New York", "John", "Doe")
print(ok_name)  # Example usage: returns "John Doe from New York, USA"






def name(country, city, first_name, last_name):
    print(f"Country: {country}")
    print(f"City: {city}")
    print(f"First Name: {first_name}")
    print(f"Last Name: {last_name}")
name("USA", "New York", "John", "Doe")  # Example usage  