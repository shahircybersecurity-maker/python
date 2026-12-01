import time

power=int(input("start the engine:"))

for i in range(power,0,-1):
     seconds=i%60
     minute=int(i/60)%60
     hours=int(i/3600)
     print(f"{hours:02}:{minute:02}:{seconds:02}")
     time.sleep(1)
print("okayyyyyyy")


stopwatch=int(input("start the timer:"))

for x in range(stopwatch,0,-1):
    seconds = x % 60
    minute = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours:02}:{minute:02}:{seconds:02}")
    time.sleep(1)
print("timesup")      




my_time = int (input("Enter the time in seconds: "))

for x in range(my_time,0,-1):
      print(x)
      time.sleep(1)
print("ITIME'S UP!")


race=int(input("start the race in : "))

for x in range(0,race):
     print(x)
     time.sleep(3)
print("lets start")






























