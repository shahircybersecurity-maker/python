def display_address(*args, **kargs):
    for arg in args:
        print(arg, end=" ")
    print()

    for key, value in kargs.items():
        print(f"{key:10}:{value}",end=" ") 

display_address("tabib", "muttakir", "shahir",
                street="uttara",
                city="dhaka")
