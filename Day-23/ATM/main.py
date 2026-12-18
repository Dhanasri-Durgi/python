import logic as lg

if lg.login():
    lg.menu()
    
    while True:
        ch=input("Enter your choice: ").upper()
        if ch=='C':
            lg.checkbalance()
        elif ch=='D':
            lg.deposit()
        elif ch=='W':
            lg.withdraw()
        elif ch=='T':
            lg.transactions()
        elif ch=='P':
            lg.changepin()
        elif ch=='E':
            print("Thank You, Visit Again!")
            break
        else:
            print("Invalid choice")


