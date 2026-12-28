def print_receipt(*plan,**plans):

    for got_plan in plan:
        print(got_plan,end=" ")
    print()

    for key,value in plans.items():
        print(f"{key:10}:{value}")
print_receipt("tea","samosa", table=5, waiter="Rafi")        

