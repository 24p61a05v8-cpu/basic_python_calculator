
count = 0

while True:
    ch = input("Enter a string : ")

    if ch == "0":
        print("Program exited")
        break

    count = count + len(str)

    print("Character count:", count)
