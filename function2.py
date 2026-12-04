def function2(age=0):
    input_name = input("Enter your name: ")
    print(f"Happy birthday to {input_name}!")

    if age > 0:
        print(f"Congratulations on turning {age}!")
        if age == 1:
            print("You are 1 year old!")
        else:
            print(f"You are {age} years old!")
    elif age == 0:
        print("Age is not specified.")
    else:
        print("Age cannot be negative.")


if __name__ == "__main__":
    age = int(input("Enter your age: "))
    function2(age)