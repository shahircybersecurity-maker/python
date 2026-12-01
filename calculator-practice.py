#python calculator

operator=input("Enter your method:(+ - * /)")  
num1=float(input("Enter your num:"))
num2=float(input("Enter your num:"))

if operator==("+"):
    result=(num1+num2)
    print(f"here is your result{round(result, 1)}")
elif operator==("-"):
    result=(num1-num2)
    print(f"here is your result{round(result, 1)}")
elif operator==("*"):
    result=(num1*num2)
    print(f"here is your result{round(result, 1)}")
elif operator==("/"):
    result=(num1/num2)
    print(f"here is your result{round(result, 0)}")    
else:
    print(f"no, you not giving valid{operator} operator!!!!")        