userandnum={"tabib":"1234",
            "shahir":"4321",
            "muttakir":"2341"}

user=input("put your user:")
num=input("put your num:")

if user in userandnum and num==userandnum[user]:

    print(f"valid:{user}:{userandnum[user]}")

else:

    print(f"not valid:{user}:{num}")    
        
















marks={"shahir":60, "muttakir":80}
for students in marks:
    print(f"{students}-got-{marks[students]}")











prices = {"tea": 10, "cake": 50}
for x in prices:
    print(f"{x:5}:{prices[x]}")