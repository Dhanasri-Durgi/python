data={
    123456:{"pin":1234,"balance":5000,"transactions":[]},
    123457:{"pin":1234,"balance":6000,"transactions":[]},
    123458:{"pin":1234,"balance":7000,"transactions":[]},
    123459:{"pin":1234,"balance":8000,"transactions":[]}

}

def login():
    global acc_num
    acc_num=int(input("Enter account number: "))
    pin=int(input("Enter the pin: "))

    if acc_num in data and pin==data[acc_num]["pin"]:
        print("Login Successful")
        return True
    else:
        print("Invalid Login")
        return False

def menu():
    print("Welcome to the menu")
    print("[C]heck Balance")
    print("[D]eposit")
    print("[W]ithdraw")
    print("[T]ransactions")
    print("Change [P]in")
    print("[E]xit")

def checkbalance():
    print(f"Current Balance is {data[acc_num]['balance']}/-")

def deposit():
    amount=int(input("Enter the amount: "))
    data[acc_num]['balance']+=amount
    data[acc_num]['transactions'].append(f'Deposit: {amount}/-')
    print(f'{amount} is deposited successfully')

def withdraw():
    amount=int(input("Enter the amount: "))
    if data[acc_num]['balance']>=amount:
        
        data[acc_num]['balance']-=amount
        data[acc_num]['transactions'].append(f'Withdraw: {amount}/-')
        print(f'{amount} is withdrawn successfully')
    else:
        print("Insufficient balance")

def transactions():
    if data[acc_num]['transactions']:
        for i in data[acc_num]['transactions']:
            print(i)
    else:
        print("No transactions yet")

def changepin():
    pin1=int(input("Enter the new pin: "))
    data[acc_num]['pin']=pin1
    print("Pin changed successfully")
    print(data)
