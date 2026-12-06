import time

def clock(end, start=0):
    for i in range(start, end+1):
        print(i)
        time.sleep(1)
    print("Clock finished ticking.") # Simulate some work being done
    
clock(10)  # This will count from 0 to 10 with a 1-second delay between each number


    