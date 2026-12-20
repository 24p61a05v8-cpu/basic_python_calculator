while True:
    num = int(input("Enter a number (1 to exit): "))

    if num == 1:
        print("Program exited!")
        break

    print("Multiplication Table of", num)

    for i in range(1, 11):
        print(num, "x", i, "=", num * i)