while True:
    print("\n1 Celsius to Fahrenheit")
    print("2 Fahrenheit to Celsius")

    choice = input("Enter choice: ")

    if choice == "1":
        c = float(input("Enter Celsius: "))
        f = (c * 9/5) + 32
        print(f)

    elif choice == "2":
        f = float(input("Enter Fahrenheit: "))
        c = (f - 32) * 5/9
        print(c)

    again = input("Try again? (y/n): ")
    if again != "y":
        break
