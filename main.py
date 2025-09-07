a = False
while not a:
    try:
        b = int(input("Enter a number: "))
        while b%2 == 0:
            print("bye")
    except:
        print("Invalid")