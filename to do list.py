tasks = []

while True:
    print("\n1 Add tasks")
    print("2 show tasks")
    print("3 exit tasks")

    choice = input("enter choice:")

    if choice =="1":
        task=input("enter task:")
        tasks.append(task)

    elif choice =="2":
        for t in tasks:
            print(t)

    elif choice =="3":
        break
        
