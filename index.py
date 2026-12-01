
# indexing = accessing elements of a sequence using [] (indexing operator)
#[start : end : step]

credit_number = "1234-5678-9012-3456"
credit_number = credit_number[: :-1] # reverse the string
print(credit_number)

last_four_digits = credit_number[-4:]
print(f"xxx xxx xxx {last_four_digits}")


# print (credit_number [0])
# print (credit_number[:4])
# print(credit_number[5:9])
# print(credit_number[5:])
# print (credit_number[-1])
# print(credit_number[::3])






operator = input("Enter an code number: ")

if len(operator) != 6:
    print("Code number must be 6 digits long.")
elif not operator.isdigit():
    print("Code number must contain only digits.")    
else:
    print(f"Code number is: {operator[0:1]}-{operator[3:6]}")