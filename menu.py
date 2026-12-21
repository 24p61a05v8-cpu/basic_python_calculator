while True:
    print("Menu")
    print("1.Books")
    print("2 classrooms")
    print("3.branches")
    print("4.exit")
    choice=int(input("enter your choice:"))
    if choice==1:
         print("Avaliable books")
         print("1.java programming")
         print("2.c programming")
         print("3. computer networks")
    elif choice==2:
        print("Avalaible classrooms")
        print('101')
        print('102')
        print('103')
    elif choice==3:
        print("Avaliable branches")
        print("CSE")
        print("MECH")
        print("ECE")
    elif choice==4:
        print("program exited")
        break
    else:
            print("invalid option")