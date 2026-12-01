import random
low = 1
high = 100
options = ("rock", "paper" , "scissors")
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "0", "K", "A" "1" "4" ]
# number = random.randint (low, high)
# number = random. random()
# option = random.choice (options)
random. shuffle(cards)
print(cards)


#The random module

#Put import random at the top, then call things with random.:

#Tool	What it gives you
#random.randint(1, 6)	A whole number from 1 to 6. Both ends are included.
#random.randrange(0, 10)	Like range(): 0 to 9. The stop number is not included.
#random.random()	A decimal from 0.0 up to, but not including, 1.0
#random.uniform(2.5, 10)	A decimal between two numbers
#random.choice(names)	One random item from a list
#random.choices(names, k=3)	3 items. The same item can come twice.
#random.sample(names, 3)	3 different items, no repeats
#random.shuffle(names)	Mixes the list itself, in place
#random.seed(5)	Makes the “random” numbers repeat the same way each run, useful for testing