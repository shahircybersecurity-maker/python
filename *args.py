def process(*args):
    total = 0

    print("Arguments:", *args)

    for value in args:
        if isinstance(value, (int, float)):

            if value < 0:
                print(f"{value} is a negative number.")

            elif value == 0:
                print(f"{value} is zero.")

            else:
                print(f"{value} is a positive number.")

            total += value

    print("Sum of numbers:", total)


process("Tabib", "Muttakir", "Shahir", -5, 0, 10, -3, 7, 1, 2, 3, 4, 6)






def name(*args):
    for arg in args:
        print(arg, end=" ")
    print()


def classification(*args):
    for arg in args:

        if arg < 0:
            print(f"{arg} is a negative number.")

        elif arg == 0:
            print(f"{arg} is zero.")

        else:
            print(f"{arg} is a positive number.")


def number(*args):
    total = 0
    for arg in args:
        total += arg
    return total


def main():
    name("Tabib", "Muttakir", "Shahir")

    classification(-5, 0, 10, -3, 7)

    print("Sum:", number(1, 2, 3, 4, 6))


main()