import time

alarm =input("enter time(HH:MM:SS):")

while True:
    current=time.strftime("%H:%M:%S")
    print(current)

    if current == alarm:
        print("wake up!")
        break
    time.sleep(1)
 
