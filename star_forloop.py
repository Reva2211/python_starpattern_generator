print("---Welcome to the star pattern---")
while True:
    print("\npatterns\n")
    print("1.left aligned triangle")
    print("2.right aligned triangle")
    print("3.inverted left-aligned triangle")
    print("4.inverted right-aligned triangle")
    print("5.pyramid patterns")
    print("6.upper pyramid patterns")
    print("7.lower pyramid patterns")
    print("8.upper+lower pyramid patterns")
    print("9.exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("left aligned triangle")
        row=int(input("Enter row number: "))
        for i in range(1,row+1):
            print("*"*i)
    elif choice == 2:
        print("right aligned triangle")
        row=int(input("Enter row number: "))
        for i in range(1,row+1):
            print(" "*(row-i),"*"*i)
    elif choice == 3:
        print("inverted left-aligned triangle")
        row=int(input("Enter row number: "))
        for i in range(row,0,-1):
            print("*"*i)
    elif choice == 4:
        print("inverted right-aligned triangle")
        row=int(input("Enter row number: "))
        for i in range(row,0,-1):
            print(" "*(row-i)+"*"*i)
    elif choice == 5:
        print("pyramid patterns")
        row=int(input("Enter row number: "))
        for i in range(1,row+1):
            print(" "*(row-i)+"*"*(2*i-1))
    elif choice == 6:
        print("upper pyramid patterns")
        row=int(input("Enter row number: "))
        for i in range(1,row+1):
            print(" "*(row-i)+"*"*(2*i-1))
    elif choice == 7:
        print("lower pyramid patterns")
        row=int(input("Enter row number: "))
        for i in range(row, 0, -1):
            print(" "*(row-i)+"*"*(2*i-1))
    elif choice == 8:
        print("upper+lower pyramid patterns")
        row=int(input("Enter row number: "))
        for i in range(1,row+1):
            print(" "*(row-i)+"*"*(2*i-1))
        for i in range(row, 0, -1):
            print(" "*(row-i)+"*"*(2*i-1))
    else:
        print("exit")
