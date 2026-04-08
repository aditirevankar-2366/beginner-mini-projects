count = 0

while True:
    print("Count:", count)
    print("1 Increase")
    print("2 Decrease")
    print("3 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        count = count + 1
    elif choice == "2":
        count = count - 1
    elif choice == "3":
        break
