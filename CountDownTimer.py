import time

try:
    my_time = int(input("Enter the time(in seconds): "))
except ValueError:
    print("Error: Please enter a valid value")

for x in reversed(range(0, my_time)):
    # or we could just change the step size
    # for x in range(my_time, 0, -1):
    seconds = x % 60
    minutes = int(x/60) % 60
    hours = int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
print("TIME'S UP!")
